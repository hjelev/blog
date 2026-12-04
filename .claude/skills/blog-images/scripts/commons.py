#!/usr/bin/env python3
"""Find, fetch and place freely licensed photos from Wikimedia Commons.

  python3 -I commons.py sheet "raspberry pi 5" [n]      # contact sheet of candidates -> $SCRATCH/sheets/<q>.jpg
  python3 -I commons.py get "File:Foo.jpg" <name> [gravity]   # -> static/img/photos/<name>.webp (1600x900) + prints credit
  python3 -I commons.py place <post-slug> <name> "alt text" ["caption prefix"]
                                                        # inserts photo + credit caption after the post's intro paragraph

Credits are cached in static/img/photos/credits.json so `place` can write the caption.
"""
import html, json, os, re, subprocess, sys, urllib.parse, urllib.request, glob

HERE = os.path.dirname(os.path.abspath(__file__))
BLOG = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
PHOTOS = os.path.join(BLOG, "static", "img", "photos")
CREDITS = os.path.join(PHOTOS, "credits.json")
SCRATCH = os.environ.get("SCRATCH", "/tmp/claude-1000/commons")
UA = {"User-Agent": "blog-image-fetch/1.0 (personal blog; contact via site)"}
API = "https://commons.wikimedia.org/w/api.php"
OK_LICENSES = ("cc0", "public domain", "pd", "cc by", "cc-by", "gpl", "lgpl", "mit", "attribution", "fal")


def _get(url, timeout=60, tries=6):
    import time, urllib.error
    for i in range(tries):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()
            time.sleep(1.2)  # be polite: Wikimedia rate-limits bursts of thumbnail requests
            return data
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == tries - 1:
                raise
            wait = int(e.headers.get("Retry-After") or 0) or 5 * (i + 1)
            print(f"  429, waiting {wait}s", file=sys.stderr)
            time.sleep(wait)


def _api(**params):
    params.update(format="json", formatversion="2")
    return json.loads(_get(API + "?" + urllib.parse.urlencode(params)))


def _strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def info(titles, width=1600):
    d = _api(action="query", titles="|".join(titles), prop="imageinfo",
             iiprop="url|size|mime|extmetadata", iiurlwidth=width)
    out = []
    for p in d["query"]["pages"]:
        if "imageinfo" not in p:
            continue
        ii = p["imageinfo"][0]
        md = ii.get("extmetadata", {})
        lic = _strip(md.get("LicenseShortName", {}).get("value", ""))
        out.append(dict(title=p["title"], w=ii["width"], h=ii["height"], mime=ii["mime"],
                        thumb=ii.get("thumburl", ii["url"]), page=ii["descriptionurl"],
                        artist=_strip(md.get("Artist", {}).get("value", ""))[:80] or "Unknown",
                        license=lic, desc=_strip(md.get("ImageDescription", {}).get("value", ""))[:120]))
    return out


def search(q, n=12):
    d = _api(action="query", list="search", srsearch=q + " filetype:bitmap", srnamespace=6, srlimit=n * 2)
    titles = [r["title"] for r in d["query"]["search"]]
    res = info(titles[:50], width=400) if titles else []
    res = [r for r in res if r["mime"] in ("image/jpeg", "image/png", "image/webp") and r["w"] >= 1400
           and any(k in r["license"].lower() for k in OK_LICENSES)]
    return res[:n]


def sheet(q, n=12):
    res = search(q, n)
    d = os.path.join(SCRATCH, "sheets", re.sub(r"\W+", "-", q))
    os.makedirs(d, exist_ok=True)
    files = []
    for i, r in enumerate(res):
        f = os.path.join(d, f"{i:02d}.jpg")
        try:
            open(f, "wb").write(_get(r["thumb"]))
            files.append(f)
            print(f"{i:02d} {r['w']}x{r['h']} [{r['license']}] {r['title']} | {r['artist'][:40]}")
        except Exception as e:
            print(f"{i:02d} fail {r['title']}: {e}")
    if files:
        out = d + ".jpg"
        subprocess.run(["montage", "-label", "%t", *files, "-tile", "4x", "-geometry", "300x200+4+4",
                        "-pointsize", "18", "-background", "#222", "-fill", "white", out], check=True)
        print("sheet:", out)


def get(title, name, gravity="center"):
    r = info([title], width=2400)[0]
    os.makedirs(PHOTOS, exist_ok=True)
    raw = os.path.join(SCRATCH, "raw-" + name)
    os.makedirs(SCRATCH, exist_ok=True)
    open(raw, "wb").write(_get(r["thumb"], timeout=120))
    out = os.path.join(PHOTOS, name + ".webp")
    if gravity == "fit":  # portrait/odd shapes: whole image over a blurred, darkened copy of itself
        subprocess.run(["convert", raw, "-auto-orient", "(", "+clone", "-resize", "1600x900^", "-gravity", "center",
                        "-extent", "1600x900", "-blur", "0x30", "-brightness-contrast", "-35x-10", ")",
                        "(", "-clone", "0", "-resize", "1600x860", ")", "-delete", "0", "-gravity", "center",
                        "-composite", "-strip", "-quality", "80", out], check=True)
    else:
        subprocess.run(["convert", raw, "-auto-orient", "-resize", "1600x900^", "-gravity", gravity,
                        "-extent", "1600x900", "-strip", "-quality", "80", out], check=True)
    cr = json.load(open(CREDITS)) if os.path.exists(CREDITS) else {}
    cr[name] = dict(title=r["title"], page=r["page"], artist=r["artist"], license=r["license"])
    json.dump(cr, open(CREDITS, "w"), indent=1, ensure_ascii=False)
    print(out, os.path.getsize(out) // 1024, "KB |", r["artist"], "|", r["license"])


def credit_md(name, prefix="Photo"):
    c = json.load(open(CREDITS))[name]
    if c.get("own"):
        return f"*{c['caption']}*"
    return f"*{prefix}: {c['artist']}, [{c['license']}]({c['page']}), via Wikimedia Commons.*"


def place(slug, name, alt, prefix="Photo", caption=None):
    m = glob.glob(os.path.join(BLOG, "_posts", f"*{slug}*.md"))
    assert len(m) == 1, m
    p = m[0]
    s = open(p).read()
    src = f"/static/img/photos/{name}.webp"
    if src in s:
        print("already:", name); return
    fm_end = s.index("\n---", 4) + 4
    body = s[fm_end:]
    # first prose paragraph after front matter (skip images, headings, includes, blank)
    paras = [mm for mm in re.finditer(r"(?:^|\n\n)((?:(?!\n\n).)+)", body, re.S)]
    target = None
    for mm in paras:
        t = mm.group(1).strip()
        if not t or t.startswith(("!", "#", "{%", "<", "*", "|", "```", ">", "-")) or re.match(r"\d+\.", t):
            continue
        target = mm; break
    assert target, "no intro paragraph"
    end = fm_end + target.end(1)
    cap = f"*{caption}*" if caption else credit_md(name, prefix)
    block = f'\n\n![{alt}]({src}){{: width="1600" height="900" loading="lazy"}}\n{cap}'
    s = s[:end] + block + s[end:]
    open(p, "w").write(s)
    print("placed", name, "->", os.path.basename(p))


def own(name, caption):
    """Register a self-made image (screenshot) with its caption."""
    cr = json.load(open(CREDITS)) if os.path.exists(CREDITS) else {}
    cr[name] = dict(own=True, caption=caption)
    json.dump(cr, open(CREDITS, "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    cmd, *a = sys.argv[1:]
    if cmd == "sheet": sheet(a[0], int(a[1]) if len(a) > 1 else 12)
    elif cmd == "get": get(*a)
    elif cmd == "place": place(*a)
    elif cmd == "info": print(json.dumps(info([a[0]]), indent=1))

# Add data-trailer="<Steam HLS trailer url>" to the first image of every game section
# (sections whose text has a "[Steam page](https://store.steampowered.com/app/ID/)" link).
# Usage: python3 steam_trailers.py _posts/<post>.md   (re-run to refresh stale URLs)
import json, re, sys, time, urllib.request
path = sys.argv[1]
lines = open(path).read().split('\n')
img_idx = None; done = 0; missing = []
for i, l in enumerate(lines):
    if l.startswith('## '):
        img_idx = None; title = l
        if 'at a glance' in l: break
    elif l.startswith('![') and img_idx is None and l.rstrip().endswith('}'):
        img_idx = i
    m = re.search(r'\[Steam page\]\(https://store\.steampowered\.com/app/(\d+)/', l)
    if m and img_idx is not None:
        app = m.group(1)
        d = json.load(urllib.request.urlopen(f'https://store.steampowered.com/api/appdetails?appids={app}&filters=movies'))[app]
        movies = (d.get('data') or {}).get('movies') or []
        if not movies: missing.append(title); img_idx = None; continue
        mv = next((x for x in movies if x.get('highlight')), movies[0])
        url = mv['hls_h264']
        il = lines[img_idx]
        il = re.sub(r' data-trailer="[^"]*"', '', il)
        il = il[:-1].rstrip() + f' data-trailer="{url}"' + '}'
        lines[img_idx] = il; done += 1
        print(f'{title[:50]:50} {mv["name"]}')
        img_idx = None; time.sleep(0.4)
open(path, 'w').write('\n'.join(lines))
print('done', done, 'missing', missing)

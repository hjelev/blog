import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# ---------- Exchange OWA zero-day CVE-2026-145693 ----------
EX = "exchange-owa-zero-day-cve-2026-145693"
m = [icon("mail", 600, 70, 150, accent="red"),
     link(765, 145, 815, 145, "red"),
     icon("window", 830, 70, 130, accent="yellow"),
     pill(600, 262, "M2 mitigation · no patch yet", "yellow", size=14, h=36)[0]]
header(IMG + "exchange-owa-zero-day-header.svg", "Security · Exchange Server SE",
       ["Exchange OWA", "zero-day"],
       "A crafted email runs the attacker's JavaScript in Outlook Web Access. Exploited, unpatched.",
       chip="CVE-2026-145693 · CVSS 9.3", accent="red", chip_color="red", motif=m)

cards(IMG + "exchange-owa-zero-day-decision.svg", [
    dict(name="SE, June 2026+", icon="shield-check", accent="green", tag="auto", tag_color="green",
         desc="The Emergency Mitigation Service applies M2 by itself. Verify that MitigationsApplied shows M2."),
    dict(name="SE, older build", icon="warning", accent="yellow", tag="manual", tag_color="yellow",
         desc="The service can't fetch new mitigations. Run EOMT now, then update to a current CU and SU."),
    dict(name="Exchange 2016/2019", icon="block", accent="red", tag="stays open", tag_color="red",
         desc="Out of support, \"permanently vulnerable\". Apply M2, take OWA off the internet, migrate."),
    dict(name="Exchange Online", icon="cloud", accent="blue", tag="safe", tag_color="blue",
         desc="Not affected. Hybrid: your on-prem SE servers still need M2."),
], title="Which Exchange do you run?", sub="What CVE-2026-145693 means for each", cols=2)

flow(IMG + "exchange-owa-zero-day-flow.svg", "How the attack works", [
    dict(t="Attacker", d="no account needed", state="red"),
    dict(t="Crafted email", d="lands in mailbox"),
    dict(t="Opened in OWA", d="+ interaction"),
    dict(t="Script runs", d="in the user session", state="red"),
], arrows=[("sends", "red", None), ("waits", "dim", None), ("triggers", "red", None)],
   sub="Microsoft hasn't said what the \"interaction conditions\" are",
   note="M2 sets a stricter Content Security Policy on OWA, which stops the last step. IE and Edge in IE mode ignore CSP.")

timeline(IMG + "exchange-owa-zero-day-timeline.svg", [
    ("May 2026", "CVE-2026-42897 and the M2 mitigation", "orange"),
    ("Jul 2026", "TA488 exploits the May bug", "red"),
    ("Oct 2026", "Paid ESU for 2016/2019 ends", "dim"),
    ("Dec 6", "CVE-2026-145693 disclosed, M2 back", "red"),
    ("Dec 10", "CISA deadline for US agencies", "yellow"),
    ("TBA", "Security update for SE", "green"),
], title="Two OWA zero-days, one mitigation", sub="The new CVE is not attributed to TA488")

header_md(EX, "exchange-owa-zero-day-header.svg",
          "Exchange OWA zero-day CVE-2026-145693: a crafted email runs JavaScript in Outlook Web Access; exploited, mitigation M2 only, no patch yet")

# ---------- Backblaze privacy notice ----------
BB = "backblaze-privacy-notice-ads-b2-backups"
m = [icon("database", 600, 70, 140, accent="blue"),
     link(755, 140, 810, 140, "orange"),
     icon("chart", 825, 75, 130, accent="orange"),
     pill(600, 262, "Opt out: GPC or footer link", "green", size=14, h=36)[0]]
header(IMG + "backblaze-privacy-header.svg", "Self-hosting · Backups · Privacy",
       ["Backblaze and", "ad data"],
       "The new notice lists data sold or shared for targeted ads. Your B2 files are a different story.",
       chip="Effective Dec 1, 2026", accent="orange", chip_color="yellow", motif=m)

compare(IMG + "backblaze-privacy-scope.svg",
    dict(kicker="Sold or shared for ads", title="Website and account data", state="orange", mark="•",
         items=["Identifiers", "Internet or other network activity", "Commercial information",
                "Geolocation data"],
         foot="To advertising networks and analytics providers"),
    dict(kicker="Not sold or shared", title="What the notice excludes", state="green",
         items=["Sensitive personal information: log-in, financial data, precise location",
                "Sensory data, such as call recordings",
                "Files in your account (Backblaze's statement; the notice covers only data it controls)"],
         foot="Encrypt client-side and the last point doesn't depend on trust"),
    title="What the December notice covers", sub="From the notice and Backblaze's statements to Ars Technica")

compare(IMG + "backblaze-privacy-compare.svg",
    dict(kicker="April 2026", title="Before", state="blue", mark="•",
         items=["No section on selling or sharing", "No targeted-advertising language",
                "Won't rent, trade or share your address or email for others' marketing"]),
    dict(kicker="December 2026", title="After", state="orange", mark="•",
         items=["\"Notice of Sale and/or Share\" section", "Four categories sold or shared for targeted ads",
                "Advertising networks and analytics providers as recipients",
                "Opt out via Your Privacy Choices or Global Privacy Control"]),
    title="Backblaze privacy notice: April vs December")

flow(IMG + "backblaze-privacy-flow.svg", "Encrypt before upload and the notice can't touch your files", [
    dict(t="Your files", d="on your server"),
    dict(t="restic / Kopia", d="encrypts locally", state="green"),
    dict(t="Ciphertext", d="over HTTPS"),
    dict(t="B2 bucket", d="can't read it", state="blue"),
], arrows=[("reads", "dim", None), ("uploads", "green", None), ("stores", "blue", None)],
   sub="The key stays with you: keep a copy outside the backup",
   note="rclone only encrypts through a crypt remote. B2's own server-side encryption uses Backblaze's keys.")

header_md(BB, "backblaze-privacy-header.svg",
          "Backblaze's privacy notice now lists data sold or shared for targeted ads; it covers website and account data, and you can opt out")

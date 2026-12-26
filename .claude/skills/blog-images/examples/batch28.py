import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# best TUI email clients 2026 (2026-12-26)
S = "best-tui-email-clients"
m = [box(590, 62, 370, 236, "panel", "line", rx=14)]
m += [T(614, 98, "INBOX", 15, "blue", bold=True, mono=True), T(936, 98, "3 unread", 15, "muted", mono=True, anchor="end")]
rows = [("Nora", "Backup finished", True), ("Tom", "Who has the map?", True), ("Ada", "[PATCH v2] docs", True),
        ("Library", "Two books are due", False), ("Mira", "Workshop photos", False)]
for i, (who, sub, new) in enumerate(rows):
    y = 134 + i * 33
    if i == 1:
        m += [box(602, y - 21, 346, 31, "#262a33", "blue", rx=6)]
    if new:
        m += [f'<circle cx="620" cy="{y-5}" r="4" fill="#5b9cf5"/>']
    m += [T(636, y, who, 15, "text" if new else "muted", bold=new, mono=True),
          T(726, y, sub, 15, "text" if new else "muted", mono=True)]
header(IMG + "tui-email-clients-header.svg", "CLI · email", ["Best TUI email", "clients in 2026"],
       "Eight clients, and how they sign in", chip="tmail --demo", accent="blue", motif=m)
compare(IMG + "tui-email-clients-signin.svg",
    dict(kicker="Personal Gmail", title="App password", state="green", mark="•",
         items=["Turn on 2-Step Verification", "Create a 16-digit app password", "IMAP is always on"],
         foot="Work and school accounts need OAuth"),
    dict(kicker="Outlook.com", title="OAuth only", state="orange", mark="•",
         items=["Turn on IMAP in the settings first", "Sign in through your browser", "Your normal password is refused"],
         foot="Built into TideMail and Alpine"),
    title="Two providers, two ways to sign in")
cards(IMG + "tui-email-clients-pick.svg", [
    dict(name="TideMail", icon="mail", desc="The easiest start, set up inside the app"),
    dict(name="aerc", icon="git", desc="Vim keys, patches and many accounts"),
    dict(name="NeoMutt", icon="gear", desc="Full control, if you write the config"),
    dict(name="Alpine", icon="list", desc="Every key is shown on the screen"),
    dict(name="meli", icon="rss", desc="JMAP, notmuch and Usenet together"),
    dict(name="Himalaya", icon="terminal", desc="Scripts and cron jobs, with JSON output"),
], title="Pick by how you want to work")
header_md(S, "tui-email-clients-header.svg", "Best TUI email clients in 2026: a terminal inbox with three unread messages")

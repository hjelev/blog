import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# PC games of early 2027 on Linux and the Steam Machine (2026-12-30)
P = IMG + "early-2027-games-"
m = [box(590, 62, 370, 236, "panel", "line", rx=14)]
rows = [("15 Jan", "Stranger Than Heaven", "yellow"), ("28 Jan", "Tropico 7", "yellow"), ("4 Feb", "Metro 2039", "yellow"),
        ("16 Feb", "Witchfire 1.0", "green"), ("23 Feb", "Fable", "yellow"), ("4 Mar", "Cassette Beasts 2002", "green")]
for i, (d, n, c) in enumerate(rows):
    y = 98 + i * 35
    m += [f'<circle cx="616" cy="{y-5}" r="6" fill="{C[c]}"/>', T(634, y, d, 15, "muted", mono=True), T(712, y, n, 16, "text", bold=True)]
header(P + "header.svg", "Gaming · Linux", ["Early 2027 games", "on Linux"],
       "18 PC releases, January to March", chip="3 safe · 11 likely · 4 wait", accent="green", motif=m)
timeline(P + "timeline.svg", [("15 Jan", "Stranger Than Heaven", "blue"), ("28 Jan", "Tropico 7 and Witchbrook", "blue"),
    ("4 Feb", "Metro 2039", "blue"), ("16 Feb", "Witchfire 1.0", "green"), ("23 Feb", "Fable", "blue"),
    ("4 Mar", "Cassette Beasts 2002", "green")], title="Six dates to remember", sub="Green: already rated Verified, or has a Linux version")
decision(P + "preorder.svg", "Is it online, with no word on Linux?",
    ("Wait for launch reports", "Anti-cheat can block a game completely, and a faster PC won't fix it"),
    ("A pre-order is low risk", "Refundable before release, then 14 days if under 2 h played"),
    title="Should you pre-order on Linux?", yes_state="yellow", no_state="green")

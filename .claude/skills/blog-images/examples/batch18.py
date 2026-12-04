import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# steam next fest february 2027 cancelled
SLUG = "steam-next-fest-february-2027-cancelled"
# right side: Valve's official June 2027 Next Fest capsule (store.steampowered.com/sale/nextfest), unmodified
import base64
ART = "/tmp/claude-1000/s/747282152149/scratchpad/nf/cap-embed.jpg"
b64 = base64.b64encode(open(ART, "rb").read()).decode()
X, Y, W, H = 560, 46, 400, 225
m = [f'<defs><clipPath id="capclip"><rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="12"/></clipPath></defs>'
     f'<rect x="{X+8}" y="{Y+10}" width="{W}" height="{H}" rx="12" fill="#000" opacity="0.45"/>'
     f'<image x="{X}" y="{Y}" width="{W}" height="{H}" clip-path="url(#capclip)" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{b64}"/>'
     f'<rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="12" fill="none" stroke="#343946" stroke-width="2"/>',
     pill(560, 292, "Feb 2027: cancelled", "red", size=14, h=36)[0],
     pill(770, 292, "June: the goal", "green", size=14, h=36)[0]]
header(IMG + "next-fest-cancel-header.svg", "Gaming · Steam · Indie", ["Steam Next Fest:", "February is off"],
       "Valve cancels the Feb 2027 edition. Too many games and demos are waiting for review.",
       chip="Announced Nov 30, 2026", accent="red", chip_color="yellow", motif=m)

stats(IMG + "next-fest-cancel-stats.svg", [
    ("8,000+", "demos at the last fest", "About 3x October 2024 (Aftermath)", "yellow"),
    ("3,765", "Steam releases, Oct 2026", "vs about 2,000 in Oct 2025 (SteamDB)", "orange"),
    ("40%+", "2026 releases with AI disclosure", "Near 50% in October (Ars Technica)", "blue"),
], title="Why Steam's review queue is overflowing", sub="Valve gave no figures: these come from press and SteamDB")

timeline(IMG + "next-fest-cancel-timeline.svg", [
    ("Oct 2026", "Last Next Fest, biggest one yet", "green"),
    ("Nov 30", "Valve cancels the February edition", "red"),
    ("Feb 2027", "No Next Fest, no replacement", "red"),
    ("Early 2027", "Valve shares details of the changes", "blue"),
    ("Jun 14–21", "June 2027 fest, Valve's goal", "yellow"),
], title="Next Fest: what happens when", sub="June is a goal, not a promise")

decision(IMG + "next-fest-cancel-devs.svg", "Can you hold your launch until after the June 2027 Next Fest?",
    ("Yes: aim for June", "Register again (Feb sign-ups don't carry over), put the demo live early, submit builds well before the deadline."),
    ("No: no Next Fest for you", "Next Fest is for unreleased games only, with no exceptions."),
    options=[("Demo now", "Collect wishlists before launch", "works either way"),
             ("Launch on schedule", "Streamers, press, Discord, community", None),
             ("itch.io festival", "If it lands before your launch", None)],
    title="Had a February Next Fest planned? Your options")

header_md(SLUG, "next-fest-cancel-header.svg", "Valve has cancelled the February 2027 Steam Next Fest because of a game and demo review backlog")
insert_after(SLUG, "Either way, the event has roughly tripled", "next-fest-cancel-stats.svg",
    "Over 8,000 demos at the last Next Fest, 3,765 Steam releases in October 2026, and over 40% of 2026 releases with an AI disclosure")
insert_after(SLUG, "More details are due in early 2027.", "next-fest-cancel-timeline.svg",
    "Timeline: October 2026 Next Fest, cancellation on November 30, no February 2027 fest, details in early 2027, June 2027 as Valve's goal")
insert_after(SLUG, "3. **Release the demo anyway.**", "next-fest-cancel-devs.svg",
    "Decision chart for developers: launching before June means no Next Fest; otherwise re-register for June and put the demo live early")

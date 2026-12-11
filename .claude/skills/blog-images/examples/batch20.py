import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# The Game Awards 2026 on Linux / Steam Deck
trophy=('<g transform="translate(600 70)" fill="none" stroke="#febc2e" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">'
 '<path d="M35 0 H125 V50 Q125 100 80 100 Q35 100 35 50 Z"/><path d="M35 15 H5 Q5 62 42 68"/><path d="M125 15 H155 Q155 62 118 68"/>'
 '<path d="M80 100 V135"/><path d="M45 160 V150 Q45 135 60 135 H100 Q115 135 115 150 V160 Z"/></g>')
m=[trophy,link(775,145,835,145),logo("steam",855,95,100),
   box(590,262,370,58,"panel","line",rx=12)+T(612,298,"Deck Verified",19,"text",bold=True,mono=True)+T(940,298,"5 of 10",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"game-awards-2026-header.svg","Gaming · The Game Awards",["Game Awards 2026","on Steam Deck"],"Which winners can you actually play on Linux?",chip="GOTY: not on PC yet",accent="yellow",chip_color="yellow",motif=m)

stats(IMG+"game-awards-2026-stats.svg",[
 ("8","awards for GTA VI","Game of the Year included, and no PC version","red"),
 ("10","winners on Steam","Counting each game once, however many it won","blue"),
 ("5","Deck Verified","The other five are rated Unsupported","green"),
 ("1","native Linux build","Mina the Hollower; the rest use Proton","yellow")],
 title="The Game Awards 2026, seen from Linux",sub="Steam ratings checked on December 11, 2026")

cards(IMG+"game-awards-2026-unsupported.svg",[
 dict(name="Too heavy",icon="chip",accent="yellow",tag="performance",tag_color="yellow",desc="Dawnwalker and Crimson Desert. They start on SteamOS, but the Deck is too slow."),
 dict(name="Blocked",icon="block",accent="red",tag="anti-cheat",tag_color="red",desc="Marvel Tōkon. Faster hardware doesn't help: the Steam Machine is blocked too."),
 dict(name="Not supported",icon="warning",accent="orange",tag="at your own risk",tag_color="orange",desc="Where Winds Meet. Valve says no, ProtonDB players say it runs."),
 dict(name="Wrong device",icon="desktop",accent="blue",tag="VR",tag_color="blue",desc="Little Nightmares VR needs a headset, such as the Steam Frame."),
],title="What \"Unsupported\" really means",sub="Five winners, four different reasons",cols=2)

timeline(IMG+"game-awards-2026-timeline.svg",[
 ("Dec 17, 2026","Steam Winter Sale starts","blue"),
 ("Apr 27, 2027","Injustice 3","green"),
 ("2027","Armored Core: Prisoner's Vigil, Judas, KOTOR Remake","green"),
 ("2028","The Witcher 4, Dead Rising, It Takes Another Two","yellow"),
 ("No date","Ace Attorney: Next Chapter","dim")],
 title="What to wishlist after the show",sub="Announced windows for games that already have a Steam page")

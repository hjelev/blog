import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# my survivors-like games by playtime (2026-12-19)
m=[logo("steam",590,80,96)]
m+=[link(700,128,760,128)]
m+=[box(770,60,190,140,"panel","red",rx=14,sw=2)+T(865,118,"22.9 h",34,"red",bold=True,mono=True,anchor="middle")+T(865,152,"played",17,"muted",mono=True,anchor="middle")+T(865,180,"#1 Vampire S.",15,"text",mono=True,anchor="middle")]
m+=[box(590,230,370,64,"panel","line",rx=12)+T(612,270,"8 games",19,"text",bold=True,mono=True)+T(940,270,"~108 h",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"survivors-like-header.svg","Gaming · Steam library",["Every Vampire Survivors-","style game I own"],"Sorted by my playtime, with ratings, Steam Machine status and prices",chip="Vampire Survivors · Halls of Torment · Brotato",accent="red",chip_color="blue",motif=m)
stats(IMG+"survivors-like-numbers.svg",[
  ("~108 h","I've played","Vampire Survivors: 22.9 h","green"),
  ("7/8","Steam Machine Verified","HoloCure: Playable","yellow"),
  ("$44.60","7 paid games, full price","$21.41 at lowest, HoloCure free","blue"),
  ("99.0%","best Steam rating","HoloCure (free)","red")],
  title="The 8 games in four numbers",sub="Steam data checked on December 19, 2026")

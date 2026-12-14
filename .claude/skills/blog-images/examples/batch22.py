import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# top 25 pixel-art games by Steam rating (2026-12-15)
m=[logo("steam",590,80,96)]
m+=[link(700,128,760,128)]
m+=[box(770,60,190,140,"panel","yellow",rx=14,sw=2)+T(865,118,"195 h",34,"yellow",bold=True,mono=True,anchor="middle")+T(865,152,"played",17,"muted",mono=True,anchor="middle")+T(865,180,"#1 Stardew",15,"text",mono=True,anchor="middle")]
m+=[box(590,230,370,64,"panel","line",rx=12)+T(612,270,"33 games",19,"text",bold=True,mono=True)+T(940,270,"~863 h",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"top-pixel-games-header.svg","Gaming · Steam library",["33 top-rated","pixel-art games"],"Steam's favourites from my library, sorted by how much I've played them",chip="Stardew · Core Keeper · Terraria",accent="yellow",chip_color="blue",motif=m)
stats(IMG+"top-pixel-games-numbers.svg",[
  ("~863 h","I've played","Stardew Valley: 195 h","green"),
  ("31/33","93%+ positive","best: Stardew, 98.5%","yellow"),
  ("3.5 M","Steam reviews","Terraria alone: 1.26 M","blue"),
  ("26/33","Steam Machine Verified","the other 7 Playable","orange")],
  title="The 33 games in four numbers",sub="Steam data checked on December 15, 2026")

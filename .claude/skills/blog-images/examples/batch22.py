import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# top 25 pixel-art games by Steam rating (2026-12-15)
m=[logo("steam",590,80,96)]
m+=[link(700,128,760,128)]
m+=[box(770,60,190,140,"panel","yellow",rx=14,sw=2)+T(865,118,"98.5%",34,"yellow",bold=True,mono=True,anchor="middle")+T(865,152,"positive",17,"muted",mono=True,anchor="middle")+T(865,180,"#1 Stardew",15,"text",mono=True,anchor="middle")]
m+=[box(590,230,370,64,"panel","line",rx=12)+T(612,270,"25 games",19,"text",bold=True,mono=True)+T(940,270,"all ≥ 94%",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"top-pixel-games-header.svg","Gaming · Steam library",["My 25 best-rated","pixel-art games"],"The pixel-art games in my Steam library, ranked by Steam user reviews",chip="Stardew · Terraria · Dead Cells",accent="yellow",chip_color="blue",motif=m)
stats(IMG+"top-pixel-games-numbers.svg",[
  ("94.4%","the lowest score","#25 CARRION; #1: 98.5%","yellow"),
  ("3.3 M","Steam reviews","Terraria alone: 1.26 M","blue"),
  ("~573 h","I've played","Stardew Valley: 195 h","green"),
  ("19/25","Steam Machine Verified","the other 6 Playable","orange")],
  title="The top 25 in four numbers",sub="Steam data checked on December 15, 2026")

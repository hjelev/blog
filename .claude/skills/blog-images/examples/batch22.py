import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# my 35 most-played pixel-art games (2026-12-15)
m=[logo("steam",590,80,96)]
m+=[link(700,128,760,128)]
m+=[box(770,60,190,140,"panel","yellow",rx=14,sw=2)+T(865,118,"199 h",34,"yellow",bold=True,mono=True,anchor="middle")+T(865,152,"played",17,"muted",mono=True,anchor="middle")+T(865,180,"#1 Centauri",15,"text",mono=True,anchor="middle")]
m+=[box(590,230,370,64,"panel","line",rx=12)+T(612,270,"50 games",19,"text",bold=True,mono=True)+T(940,270,"~1,786 h",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"top-pixel-games-header.svg","Gaming · Steam library",["My 50 most-played","pixel-art games"],"Sorted by my playtime, with what Steam players think of each one",chip="Planet Centauri · Stardew · Core Keeper",accent="yellow",chip_color="blue",motif=m)
stats(IMG+"top-pixel-games-numbers.svg",[
  ("~1,786 h","I've played","Planet Centauri: 199 h","green"),
  ("28/50","90%+ positive","best: Stardew, 98.5%","yellow"),
  ("3.4 M","Steam reviews","Terraria alone: 1.26 M","blue"),
  ("34/50","Steam Machine Verified","15 Playable, 1 not tested","orange")],
  title="The 50 games in four numbers",sub="Steam data checked on December 15, 2026")

import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# steam games under 300 MB
m=[logo("steam",590,80,96)]
m+=[link(700,128,760,128)]
m+=[box(770,60,190,140,"panel","yellow",rx=14,sw=2)+T(865,118,"< 300",34,"yellow",bold=True,mono=True,anchor="middle")+T(865,152,"MB each",17,"muted",mono=True,anchor="middle")+T(865,180,"20 games",15,"text",mono=True,anchor="middle")]
m+=[box(590,230,370,64,"panel","line",rx=12)+T(612,270,"2.7 GB total",19,"text",bold=True,mono=True)+T(940,270,"~480 h",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"small-steam-games-header.svg","Gaming · Steam library",["20 small games,","480 hours"],"The most-played games in my Steam library that install in under 300 MB",chip="Banished · Spelunky · Risk of Rain",accent="yellow",chip_color="blue",motif=m)
stats(IMG+"small-steam-games-numbers.svg",[
  ("20","games under 300 MB","the most-played of 131","yellow"),
  ("2.7 GB","for all 20 together","Windows install sizes","blue"),
  ("~480 h","played in total","Banished alone: 94 h","green"),
  ("17/20","OK on Steam Deck","9 Verified, 8 Playable","orange")])

# small pixel-art games
m=[logo("steam",590,80,96)]
m+=[link(700,128,760,128)]
m+=[box(770,60,190,140,"panel","green",rx=14,sw=2)+T(865,118,"≤ 163",34,"green",bold=True,mono=True,anchor="middle")+T(865,152,"MB each",17,"muted",mono=True,anchor="middle")+T(865,180,"pixel art",15,"text",mono=True,anchor="middle")]
m+=[box(590,230,370,64,"panel","line",rx=12)+T(612,270,"1.9 GB total",19,"text",bold=True,mono=True)+T(940,270,"~255 h",19,"yellow",bold=True,mono=True,anchor="end")]
header(IMG+"small-pixel-games-header.svg","Gaming · Steam library",["20 tiny pixel","games I played"],"The smallest pixel-art games in my library with more than an hour on the clock",chip="Risk of Rain · Bleed · Full Bore",accent="green",chip_color="blue",motif=m)
stats(IMG+"small-pixel-games-numbers.svg",[
  ("20","pixel-art games","played for over 1 h","green"),
  ("1.9 GB","for all 20 together","Windows install sizes","blue"),
  ("~255 h","played in total","Risk of Rain alone: 46 h","yellow"),
  ("163 MB","the biggest one","the smallest is 10 MB","orange")])

import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# 34 survivors-likes for the Steam Deck and Steam Machine, most under $10 (2026-12-19)
m=[logo("steam",590,80,96)]
m+=[link(700,128,760,128)]
m+=[box(770,60,190,140,"panel","yellow",rx=14,sw=2)+T(865,118,"$9.99",34,"yellow",bold=True,mono=True,anchor="middle")+T(865,152,"most expensive",15,"muted",mono=True,anchor="middle")+T(865,180,"in the sale",15,"text",mono=True,anchor="middle")]
m+=[box(590,230,370,64,"panel","line",rx=12)+T(612,270,"34 games",19,"text",bold=True,mono=True)+T(940,270,"30 Verified",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"survivors-under-10-header.svg","Gaming · Survivors-likes",["34 survivors-likes for","the couch, most under $10"],"Steam Deck and Steam Machine status, ratings and lowest prices for each",chip="Megabonk · Vampire Survivors · Brotato · Boneraiser Minions",accent="yellow",chip_color="blue",motif=m)
stats(IMG+"survivors-under-10-numbers.svg",[
  ("34","survivors-likes","8 I own, 26 I don't yet","blue"),
  ("30/34","Steam Machine Verified","25 on the Steam Deck","green"),
  ("$175.62","all 33 paid games today","$297.34 at full price","yellow"),
  ("17","under $5 in the sale","every one under $10","red")],
  title="The list in four numbers",sub="Steam data checked on December 19, 2026")

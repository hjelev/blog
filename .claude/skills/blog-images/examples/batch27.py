import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# City builders I own, on my wishlist and off it, with Winter Sale prices vs lows (2026-12-24)
m=[logo("steam",590,80,96)]
m+=[link(700,128,760,128)]
m+=[box(770,60,190,140,"panel","yellow",rx=14,sw=2)+T(865,118,"13/16",34,"yellow",bold=True,mono=True,anchor="middle")+T(865,152,"at their lowest",15,"muted",mono=True,anchor="middle")+T(865,180,"Steam price",15,"text",mono=True,anchor="middle")]
m+=[box(590,230,370,64,"panel","line",rx=12)+T(612,270,"9 owned",19,"text",bold=True,mono=True)+T(940,270,"269 hours",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"city-builders-header.svg","Gaming · City builders",["25 city builders: owned,","wishlisted and on sale"],"My playtime, plus Winter Sale prices against their all-time lows",chip="Dawn of Man · Banished · Against the Storm · Frostpunk",accent="yellow",chip_color="blue",motif=m)
bars(IMG+"city-builders-playtime.svg",[
  ("Dawn of Man",95.5,"green"),("Banished",93.9,"green"),("Rise to Ruins",33.8,"green"),
  ("Tropico 4",24.4,"blue"),("Megapolis",7.9,"blue"),("Tropico 5",5.0,"blue"),
  ("Cities: Skylines",4.7,"blue"),("Reprisal Universe",4.0,"blue"),("Surviving Mars",0.1,"blue")],
  title="Hours played, by game",sub="My top three, in green, make up 83% of the total",fmt=lambda v:f"{v:.1f} h")

import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# top 10 most-played games of the last five years
m=[logo("steam",590,80,96)]
m+=[link(700,128,760,128)]
m+=[box(770,60,190,140,"panel","yellow",rx=14,sw=2)+T(865,118,"2,490",34,"yellow",bold=True,mono=True,anchor="middle")+T(865,152,"hours",17,"muted",mono=True,anchor="middle")+T(865,180,"10 games",15,"text",mono=True,anchor="middle")]
m+=[box(590,230,370,64,"panel","line",rx=12)+T(612,270,"#1 Valheim",19,"text",bold=True,mono=True)+T(940,270,"532 h",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"top-games-header.svg","Gaming · Steam library",["My 10 most-played","games since 2021"],"The games I've sunk the most hours into, from a library of 763",chip="Valheim · Grim Dawn · The Witcher 3",accent="yellow",chip_color="blue",motif=m)
stats(IMG+"top-games-numbers.svg",[
  ("2,490 h","in these 10 games","about 104 days","yellow"),
  ("43%","of all hours in the","284 games since 2021","blue"),
  ("10/10","OK on Steam Deck","5 Verified, 5 Playable","green"),
  ("185 h","of Odyssey on the Deck","almost all of it","orange")])
rows=[("Valheim",532,"yellow"),("Grim Dawn",352,"dim"),("The Witcher 3",288,"yellow"),("AC IV Black Flag",219,"yellow"),
      ("Diablo IV",210,"yellow"),("Planet Centauri",199,"blue"),("AC Odyssey",196,"yellow"),("Stardew Valley",195,"blue"),
      ("No Man's Sky",170,"yellow"),("Far Cry 5",129,"dim")]
bars(IMG+"top-games-hours.svg",rows,title="Hours played, all time",sub="[[yellow|Yellow]]: played in 2026 · [[blue|blue]]: last played in 2025 · [[dim|grey]]: not since 2022–2023",unit=" h",label_w=200)

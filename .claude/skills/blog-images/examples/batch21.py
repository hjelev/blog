import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# Path of Exile 2 1.0 on Steam Machine
m=[logo("steam",600,80,110),link(725,135,790,135),
   box(800,85,160,100,"panel","line",rx=12)+T(880,128,"1.0",34,"yellow",bold=True,anchor="middle")+T(880,162,"free-to-play",15,"muted",mono=True,anchor="middle"),
   box(590,262,370,58,"panel","line",rx=12)+T(612,298,"Steam Machine",19,"text",bold=True,mono=True)+T(940,298,"Verified",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"poe2-1-0-header.svg","Gaming · Path of Exile 2",["Path of Exile 2","is out of beta"],"Version 1.0 is free-to-play, and it runs on Linux",chip="Released Dec 11, 2026",accent="yellow",chip_color="yellow",motif=m)

stats(IMG+"poe2-1-0-stats.svg",[
 ("958k","peak players","Concurrent, all platforms, launch weekend","yellow"),
 ("$0","to start","Early Access cost at least $29.99","green"),
 ("155 GB","install size","Steam's figure; an SSD is recommended","orange"),
 ("702","ProtonDB reports","Rated Platinum","blue")],
 title="Path of Exile 2 1.0 in four numbers",sub="Checked on December 14, 2026")

cards(IMG+"poe2-1-0-new.svg",[
 dict(name="Acts 5 and 6",icon="globe",accent="yellow",tag="campaign",tag_color="yellow",desc="The campaign now has all six acts, adding 24 areas and 18 bosses."),
 dict(name="The Shadow",icon="user",accent="purple",tag="new class",tag_color="purple",desc="Daggers, traps and stealth. Ascendancies: Assassin and Infiltrator."),
 dict(name="The Duelist",icon="user",accent="blue",tag="new class",tag_color="blue",desc="Swords, stances and timed attacks. Ascendancies: Knight and Master-at-Arms."),
 dict(name="Conquerors league",icon="house",accent="orange",tag="league",tag_color="orange",desc="Pick one of three factions and besiege castles."),
],title="What 1.0 adds",sub="Plus a passive tree refresh, 40+ new uniques and 70+ reworked ones",cols=2)

timeline(IMG+"poe2-1-0-timeline.svg",[
 ("Dec 6, 2024","Early Access opens, paid","blue"),
 ("Apr 4, 2025","0.2 Dawn of the Hunt","dim"),
 ("Dec 12, 2025","0.4 The Last of the Druids","dim"),
 ("May 29, 2026","0.5 Return of the Ancients","dim"),
 ("Dec 11, 2026","1.0, free-to-play","green")],
 title="Two years in Early Access",sub="The major updates between Early Access and 1.0")

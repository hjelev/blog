import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# Brotato Steam Workshop suspended over malware mods (2026-12-24)
m=[logo("steam",590,70,90), link(690,115,750,115), icon("package",760,60,110,accent="yellow"), icon("bug",880,75,80,accent="red")]
m+=[box(590,215,370,84,"panel","red",rx=12)+T(612,250,"Some-Mod.zip",17,"text",bold=True,mono=True)+T(612,280,"└ helper.dll",17,"red",mono=True)]
header(IMG+"brotato-mods-header.svg","Security · Brotato",["Brotato's Workshop","had malware mods"],"How to check yours on Linux and Steam Deck",chip="steamapps/workshop/content/1942280",accent="red",motif=m)
flow(IMG+"brotato-mods-flow.svg","How a Workshop mod gets to run",[
  dict(t="Subscribe",d="one click"),
  dict(t="Steam",d="downloads a zip"),
  dict(t="Mod loader",d="loads the zip",state="yellow"),
  dict(t="Mod code",d="your permissions",state="red")],
  note="The mod's code can reach everything your user account can.")
terminal(IMG+"brotato-mods-scan.svg",[
  ("$","python3 check-mods.py"),
  ("out","2 Steam libraries, 4 Workshop items for app 1942280"),
  ("",""),
  ("out","…/workshop/content/1942280/1000000002"),
  ("hl","LOOK     Test-CopyMod.zip > …/mod_main.gd: OS.execute"),
  ("err","BINARY   Test-CopyMod.zip > …/helper.dll"),
  ("err","BINARY   Test-CopyMod.zip > …/icon.png")],
  title="The script on a harmless test mod",sub="Paths shortened. The fake icon.png starts with a Windows program header.")

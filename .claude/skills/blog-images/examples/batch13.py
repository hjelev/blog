import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# steam machine vs steam deck
m=[box(580,70,170,220,"panel","line",rx=14)+logo("steamdeck",625,95,80)+T(665,218,"Steam Deck",17,"text",bold=True,anchor="middle")+T(665,252,"$789",28,"blue",bold=True,mono=True,anchor="middle")]
m+=[T(770,188,"vs",20,"muted",mono=True,anchor="middle")]
m+=[box(790,70,170,220,"panel","yellow",rx=14,sw=2)+logo("steam",835,95,80)+T(875,218,"Steam Machine",17,"text",bold=True,anchor="middle")+T(875,252,"$1,049",28,"yellow",bold=True,mono=True,anchor="middle")]
header(IMG+"steam-machine-vs-deck-header.svg","SteamOS · hardware",["Steam Machine","vs Steam Deck"],"Specs, prices and who should buy which, now the waitlist is gone",chip="$260 apart at 512 GB",accent="yellow",chip_color="blue",motif=m)
bars(IMG+"steam-machine-vs-deck-prices.svg",[
  ("Deck LCD 64 GB · 2022",399,"dim","launch entry model, now discontinued"),
  ("Deck OLED 512 · 2023",549,"muted","until 27 May 2026"),
  ("Deck OLED 512 · now",789,"blue",None),
  ("Deck OLED 1 TB · now",949,"blue",None),
  ("Steam Machine 512",1049,"yellow","no controller included"),
  ("Steam Machine 2 TB",1349,"yellow","limited supply")],
  title="What a SteamOS box costs in November 2026",sub="US prices; the RAM shortage drove both 2026 jumps",max_v=1400,fmt=lambda v:f"${v:,}")
stats(IMG+"steam-machine-vs-deck-numbers.svg",[
  ("5.5×","GPU compute","8.8 vs 1.6 TFLOPS FP32","yellow"),
  ("8 GB","GDDR6 just for the GPU","the Deck shares 16 GB","blue"),
  ("1080p30","Steam Machine Verified","Deck Verified games count automatically","green"),
  ("1×16 GB","DDR5, single channel","second SO-DIMM slot is empty","orange")],title="The performance gap in four numbers")
decision(IMG+"steam-machine-vs-deck-choose.svg","Will you play away from the TV?",
  ("Steam Deck OLED","$789 with screen, battery and controls; streams from a PC at home too"),
  ("TV or monitor only","then it depends on what you already own"),
  options=[("Steam Machine","No gaming PC yet: new AAA at 1080p–1440p, Ethernet, CEC","$1,049 + controller"),
           ("SteamOS on your PC","Already have a gaming PC: install SteamOS or Bazzite",None),
           ("Stream to the TV","Keep the PC where it is: Steam Link or Moonlight",None)],
  title="Which one to buy",yes_state="green",no_state="yellow")
S="steam-machine-vs-steam-deck"
header_md(S,"steam-machine-vs-deck-header.svg","Steam Machine vs Steam Deck: $1,049 vs $789 at 512 GB, compared on specs, price and who should buy which")
insert_after(S,"The controller isn't included; bundles cost more.","steam-machine-vs-deck-prices.svg","Bar chart: Steam Deck went from $399 (LCD, 2022) and $549 (OLED) to $789 and $949 in May 2026; the Steam Machine costs $1,049 and $1,349")
insert_after(S,"In practice: games that the Deck","steam-machine-vs-deck-numbers.svg","The Steam Machine has about 5.5 times the Deck's GPU compute and 8 GB of dedicated GDDR6, targets 1080p30 for Verified games, and ships with one 16 GB DDR5 stick")
insert_after(S,"The first question is where you'll play.","steam-machine-vs-deck-choose.svg","Decision: play away from the TV means a Steam Deck OLED; TV-only players buy a Steam Machine if they have no gaming PC, otherwise install SteamOS or Bazzite on their PC or stream it to the TV")

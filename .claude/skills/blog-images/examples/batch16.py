import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# steam winter sale 2026 prep
m=[logo("steam",590,80,96)]
m+=[link(700,128,760,128)]
m+=[box(770,60,190,140,"panel","blue",rx=14,sw=2)+T(865,112,"Dec 17",34,"blue",bold=True,mono=True,anchor="middle")+T(865,146,"to Jan 4",17,"muted",mono=True,anchor="middle")+T(865,176,"10:00 PT",15,"text",mono=True,anchor="middle")]
m+=[box(590,230,370,64,"panel","line",rx=12)+T(612,270,"12 wishlist picks",19,"text",bold=True,mono=True)+T(940,270,"12/12 Deck",19,"green",bold=True,mono=True,anchor="end")]
header(IMG+"steam-winter-sale-header.svg","Gaming · Steam sale",["Steam Winter Sale","2026: get ready"],"Dates, the buy-now-or-wait rule, and 12 games from my library worth wishlisting",chip="Dec 17, 2026 – Jan 4, 2027",accent="blue",chip_color="yellow",motif=m)

timeline(IMG+"steam-winter-sale-timeline.svg",[
  ("Nov 23–30","Steam Awards nominations (closed)","dim"),
  ("Dec 1","Today: prices in this post checked","muted"),
  ("Dec 3","Earliest buy that's still refundable on Dec 17","yellow"),
  ("Dec 17","Sale starts 10:00 PT; Steam Awards voting opens","blue"),
  ("Jan 4","Sale ends 10:00 PT","orange")],
  title="Winter Sale 2026 key dates",sub="Steam refunds: within 14 days of purchase and under 2 hours played")

decision(IMG+"steam-winter-sale-decision.svg",
  "Is the game already at (or close to) its all-time low price today?",
  ("Buy it now","Bought on Dec 3 or later, you can still refund it if it gets cheaper on Dec 17."),
  ("Wishlist it and wait","Steam emails you when a wishlisted game is discounted. Check the wishlist on Dec 17, sorted by discount."),
  title="Buy now or wait for December 17?", no_state="yellow")

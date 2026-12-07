# Content for 2026-12-07 batch
DATE="2026-12-07"
PH="905-452-4298"
SIGN="Krishna Rander, Realtor® | PROPERTY.CA INC., Brokerage"
RAW="https://raw.githubusercontent.com/krishnamaheshwari07/keyswithkrishna_realtor/main/posts/"+DATE+"/"
CTAW="Call nine oh five, four five two, four two nine eight."
CHK_B="Want the full step-by-step list? Comment CHECKLIST for my free buyer checklist."
INFO="Comment INFO to get full details, or call 905-452-4298."
GEN="General information only. Not legal advice."
GENT="General information only. Not legal, tax or mortgage advice."

def R(**k): return k


REELS=[
R(id="r1",time="11:00",theme="dark",tag="BUYING PROCESS",area="OAKVILLE",fmt="step-by-step (buying process: utilities and internet before closing day)",aud="buyer",
 hook="Oakville closing. *Lights off day one?",kick="CALL BEFORE KEYS",hprop="movingbox",hsay="Oakville closing day. Lights off already?",
 pts=[("Start date","calendar","Confirm your closing date with your lawyer. Start utilities from that day.","First, confirm the exact closing date with your lawyer, and ask your providers to start service from that day."),
      ("Open accounts","movingbox","Call your hydro, gas and water providers to open accounts in your name.","Next, call your hydro, gas and water providers and open the accounts in your name."),
      ("Final readings","clipboard","Ask your lawyer to request final meter readings for closing day.","Now the twist. Then, ask your lawyer to request final meter readings for closing day, so the seller's last bills stay with the seller."),
      ("Internet install","calendar","Book internet early. Installs can take days or even weeks.","Finally, book your internet early, because installs can take days or even weeks.","Providers and timelines vary.")],
 cta="Like, comment and *share with an Oakville buyer",csay="Like, comment and share this with someone closing in Oakville. "+CTAW,
 fine=GEN,
 cap="Oakville closing. Lights off day one?\n\nClosing in Oakville? Four ideas to line up before you get the keys, and to confirm with your real estate lawyer: 1) Confirm the exact closing date, then ask your providers to start service from that day. 2) Call your hydro, gas and water providers to open accounts in your name. 3) Ask your lawyer to request final meter readings for closing day, so the seller's last bills are settled on their side. 4) Book internet early, since installs can take days or even weeks. Providers, timelines and what is adjusted on closing vary by deal.\n\n"+CHK_B+"\n\n"+GEN,
 tags="#oakvillerealestate #haltonregion #homebuyingtips #keyswithkrishna",
 pattern="7 specific scene cold open (closing day, no power)",trigger="fear of a dark, cold first night, relief from a simple call list",share="the partner buying with you"),
R(id="r2",time="19:00",theme="cream",tag="MARKET WATCH",area="CANADA",fmt="market watch (Bank of Canada Dec 9 decision preview: Reuters poll, Desjardins, per $1M example)",aud="buyer",series="market-watch",mood="tense",
 hook="24 of 30: *Dec. 9 hike.",kick="RATE DECISION",hprop="chart",hsay="Twenty-four of thirty economists expect December ninth hike.",
 clip={"source":"Reuters poll","date":"Dec 4, 2026","headline":"24 of 30 economists *expect Dec. 9 hike"},
 news=("Reuters poll","Dec 4, 2026","24 of 30 economists expect a quarter-point hike to 2.75%.","Reuters polled economists. Twenty-four of thirty expect the Bank of Canada to hike a quarter point on December ninth."),
 pts=[("Variable first","mortgage","Variable-rate mortgages may feel it first, since they follow the Bank's rate.","First, variable-rate mortgages may feel it first, because they follow the Bank's rate."),
      ("Per $1 million","calculator","Per $1,000,000, an example 4.50% to 4.75% adds about $140 a month.","Now the twist. Next, on every million dollars borrowed, a move from four point five to four point seven five percent adds about one hundred forty dollars a month.","Example rates, 25-year amortization. Not a forecast."),
      ("Fixed rates","chart","Fixed rates follow bond yields, not the Bank's rate directly.","Then, fixed rates follow bond yields, not the Bank's rate directly, so they can move differently."),
      ("What's next","calendar","Reuters: 15 of 28 see another hike in early 2027. Desjardins expects a hold.","Finally, Reuters says fifteen of twenty-eight see another hike in early twenty twenty-seven, while Desjardins expects the Bank to hold.","Forecasts can change. Not financial or mortgage advice.")],
 cta="Like, comment and *share with a mortgage owner",csay="Hike or hold? Like, comment and share this with someone with a mortgage. "+CTAW,
 fine="General information only. Not financial or mortgage advice.",
 cap="24 of 30: Dec. 9 hike.\n\nReuters polled economists (reported Dec 4, 2026): 24 of 30 expect the Bank of Canada to raise its overnight rate by 25 basis points to 2.75% on December 9. In the same poll, 15 of 28 economists predict at least one more hike in the first half of 2027, while Desjardins' economists (Dec 4, 2026) expect the Bank to be on hold throughout 2027. Sources disagree, and forecasts can change.\n\nWhat a 0.25% move could mean, per $1,000,000 borrowed (example only): at 4.50%, 25-year amortization, the monthly mortgage is about $5,535; at 4.75% it is about $5,675, about $140 more a month. Variable-rate mortgages follow the Bank's rate; fixed rates follow bond yields, not the Bank's rate directly. The rates are examples, not a quote.\n\nHike or hold? Comment your guess. Want help planning around your renewal? "+INFO+"\n\nForecasts can change. Not financial or mortgage advice.\nSources: Reuters poll via Kitco, Dec 4, 2026; Desjardins, Bank of Canada Preview, Dec 4, 2026; nesto.ca, Bank of Canada policy rate 2.50% as of Dec 4, 2026. Calculation (Canadian semi-annual compounding) by Krishna Rander's team.",
 tags="#bankofcanada #mortgagerates #canadarealestate #keyswithkrishna",
 pattern="3 number that demands explanation (24 of 30) + countdown to a dated event",trigger="anxiety about the Dec 9 decision, relief from a clear per-$1M number",share="the friend with a mortgage or a renewal coming"),
R(id="r3",time="20:00",theme="dark",tag="MONEY MATH",area="MILTON",fmt="money-math (everyday, $50K less borrowed vs a 0.5% lower rate on a $600K mortgage; timeless idea 3)",aud="buyer",series="money-math",math="everyday",extra=dict(idea=3),
 hook="Milton, $600K mortgage. *Chase the rate?",kick="0.5% VS $50K",hprop="calculator",hsay="Milton. Six hundred thousand mortgage. Chase the rate?",
 calc=[("Monthly mortgage, $600K","$3,439","$600,000 at 4.85%, 25 years","$3,439 a month","mortgage","First, a six hundred thousand dollar mortgage at four point eight five percent over twenty-five years is about thirty-four thirty-nine a month."),
       ("A rate 0.5% lower","$168","$3,439 - $3,271 at 4.35%","Saves $168 a month","chart","Next, shop down half a percent, to four point three five, and you save about one hundred sixty-eight dollars a month."),
       ("Borrow $50K less","$287","$3,439 - $3,152 on $550,000","Saves $287 a month","piggy","Now the twist. Then, borrow fifty thousand dollars less at the same rate, and you save about two hundred eighty-seven dollars a month.")],
 total=("Extra saved by borrowing less, about","$119","$287 saved vs $168 saved, every month","Example only: $600,000 vs $550,000 mortgage, 4.85% (nesto.ca uninsured 5-year fixed, as of Dec 4, 2026) vs 4.35%, 25 years, semi-annual compounding. Borrowing less needs a bigger down payment or a lower price. Not mortgage, tax or legal advice.","So all in, borrowing less saved about one hundred nineteen dollars more a month than the lower rate."),
 cta="Like, comment and *share with a Milton buyer",csay="Like, comment and share this with someone comparing mortgage rates. "+CTAW,
 fine="Example only. Not mortgage, tax or legal advice.",
 cap="Milton, $600K mortgage. Chase the rate?\n\nExample only, in Milton terms: a $600,000 mortgage, 25-year amortization, interest compounded semi-annually.\n1) At 4.85%: about $3,439 a month.\n2) A rate 0.5% lower (4.35%): about $3,271 a month, which saves about $168 a month.\n3) Borrowing $50,000 less ($550,000) at 4.85%: about $3,152 a month, which saves about $287 a month.\nBorrowing $50,000 less saves about $119 a month more than the 0.5% lower rate. Borrowing less means a bigger down payment or a lower price, and a lower rate can still matter, so compare both with your lender. Lenders also apply the stress test and debt ratios. Rounded to the dollar.\n\nPlanning a purchase in Milton? "+INFO+"\n\nExample only. Not mortgage, tax or legal advice.\nSources: nesto.ca, uninsured 5-year fixed 4.85% (as of Dec 4, 2026, checked Dec 7, 2026); OSFI minimum qualifying rate guideline. Calculations by Krishna Rander's team.",
 tags="#miltonontario #haltonregion #mortgagetips #keyswithkrishna",
 pattern="5 timing objection / 4 direct address with a stake (rate vs amount borrowed)",trigger="surprise that borrowing less can beat a lower rate",share="the friend rate shopping for a mortgage"),
R(id="r4",time="21:00",theme="cream",tag="BUYING PROCESS",area="HALTON HILLS (GEORGETOWN)",fmt="step-by-step (buying process: questions to ask your lender before you sign the mortgage)",aud="buyer",
 hook="Georgetown mortgage. *Penalty shock?",kick="BREAK IT EARLY",hprop="mortgage",hsay="Georgetown mortgage. Break it early. Penalty shock?",
 pts=[("Penalty method","calculator","Ask how the penalty is calculated: three months' interest or rate differential.","First, ask how the penalty is calculated: three months' interest, or an interest rate differential."),
      ("Prepayment room","piggy","Ask how much extra you can pay each year without a penalty.","Next, ask how much extra you can pay each year without a penalty."),
      ("Moving it","house","Ask if you can move the mortgage to a new home, and the fees.","Now the twist. Then, ask whether you can move the mortgage to a new home, and what it costs."),
      ("Renewal offers","calendar","Ask when renewal offers arrive. At renewal you can compare other lenders.","Finally, ask when renewal offers arrive, because at renewal you can compare other lenders.","Terms vary by lender. Read your mortgage documents.")],
 cta="Like, comment and *share with a Georgetown buyer",csay="Like, comment and share this with someone about to sign a mortgage. "+CTAW,
 fine=GEN,
 cap="Georgetown mortgage. Penalty shock?\n\nBuying in Georgetown? Four questions to ask your lender or mortgage professional before you sign: 1) How is the penalty calculated if you break the mortgage early: three months' interest or the interest rate differential? 2) How much extra can you pay each year without a penalty? 3) Can the mortgage move to a new home, and what does it cost? 4) When do renewal offers arrive, and can you compare other lenders at renewal? Terms vary by lender, so read your mortgage documents.\n\n"+CHK_B+"\n\n"+GEN,
 tags="#georgetownontario #haltonhills #mortgagetips #keyswithkrishna",
 pattern="2 cost of a mistake (penalty shock, no figure shown)",trigger="fear of an unexpected penalty, relief from four clear questions",share="the partner signing the mortgage with you"),
R(id="r5",time="22:30",theme="dark",tag="QUICK TIP",area="CALEDON",fmt="quick-tip (wood stove or fireplace insert: WETT inspection and insurance)",aud="buyer",
 hook="Caledon wood stove. *Insurance trouble?",kick="WETT REPORT?",hprop="shield",hsay="Caledon wood stove. Insurance trouble?",
 pts=[("Ask first","shield","Wood stove or insert? Ask for its WETT report, and call your insurer.","Quick tip: if that Caledon home has a wood stove or fireplace insert, ask for its WETT inspection report, and call your insurer before you waive conditions.","Insurer rules vary. A question to ask, not advice.")],
 cta="Like, comment and *share with a Caledon buyer",csay="Like, comment and share this with someone house hunting in Caledon. "+CTAW,
 fine=GEN,
 cap="Caledon wood stove. Insurance trouble?\n\nQuick tip for Caledon buyers: if a home has a wood stove or a fireplace insert, ask whether it has a WETT (Wood Energy Technology Transfer) inspection report, and call your insurer before you waive conditions, since insurers' requirements vary. Your home inspector or a WETT-certified inspector can explain what applies. This is a question to ask, not advice.\n\nBuying in Caledon? "+INFO+"\n\n"+GEN,
 tags="#caledon #peelregion #homebuyingtips #keyswithkrishna",
 pattern="6 tease + reveal (ask before you waive)",trigger="relief from avoiding an insurance surprise",share="a friend touring country homes in Caledon"),
]
FEEDS=[
R(id="f1",time="16:30",theme="dark",pill="MARKET UPDATE",area="PEEL REGION",
 h1="Peel Region: *4.8 months of supply.",
 bullets=["791 sales in November.","3,894 active listings.","Average price: $915,528."],
 fine="Source: TRREB Nov 2026 via Zoocasa, Dec 3, 2026.",
 cap="Peel Region: 4.8 months of supply.\n\nTRREB's November 2026 figures for Peel Region, as published by Zoocasa on Dec 3, 2026: 791 sales (down 22.2% from October, not seasonally adjusted), 1,750 new listings (down 28.9% from October), 3,894 active listings (down 10.9% from October), 4.8 months of inventory and an average selling price of $915,528. One month is not a trend and every home is different, so ask your Realtor® for recent sold prices near you.\nSource: TRREB November 2026 data via Zoocasa (zoocasa.com/blog/trreb-november-2026), published Dec 3, 2026, checked Dec 7, 2026.\n\nBuying or selling in Mississauga, Brampton or Caledon? "+INFO+"\n\n"+GEN,
 tags="#peelregion #mississaugarealestate #bramptonrealestate #keyswithkrishna",fmt="single post, market stats (Peel Region, Nov 2026)",pattern="3 number that demands explanation (4.8 months)"),
]
STORIES=[
R(id="s1",time="12:30",theme="dark",pill="NEW REEL",area="GTA",
 h1="Lower rate. *Smaller mortgage?",
 bullets=["New Reel tonight, 8 p.m.","Which saves more?","Real numbers worked out."],
 fine="Example only. Not mortgage advice.",
 cap="Lower rate. Smaller mortgage?\n\nNew Reel on my page tonight at 8 p.m.: on an example $600,000 mortgage, which saves more each month, a lower rate or borrowing less, worked out step by step.\n\nPlanning a purchase? "+INFO+"\n\nExample only. Not mortgage, tax or legal advice.",
 tags="#mortgagetips #homebuyingtips #keyswithkrishna",fmt="reel-teaser",pattern="4 direct address (teases tonight's money-math Reel)"),
R(id="s2",time="17:30",theme="cream",pill="NEW REEL",area="CANADA",
 h1="Dec. 9 rate call. *Your mortgage?",
 bullets=["New Reel tonight, 7 p.m.","What economists expect.","Worked out per $1,000,000."],
 fine="Source: Reuters poll via Kitco, Dec 4, 2026. Forecasts can change.",
 cap="Dec. 9 rate call. Your mortgage?\n\nNew Reel on my page tonight at 7 p.m.: what economists polled by Reuters expect from the Bank of Canada on Dec. 9, and what a quarter-point move could mean on an example mortgage.\n\nWant help planning around your renewal? "+INFO+"\n\nForecasts can change. Not financial or mortgage advice.",
 tags="#bankofcanada #mortgagerates #keyswithkrishna",fmt="reel-teaser",pattern="3 number/countdown (teases tonight's Market Watch Reel)"),
]

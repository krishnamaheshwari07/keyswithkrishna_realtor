# Content for 2026-12-10 batch
DATE="2026-12-10"
PH="905-452-4298"
SIGN="Krishna Rander, Realtor® | PROPERTY.CA INC., Brokerage"
RAW="https://raw.githubusercontent.com/krishnamaheshwari07/keyswithkrishna_realtor/main/posts/"+DATE+"/"
CTAW="Call nine oh five, four five two, four two nine eight."
CHK_B="Want the full step-by-step list? Comment CHECKLIST for my free buyer checklist."
INFO="Comment INFO to get full details, or call 905-452-4298."
GEN="General information only. Not legal advice."
GENT="General information only. Not legal, tax or mortgage advice."

CHK_S="Want the full step-by-step list? Comment CHECKLIST for my free seller checklist."

def R(**k): return k
FC="Forecasts can change. Not financial or mortgage advice."
REELS=[
R(id="r1",time="11:00",theme="cream",tag="BUYING PROCESS",area="OAKVILLE",fmt="step-by-step (buying process: financing condition, written lender approval)",aud="buyer",
 hook="Oakville financing condition. *Waive too soon?",kick="NOT IN WRITING?",hprop="mortgage",hsay="Oakville. Financing condition deadline. Waive too soon?",
 pts=[("Written approval","mortgage","Ask your lender for written approval, not just a verbal yes, before the deadline.","First, ask your lender for written approval, not just a verbal yes, before your deadline."),
      ("Appraisal","search","Ask whether the lender has valued the home yet, and if it matches your price.","Next, ask whether the lender has valued the home yet, and if that number matches your price."),
      ("Waiving it","lawyer","Waive the condition and you may have to close even if the loan falls through.","Now the twist. Then, remember that if you waive the condition, you may have to close even if the loan falls through."),
      ("Need time?","calendar","Need more time? Ask your Realtor about a signed written extension before the deadline.","Finally, if you need more time, ask your Realtor about a signed, written extension before the deadline.","Terms vary by agreement. Ask your lawyer.")],
 cta="Like, comment and *share with an Oakville buyer",csay="Like, comment and share this with someone buying in Oakville. "+CTAW,
 fine=GENT,
 cap="Oakville financing condition. Waive too soon?\n\nBuying in Oakville with a financing condition? Four things to line up before your deadline, to confirm with your lender and lawyer: 1) Ask your lender for written approval, not just a verbal yes. 2) Ask whether the lender has valued the home yet, and if it matches your price. 3) If you waive the condition, you may have to close even if the loan falls through. 4) Need more time? Ask your Realtor about a signed, written extension before the deadline. Terms vary by agreement.\n\n"+CHK_B+"\n\n"+GENT,
 tags="#oakvillerealestate #haltonregion #mortgagetips #keyswithkrishna",
 pattern="2 cost of a mistake (waiving the financing condition too soon, Oakville)",trigger="fear of being stuck closing without a loan, relief from four questions",share="the partner buying with you"),
R(id="r2",time="19:00",theme="dark",tag="MARKET WATCH",area="CANADA",fmt="Market Watch news (Bank of Canada Dec 9 decision, what it means for variable, fixed and renewing)",aud="buyer",series="market-watch",mood="tense",
 hook="Dec. 9 hike. *Your mortgage?",kick="2.75% NOW",hprop="chart",hsay="Rates just rose again. Is your mortgage next?",
 clip=dict(source="Canadian Press",date="Dec 9, 2026",headline="Bank of Canada *raises rate a quarter point to 2.75%"),
 news=("Canadian Press","Dec 9, 2026","Rate up 0.25 points to 2.75%. Next decision Jan. 27.","The Canadian Press reports the Bank of Canada raised its rate a quarter point, to two point seven five percent."),
 pts=[("Variable rates","calculator","Lowest 5-year variable: 3.65% to 3.90%. About $134 more a month per $1,000,000.","First, MoneySense reports the lowest five-year variable could go from three point six five to three point nine oh percent, about one hundred thirty-four dollars more a month per million borrowed.","Ratehub via MoneySense, Dec 9, 2026. 25-year amortization, example only."),
      ("Fixed rates","chart","Fixed rates follow bond yields, not the Bank. Lowest 5-year fixed: 4.39% on Dec. 8.","Now the twist. Next, fixed rates follow bond yields, not the Bank's rate, and the lowest five-year fixed was four point three nine percent on December eighth.","Ratehub via MoneySense, Dec 8, 2026."),
      ("Pause or more?","calendar","Markets see 76% odds of a hold Jan. 27. Some economists still expect more hikes.","Finally, markets see a seventy-six percent chance of a hold on January twenty-seventh, but some economists still expect more hikes.","Canadian Press (LSEG), MoneySense, Dec 9, 2026.")],
 cta="Like, comment and *share with someone renewing in 2027",csay="Like, comment and share this with someone renewing a mortgage next year. "+CTAW,
 fine=FC,
 cap="Dec. 9 hike. Your mortgage?\n\nThe Canadian Press reports (Dec 9, 2026) that the Bank of Canada raised its overnight rate by 0.25 percentage points to 2.75%, its second hike in a row. The next decision is Jan. 27, 2027.\nWhat it could mean (example only, per $1,000,000 borrowed, 25-year amortization, interest compounded semi-annually):\n1) Variable: MoneySense (Dec 9, 2026) reports Ratehub expects the lowest 5-year variable to go from 3.65% to 3.90%. That is about $5,072 to $5,206 a month, roughly $134 more.\n2) Fixed: rates follow Government of Canada bond yields, not the Bank's overnight rate. MoneySense reported the lowest advertised 5-year fixed at 4.39% on Dec 8, 2026.\n3) What next: the Canadian Press reports markets gave a 76% chance of a hold on Jan. 27 (LSEG); MoneySense notes a Reuters poll expecting at least one more hike. Sources disagree.\nPause or more hikes? Tell me your guess below.\n\nRenewing in 2027? "+INFO+"\n\n"+FC,
 tags="#bankofcanada #mortgagerates #GTArealestate #keyswithkrishna",
 pattern="4 direct address with a stake + dated event (Dec. 9 decision)",trigger="surprise and worry about the second hike, relief from a clear per-$1,000,000 example",share="a friend renewing their mortgage next year"),
R(id="r3",time="20:00",theme="cream",tag="MONEY MATH",area="MILTON",fmt="money-math (everyday, monthly mortgage on a $900K home, 20% down)",aud="buyer",series="money-math",math="everyday",
 hook="Milton. $900K home. *Monthly mortgage?",kick="20% DOWN",hprop="calculator",hsay="Milton. Nine hundred thousand dollar home. Monthly mortgage?",
 calc=[("Down payment, 20% of $900,000","$180,000","$900,000 x 20%","$180,000 down","piggy","First, twenty percent down on a nine hundred thousand dollar home is one hundred eighty thousand dollars."),
       ("Mortgage amount","$720,000","$900,000 - $180,000","$720,000 to borrow","house","Next, that leaves seven hundred twenty thousand dollars to borrow."),
       ("Monthly mortgage at 4.39%","$3,941","25 years, compounded semi-annually","$3,941 a month","calculator","Now the twist. Then, spread that over twenty-five years at four point three nine percent.")],
 total=("Monthly mortgage, about","$3,941","Before property tax, insurance and utilities","Example only: $900,000 home, 20% down, 5-year fixed at 4.39% (lowest advertised rate, Ratehub via MoneySense, Dec 8, 2026), 25-year amortization, semi-annual compounding. Lenders also apply a stress test. Not mortgage, tax or legal advice.","So all in, the monthly mortgage is about thirty-nine hundred forty-one dollars, before taxes and insurance."),
 cta="Like, comment and *share with a Milton buyer",csay="Like, comment and share this with someone buying in Milton. "+CTAW,
 fine="Example only. Not mortgage, tax or legal advice.",
 cap="Milton. $900K home. Monthly mortgage?\n\nExample only, in Milton terms (TRREB's November 2026 average price in Milton was $890,300, via Zoocasa): a $900,000 home with 20% down.\n1) Down payment: $900,000 x 20% = $180,000.\n2) Mortgage: $900,000 - $180,000 = $720,000.\n3) Monthly mortgage at 4.39%, 25-year amortization, interest compounded semi-annually: about $3,941.\nThat is before property tax, insurance and utilities. 4.39% was the lowest advertised 5-year fixed rate on Dec 8, 2026 (Ratehub, via MoneySense); your rate will differ. Lenders also test your mortgage at a higher qualifying rate (OSFI: the greater of the contract rate plus 2% or 5.25%, so 6.39% here), which can affect what you qualify for.\n\nBuying in Milton? "+INFO+"\n\nExample only. Not mortgage, tax or legal advice.\nCalculations by Krishna Rander's team.",
 tags="#miltonontario #haltonregion #mortgagemath #keyswithkrishna",
 pattern="11 interactive guess / 8 price anchor ($900K Milton home, monthly mortgage)",trigger="curiosity and surprise at the real monthly number",share="the partner buying with you"),
R(id="r4",time="21:00",theme="dark",tag="SELLER TIPS",area="ETOBICOKE",fmt="mistake-then-fix (seller closing costs and net proceeds)",aud="seller",
 hook="Etobicoke sellers. *Surprise closing costs?",kick="NET PROCEEDS",hprop="calculator",hsay="Selling in Etobicoke? What comes off your proceeds?",
 pts=[("Mortgage payout","cheque","Ask your lender for a payout statement. A penalty may apply if you break your term.","First, ask your lender for a payout statement, since a penalty may apply if you break your term."),
      ("Legal fees","lawyer","Budget for legal fees and closing adjustments, like property tax and utilities.","Next, budget for legal fees and closing adjustments, like property tax and utilities."),
      ("Commission","handshake","Commission is negotiable. Get the terms in writing before you sign a listing agreement.","Now the twist. Then, commission is negotiable, so get the terms in writing before you sign a listing agreement."),
      ("Net sheet","calculator","Ask for a net sheet before listing: a written estimate of what you would keep.","Finally, ask for a net sheet before you list, a written estimate of what you'd keep.","Estimates only. Costs vary.")],
 cta="Like, comment and *share with an Etobicoke seller",csay="Like, comment and share this with someone selling in Etobicoke. "+CTAW,
 fine=GEN,
 cap="Etobicoke sellers. Surprise closing costs?\n\nSelling in Etobicoke? Four things that can come off your proceeds, so you are not surprised at closing: 1) Mortgage payout: ask your lender for a payout statement, since a penalty may apply if you break your term. 2) Legal fees and closing adjustments, like property tax and utilities. 3) Commission is negotiable, so get the terms in writing before you sign a listing agreement. 4) Ask for a net sheet before listing, a written estimate of what you would keep. Estimates only; costs vary.\n\n"+CHK_S+"\n\n"+GEN,
 tags="#etobicokerealestate #sellingyourhome #torontorealestate #keyswithkrishna",
 pattern="2 cost of a mistake (surprise costs at closing, Etobicoke sellers)",trigger="fear of keeping less than expected, relief from a four-item list",share="a friend getting ready to sell"),
R(id="r5",time="22:30",theme="cream",tag="BUYING PROCESS",area="WATERLOO (KWC)",fmt="step-by-step (moving in: change of address)",aud="buyer",
 hook="Waterloo move-in. *Mail going missing?",kick="OLD ADDRESS",hprop="movingbox",hsay="Moved to Waterloo? Is your mail still going to the old address?",
 pts=[("Mail forwarding","movingbox","Set up Canada Post mail forwarding so letters follow you to the new address.","First, set up Canada Post mail forwarding so your letters follow you to the new address.","Fees and timelines vary."),
      ("CRA and banks","cheque","Update your address with the CRA, your bank and your credit cards.","Next, update your address with the CRA, your bank and your credit cards."),
      ("ServiceOntario","clipboard","Update your driver's licence and health card address with ServiceOntario.","Here's the part people forget. Then, update the address on your driver's licence and health card with ServiceOntario."),
      ("Insurance","shield","Tell your insurer your new address and closing date so coverage matches.","Finally, tell your insurer your new address and closing date so your coverage matches.")],
 cta="Like, comment and *share with a Waterloo mover",csay="Like, comment and share this with someone moving in Waterloo. "+CTAW,
 fine=GEN,
 cap="Waterloo move-in. Mail going missing?\n\nJust moved in Waterloo? Four address changes to line up so bills and important mail find you: 1) Set up Canada Post mail forwarding (fees and timelines vary). 2) Update your address with the CRA, your bank and your credit cards. 3) Update the address on your driver's licence and health card with ServiceOntario. 4) Tell your insurer your new address and closing date so your coverage matches.\n\nBuying in Waterloo Region? "+INFO+"\n\n"+GEN,
 tags="#kitchenerwaterloo #waterlooregion #movingtips #keyswithkrishna",
 pattern="9 moving here / specific scene (move-in, mail going to the old address)",trigger="worry about missed bills, relief from a four-item list",share="a friend who just got their keys"),
]
FEEDS=[
R(id="f1",time="16:30",theme="cream",pill="MARKET UPDATE",area="TORONTO",
 h1="Toronto: 1,752 sales. *Down 19.8%.",
 bullets=["November 2026, month over month.","3,901 new listings, down 28.4%.","Average price: $1,014,718."],
 fine="Source: TRREB Nov 2026 via Zoocasa, Dec 3, 2026.",
 cap="Toronto: 1,752 sales. Down 19.8%.\n\nTRREB's November 2026 figures, as published by Zoocasa on Dec 3, 2026: the City of Toronto had 1,752 sales (down 19.8% month over month), 3,901 new listings (down 28.4%), 8,575 active listings (down 10%), 4.6 months of inventory and an average selling price of $1,014,718. One month is not a trend and every home is different, so ask your Realtor® for recent sold prices near you.\nSource: TRREB November 2026 data via Zoocasa (zoocasa.com/blog/trreb-november-2026), published Dec 3, 2026, checked Dec 10, 2026.\n\nBuying or selling in Toronto or Etobicoke? "+INFO+"\n\n"+GEN,
 tags="#torontorealestate #GTArealestate #housingmarket #keyswithkrishna",fmt="single post, market stats (City of Toronto, Nov 2026)",pattern="3 number that demands explanation (1,752 sales, down 19.8%)"),
]
STORIES=[
R(id="s1",time="12:30",theme="dark",pill="NEW REEL",area="MILTON",
 h1="A $900K home in *Milton. Monthly mortgage?",
 bullets=["New Reel tonight, 8 p.m.","20% down, worked out step by step.","Example numbers, real math."],
 fine="Example only. Not mortgage, tax or legal advice.",
 cap="A $900K home in Milton. Monthly mortgage?\n\nNew Reel on my page tonight at 8 p.m.: on an example $900,000 Milton home with 20% down, the monthly mortgage worked out step by step.\n\nPlanning a purchase? "+INFO+"\n\nExample only. Not mortgage, tax or legal advice.",
 tags="#miltonontario #mortgagemath #keyswithkrishna",fmt="reel-teaser",pattern="4 direct address (teases tonight's money-math Reel)"),
R(id="s2",time="17:30",theme="cream",pill="NEW REEL",area="CANADA",
 h1="Rate hiked Dec. 9. *Renewing soon?",
 bullets=["New Reel tonight, 7 p.m.","What a quarter point could mean.","Example per $1,000,000 borrowed."],
 fine="Forecasts can change. Not financial or mortgage advice.",
 cap="Rate hiked Dec. 9. Renewing soon?\n\nNew Reel on my page tonight at 7 p.m.: what the Bank of Canada's Dec. 9 decision could mean for variable, fixed and renewing mortgages, with an example per $1,000,000 borrowed.\n\nRenewing in 2027? "+INFO+"\n\n"+FC,
 tags="#bankofcanada #mortgagerates #keyswithkrishna",fmt="reel-teaser",pattern="4 direct address with a stake (teases tonight's Market Watch Reel)"),
]

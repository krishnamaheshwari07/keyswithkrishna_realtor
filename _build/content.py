# Content for 2026-12-05 batch
DATE="2026-12-05"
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
R(id="r1",time="11:00",theme="dark",tag="BUYING PROCESS",area="MISSISSAUGA",fmt="step-by-step (closing day: statement of adjustments, balance due)",aud="buyer",
 hook="Closing day. Mississauga. *Short on funds?",kick="LAWYER CALLS",hprop="calculator",hsay="Mississauga closing day. Your lawyer says short.",
 pts=[("Adjustments sheet","calculator","Ask your lawyer for the statement of adjustments before closing day.","First, ask your lawyer for the statement of adjustments well before closing day."),
      ("Balance due","cheque","It shows the balance due: price, minus your deposit, plus costs and adjustments.","Next, it shows what you still owe: the price, minus your deposit, plus closing costs and adjustments."),
      ("Seller prepaid bills","clipboard","Seller prepaid property tax or utilities? You may reimburse them.","Now the twist. Then, if the seller prepaid things like property tax, you may have to reimburse them."),
      ("How to pay","lawyer","Ask exactly how to pay and what time the funds are due.","Finally, ask your lawyer exactly how to pay, and what time the funds are due.","Ask your lawyer. Details vary by deal.")],
 cta="Like, comment and *share with a Mississauga buyer",csay="Like, comment and share this with someone closing in Mississauga. "+CTAW,
 fine=GEN,
 cap="Closing day. Mississauga. Short on funds?\n\nBuying in Mississauga and closing soon? Ideas to ask your real estate lawyer: 1) Request the statement of adjustments well before closing day. 2) Check the balance due: the price, minus the deposit you already paid, plus closing costs and adjustments. 3) If the seller prepaid items such as property tax, you may reimburse them as an adjustment. 4) Ask exactly how to pay and what time the funds are due. Your lawyer's numbers rule, and details vary by deal.\n\n"+CHK_B+"\n\n"+GEN,
 tags="#mississaugarealestate #peelregion #closingday #keyswithkrishna",
 pattern="7 specific scene cold open (closing day, your lawyer calls)",trigger="fear of a surprise cash gap on closing day, relief from knowing what to ask",share="the partner buying with you"),
R(id="r2",time="19:00",theme="cream",tag="MONEY MATH",area="ETOBICOKE",fmt="money-math (everyday, $700 car payment vs mortgage room on $100K income)",aud="buyer",series="money-math",math="everyday",
 hook="Etobicoke buyer. New car. *Mortgage shrinks?",kick="$700 CAR PAYMENT",hprop="mortgage",hsay="Etobicoke. Seven hundred dollar car. Smaller mortgage?",
 calc=[("Mortgage room, no car","$2,750","39% x $8,333 = $3,250, minus $500 tax and heat","$2,750 a month","calculator","First, on a one hundred thousand dollar household income, the housing guideline leaves about twenty-seven hundred fifty dollars a month for the mortgage, after tax and heat estimates."),
       ("With a $700 car payment","$2,467","44% x $8,333 = $3,667, minus $700 car, minus $500","$2,467 a month, $283 less","calculator","Now the twist. Next, add a seven hundred dollar car payment, and the room drops to about twenty-four sixty-seven a month."),
       ("Mortgage that room supports","$373,650","$2,467 a month at 6.34%, 25 years","$373,650 mortgage","mortgage","Then, at the stress-test rate of six point three four percent over twenty-five years, that supports about three hundred seventy-three thousand, six hundred fifty dollars.")],
 total=("Mortgage room lost to the car, about","$42,919","$416,569 with no car payment vs $373,650 with it","Example only: $100,000 income, CMHC 39% / 44% ratios, $500 a month tax and heat assumed, qualifying rate 6.34% (4.34% example rate + 2%), 25 years. Lenders decide. Not mortgage, tax or legal advice.","So all in, that car could shrink your mortgage room by about forty-two thousand, nine hundred nineteen dollars."),
 cta="Like, comment and *share with your co-buyer",csay="Like, comment and share this with someone about to buy a car and a home. "+CTAW,
 fine="Example only. Not mortgage, tax or legal advice.",
 cap="Etobicoke buyer. New car. Mortgage shrinks?\n\nExample only, in Etobicoke terms: a household earning $100,000 a year ($8,333 a month).\n1) Without a car payment: 39% x $8,333 = $3,250 for housing, minus $500 a month for property tax and heat (an assumed estimate) = $2,750 a month for the mortgage.\n2) With a $700 car payment: 44% x $8,333 = $3,667 for all debts, minus $700 and $500 = $2,467 a month for the mortgage, which is $283 less.\n3) At a 6.34% qualifying rate (the 4.34% example rate + 2%), 25 years, interest compounded semi-annually: about $416,569 of mortgage with no car payment vs about $373,650 with it, about $42,919 less.\n39% and 44% are CMHC's maximum GDS and TDS ratios for insured mortgages; lenders decide what they approve. Rounded to the dollar; condo fees, other debts and your own numbers change the result.\n\nPlanning a purchase in Etobicoke? "+INFO+"\n\nExample only. Not mortgage, tax or legal advice.\nSources: Ratehub.ca best 5-year fixed rates (4.34%, as of Dec 4, 2026, 6:20 p.m.); OSFI, minimum qualifying rate (greater of the contract rate + 2% or 5.25%, page modified Jan 29, 2026); CMHC, calculating GDS and TDS (39% / 44%), checked Dec 5, 2026. Calculations by Krishna Rander's team.",
 tags="#etobicokerealestate #torontorealestate #mortgagetips #keyswithkrishna",
 pattern="4 direct address with a stake (new car vs mortgage)",trigger="surprise at how much a car payment can cost in mortgage room",share="a friend about to buy a car and a home"),
R(id="r3",time="20:00",theme="dark",tag="BUYING PROCESS",area="HALTON HILLS (GEORGETOWN)",fmt="step-by-step (buying process: lender commitment letter conditions)",aud="buyer",
 hook="Georgetown mortgage approved. *Still not final?",kick="CONDITIONS INSIDE",hprop="mortgage",hsay="Georgetown mortgage approved. Still not final?",
 pts=[("Read conditions","clipboard","Your lender's commitment letter lists conditions. Read every one, not just the rate.","First, read every condition in your lender's commitment letter, not just the rate."),
      ("Due dates","calendar","Note each condition's due date. A missed one may delay your funding.","Next, write down the due date for each condition, because a missed one may delay your funding."),
      ("Keep it steady","mortgage","Keep your income and debts steady. Lenders may re-check before closing.","Now the twist. Then, keep your job and debts steady, because lenders may re-check them before closing."),
      ("Rate hold","chart","Ask when your rate hold ends, and whether it covers your closing date.","After that, ask when your rate hold ends, and whether it covers your closing date."),
      ("Tell your lawyer","lawyer","Share the letter with your lawyer so closing paperwork can start.","Finally, share the letter with your lawyer so the closing paperwork can get started.","Your lender's letter and terms rule.")],
 cta="Like, comment and *share with a Georgetown buyer",csay="Like, comment and share this with someone buying in Georgetown. "+CTAW,
 fine=GEN,
 cap="Georgetown mortgage approved. Still not final?\n\nBuying in Georgetown? A lender's commitment letter lists what must happen before it funds your mortgage. Ideas: 1) Read every condition, not just the rate. 2) Note the date each condition is due, since a missed one may delay funding. 3) Keep your job and debts steady, because lenders may re-check before closing. 4) Ask when your rate hold ends and whether it covers your closing date. 5) Share the letter with your lawyer so closing paperwork can start. Your lender's letter rules.\n\n"+CHK_B+"\n\n"+GEN,
 tags="#georgetownontario #haltonhills #mortgagetips #keyswithkrishna",
 pattern="10 call-out (approved is not the same as final)",trigger="fear of a last-minute funding surprise, relief from a clear order of steps",share="the partner buying a home with you"),
R(id="r4",time="21:00",theme="cream",tag="REAL ESTATE NEWS",area="GTA",fmt="market watch (TRREB November 2026 figures, Canadian Press)",aud="buyer",series="market-watch",mood="tense",
 hook="Fewer GTA buyers. *Better deal?",kick="SALES DOWN 9.9%",hprop="chart",hsay="Fewer GTA buyers. Better deal?",
 clip={"source":"Canadian Press","date":"Dec 3, 2026","headline":"GTA home sales *fall 9.9% in November"},
 news=("Canadian Press","Dec 3, 2026","TRREB's November numbers: fewer sales, lower prices.","The Canadian Press reports the Toronto Regional Real Estate Board's November numbers."),
 pts=[("Sales","chart","November sales: 4,471, down 9.9% from a year earlier.","First, there were four thousand, four hundred seventy-one GTA sales in November, down nine point nine percent from a year ago.","Source: TRREB via The Canadian Press, Dec 3, 2026."),
      ("Average price","chart","Average price: $991,853, down 4.6% from a year earlier.","Next, the average price was nine hundred ninety-one thousand, eight hundred fifty-three dollars, down four point six percent."),
      ("Choice","search","Active listings fell 7.2%, yet 22,396 homes were still for sale.","Now the twist. Then, active listings fell seven point two percent, yet more than twenty-two thousand homes were still for sale."),
      ("My take","house","Fewer buyers could mean room to negotiate. Every home and street differs.","Finally, my take: fewer buyers could mean more room to negotiate, but every home and street is different.","Opinions can change. Not financial or mortgage advice.")],
 cta="Like, comment and *share with a waiting buyer",csay="Like, comment and share this with a buyer who's waiting. "+CTAW,
 fine="General information only. Not financial or mortgage advice.",
 cap="Fewer GTA buyers. Better deal?\n\nThe Canadian Press reports on TRREB's November 2026 numbers (published Dec 3, 2026): 1) 4,471 GTA home sales, down 9.9% from November 2025. 2) The average selling price was $991,853, down 4.6%. 3) Active listings fell 7.2% from a year ago, yet total inventory was still 22,396 homes. 4) Townhouse sales fell 18.5%, condo 9.8%, semi-detached 9.3% and detached 7.4%.\nMy take: fewer buyers could mean more room to negotiate, but every home, street and price range is different, so look at recent sales near the home you want.\nSources: The Canadian Press, via Canadian Mortgage Trends (Dec 3, 2026), reporting TRREB's November 2026 figures.\n\nGood news or bad news for buyers? Tell me below.\n\nWant help reading the numbers for your price range? "+INFO+"\n\nOpinions can change. Not financial or mortgage advice.",
 tags="#GTArealestate #torontorealestate #housingmarket #keyswithkrishna",
 pattern="3 number that demands explanation (sales down 9.9%)",trigger="curiosity and hope that fewer rivals means a better deal",share="the friend waiting for the market to cool"),
R(id="r5",time="22:30",theme="dark",tag="QUICK TIP",area="BRAMPTON",fmt="quick-tip (rented water heater contract), honest-mistake",aud="buyer",series="honest-mistake",
 extra=dict(mistake="the hook word 'heater' is spelled 'heatre' (cosmetic, on the hook only)"),
 hook="Brampton water heatre. *Rented?",kick="ASK FIRST",hprop="house",hsay="Brampton water heater. Rented?",
 pts=[("Ask first","house","Rented water heater? Ask for the contract, monthly fee and buyout terms.","Quick tip: if that Brampton home's water heater is rented, ask for the contract, the monthly fee and the terms to buy it out.","A question for your lawyer, not advice.")],
 cta="Like, comment and *share with a Brampton buyer",csay="Like, comment and share this with someone house hunting in Brampton. "+CTAW,
 fine=GEN,
 cap="Brampton water heater. Rented?\n\nQuick tip for Brampton buyers: a rented water heater comes with a contract. Before you waive conditions, ask whether it is rented, and ask to see the contract, the monthly fee and the terms to buy it out. Ask your real estate lawyer to review it. This is a question to ask, not advice.\n\nBuying in Brampton? "+INFO+"\n\n"+GEN,
 tags="#bramptonrealestate #peelregion #homebuyingtips #keyswithkrishna",
 pattern="6 tease + reveal (ask before you waive)",trigger="relief from avoiding a hidden monthly bill",share="a friend touring Brampton homes"),
]
FEEDS=[
R(id="f1",time="16:30",theme="dark",pill="PRICE FORECAST",area="CANADA",photo="p255.jpg",
 h1="Prices falling in 2026. *2027?",
 bullets=["Reuters poll of 10 property analysts.","2026: national prices expected down 1.8%.","2027: expected up 1.1%. A forecast, not a promise."],
 fine="Source: Reuters poll via Kitco, Dec 4, 2026. Forecasts can change.",
 cap="Prices falling in 2026. 2027?\n\nWhat a Reuters poll of 10 property analysts (reported Dec 4, 2026) expects for national home prices: down 1.8% in 2026 and up 1.1% in 2027. It is a forecast, not a promise, and local markets such as Peel and Halton can differ from the national picture.\nSource: Reuters poll, via Kitco, Dec 4, 2026.\n\nPlanning a move in Peel or Halton? "+INFO+"\n\nForecasts can change. Not financial or mortgage advice.",
 tags="#realestatecanada #housingmarket #GTArealestate #keyswithkrishna",fmt="market (Reuters analyst poll on 2026 and 2027 home prices)",pattern="5 timing objection (waiting for prices?)"),
]
STORIES=[
R(id="s1",time="12:30",theme="dark",pill="NEW REEL",area="ETOBICOKE",photo="p256.jpg",
 h1="New car. Smaller *mortgage?",
 bullets=["New Reel tonight, 7 p.m.","For Etobicoke buyers.","Real numbers worked out."],
 fine="Example only. Not mortgage advice.",
 cap="New car. Smaller mortgage?\n\nNew Reel on my page tonight: how an example $700 a month car payment could shrink the mortgage a $100,000 household may qualify for, worked out step by step.\n\nPlanning a purchase? "+INFO+"\n\nExample only. Not mortgage, tax or legal advice.",
 tags="#etobicokerealestate #mortgagetips #keyswithkrishna",fmt="reel-teaser",pattern="4 direct address (teases tonight's Reel)"),
R(id="s2",time="17:30",theme="cream",pill="NEW REEL",area="GTA",photo="p257.jpg",
 h1="GTA sales down 9.9%. *Your move?",
 bullets=["New Reel tonight, 9 p.m.","For GTA buyers.","What November's numbers say."],
 fine="Source: TRREB via The Canadian Press, Dec 3, 2026.",
 cap="GTA sales down 9.9%. Your move?\n\nNew Reel on my page tonight: what the Canadian Press reports on TRREB's November numbers, and what fewer buyers could mean for you.\n\nWant help reading the numbers for your price range? "+INFO+"\n\nOpinions can change. Not financial or mortgage advice.",
 tags="#GTArealestate #housingmarket #keyswithkrishna",fmt="reel-teaser",pattern="3 number that demands explanation (teases tonight's Reel)"),
]

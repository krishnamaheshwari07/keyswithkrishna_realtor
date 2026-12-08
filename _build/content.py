# Content for 2026-12-08 batch
DATE="2026-12-08"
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
R(id="r1",time="11:00",theme="cream",tag="BUYING PROCESS",area="KITCHENER-WATERLOO",fmt="step-by-step (buying process: inspection day questions)",aud="buyer",
 hook="Kitchener inspection day. *Missed something?",kick="ASK THE INSPECTOR",hprop="clipboard",hsay="Kitchener inspection day. Missed something?",
 pts=[("Be there","search","Go to the inspection in person, and walk the whole home with the inspector.","First, go to the inspection in person and walk the whole home with the inspector."),
      ("Shut-offs","clipboard","Ask the inspector to show you the main water shut-off and the electrical panel.","Next, ask the inspector to show you the main water shut-off and the electrical panel."),
      ("Rank the issues","clipboard","Ask which issues are urgent, which can wait, and which are cosmetic.","Here's the part most buyers miss. Then, ask which issues are urgent, which can wait, and which are only cosmetic."),
      ("Specialists","lawyer","Ask what needs a specialist, like a roofer or electrician, before your condition deadline.","Finally, ask what needs a specialist, like a roofer or an electrician, and check it before your condition deadline.","Conditions and deadlines are set in your agreement.")],
 cta="Like, comment and *share with a Waterloo Region buyer",csay="Like, comment and share this with someone buying in Kitchener or Waterloo. "+CTAW,
 fine=GEN,
 cap="Kitchener inspection day. Missed something?\n\nBuying in Kitchener or Waterloo? Four things to ask on inspection day, and to confirm against the conditions in your agreement: 1) Go in person and walk the whole home with the inspector. 2) Ask the inspector to show you the main water shut-off and the electrical panel. 3) Ask which issues are urgent, which can wait and which are cosmetic. 4) Ask what needs a specialist, such as a roofer or an electrician, and check it before your condition deadline. Conditions, deadlines and what an inspection covers vary by home and by agreement.\n\n"+CHK_B+"\n\n"+GEN,
 tags="#kitchenerwaterloo #waterlooregion #homebuyingtips #keyswithkrishna",
 pattern="7 specific scene cold open + 6 tease (inspection day)",trigger="fear of missing a costly problem, relief from four simple questions",share="the partner buying with you"),
R(id="r2",time="19:00",theme="dark",tag="MARKET WATCH",area="CANADA",fmt="market watch (Bank of Canada Dec 9 decision, hike then hold vs more hikes, per $1M example, renewals)",aud="buyer",series="market-watch",mood="tense",
 hook="Dec. 9: 2.75%? *Renewing soon?",kick="HIKE, THEN HOLD?",hprop="chart",hsay="Decision December ninth. Renewing soon?",
 clip={"source":"Desjardins","date":"Dec 4, 2026","headline":"Desjardins expects *hike, then hold"},
 news=("Desjardins","Dec 4, 2026","Expects a quarter-point hike Dec. 9, then a hold through 2027.","Desjardins economists expect a quarter-point hike on December ninth, then a hold through twenty twenty-seven."),
 pts=[("Other view","calendar","Reuters poll: 15 of 28 economists see another hike by mid-2027.","First, a Reuters poll says fifteen of twenty-eight economists see another hike in the first half of twenty twenty-seven.","Economists disagree. Forecasts can change."),
      ("Markets","chart","Reuters: markets priced in more than three hikes by end-2027.","Now the twist. Next, Reuters reports that markets were pricing in more than three hikes by the end of twenty twenty-seven.","As of Dec 4, 2026. Not a forecast."),
      ("Per $1 million","calculator","Per $1,000,000, a 1-point higher rate adds about $569 a month.","Then, on every million dollars borrowed, one point higher, from four point five to five point five percent, adds about five hundred sixty-nine dollars a month.","Example rates, 25-year amortization."),
      ("Renewal date","mortgage","Renewing in 2027? Ask your lender when renewal offers go out.","Finally, if you renew in twenty twenty-seven, ask your lender when renewal offers go out, and whether you can lock a rate early.","Terms vary by lender.")],
 cta="Like, comment and *share with a 2027 renewer",csay="Hike, hold or more? Like, comment and share this with someone renewing in twenty twenty-seven. "+CTAW,
 fine="General information only. Not financial or mortgage advice.",
 cap="Dec. 9: 2.75%? Renewing soon?\n\nThe Bank of Canada announces its next rate decision on Wednesday, Dec. 9, 2026 (9:45 a.m. ET, per the Bank). Desjardins' economists (Dec 4, 2026) expect a 25 basis point hike to 2.75%, then a hold throughout 2027. A Reuters poll of economists (reported Dec 4, 2026) found 15 of 28 expect at least one more hike in the first half of 2027, and Reuters reported that markets were pricing in more than three hikes, including December's, by the end of 2027. Sources disagree, and forecasts can change.\n\nWhat a higher rate could mean, per $1,000,000 borrowed (example only): at 4.50%, 25-year amortization, the monthly mortgage is about $5,535; at 5.50% it is about $6,104, about $569 more a month. Variable-rate mortgages follow the Bank's rate; fixed rates follow bond yields, not the Bank's rate directly. If you renew in 2027, ask your lender when renewal offers go out and whether you can lock a rate early. The rates are examples, not a quote.\n\nHike, hold or more? Comment your guess. Want help planning around your renewal? "+INFO+"\n\nForecasts can change. Not financial or mortgage advice.\nSources: Desjardins, Bank of Canada Preview, Dec 4, 2026; Reuters poll via Kitco, Dec 4, 2026; Bank of Canada decision schedule, Dec 9, 2026; nesto.ca, policy rate 2.50% as of Dec 7, 2026. Calculation (Canadian semi-annual compounding) by Krishna Rander's team.",
 tags="#bankofcanada #mortgagerates #mortgagerenewal #keyswithkrishna",
 pattern="5 timing objection + countdown to a dated event (Dec. 9) + 4 direct address",trigger="anxiety about the Dec 9 decision and a 2027 renewal, relief from one clear per-$1M number and one question to ask",share="the friend with a renewal coming in 2027"),
R(id="r3",time="20:00",theme="cream",tag="MONEY MATH",area="MISSISSAUGA",fmt="money-math (everyday, $2,500 rent vs the monthly mortgage on a $700K home)",aud="buyer",series="money-math",math="everyday",
 hook="Mississauga: $2,500 rent. *Buy instead?",kick="$700K HOME",hprop="calculator",hsay="Mississauga. Twenty-five hundred rent. Buy instead?",
 calc=[("Mortgage after 20% down","$560,000","$700,000 - $140,000 down","$560,000 mortgage","piggy","First, a seven hundred thousand dollar home with twenty percent down means a five hundred sixty thousand dollar mortgage."),
       ("Monthly mortgage","$3,209","$560,000 at 4.85%, 25 years","$3,209 a month","mortgage","Next, at four point eight five percent over twenty-five years, the monthly mortgage is about thirty-two oh nine."),
       ("Principal paid each month, year one","$990","$11,882 paid down in year one / 12","$990 of it builds equity","chart","Now the twist. Then, about nine hundred ninety dollars of that, each month in year one, pays down your balance instead of going to interest.")],
 total=("More than $2,500 rent, about","$709","$3,209 - $2,500, before property tax, insurance, utilities and upkeep","Example only: $700,000 home, 20% down, 4.85% (nesto.ca uninsured 5-year fixed, as of Dec 7, 2026), 25 years, semi-annual compounding. Rent of $2,500 is an example. Property tax, insurance, utilities and maintenance are extra. Not mortgage, tax or legal advice.","So all in, the monthly mortgage runs about seven hundred nine dollars more than that rent, before property tax, insurance, utilities and upkeep."),
 cta="Like, comment and *share with a Mississauga renter",csay="Like, comment and share this with someone renting in Mississauga. "+CTAW,
 fine="Example only. Not mortgage, tax or legal advice.",
 cap="Mississauga: $2,500 rent. Buy instead?\n\nExample only, in Mississauga terms: a $700,000 home with 20% down, a 25-year amortization and interest compounded semi-annually.\n1) Mortgage after the $140,000 down payment: $560,000.\n2) At 4.85%: about $3,209 a month.\n3) In year one about $11,882 of mortgage payments reduce your balance, about $990 a month on average, which is equity you keep.\nThat monthly mortgage is about $709 more than $2,500 rent, and property tax, home insurance, utilities and maintenance are extra for owners. Rent of $2,500 is an example. Lenders also apply the stress test and debt ratios. Rounded to the dollar.\n\nThinking of buying in Mississauga? "+INFO+"\n\nExample only. Not mortgage, tax or legal advice.\nSources: nesto.ca, uninsured 5-year fixed 4.85% (as of Dec 7, 2026, checked Dec 8, 2026). Calculations by Krishna Rander's team.",
 tags="#mississaugarealestate #peelregion #mortgagetips #keyswithkrishna",
 pattern="4 direct address with a stake + 8 price anchor (example amounts)",trigger="the nagging 'am I wasting money on rent' feeling, surprise at how much of year one goes to principal",share="the friend who is renting and wondering about buying"),
R(id="r4",time="21:00",theme="dark",tag="BUYING PROCESS",area="CALEDON",fmt="step-by-step (buying process: signing day with your lawyer before closing)",aud="buyer",
 hook="Caledon closing. *One missing document?",kick="SIGNING DAY",hprop="lawyer",hsay="Caledon closing week. One missing document?",
 pts=[("Photo ID","lawyer","Bring valid government photo ID. Your lawyer will ask to verify your identity.","First, bring valid government photo ID, because your lawyer will verify your identity."),
      ("Read first","clipboard","Read your mortgage documents and the statement of adjustments before you sign.","Next, read your mortgage documents and the statement of adjustments before you sign anything."),
      ("Balance due","cheque","Ask your lawyer the exact balance due, how to send it, and by when.","Here's the part most buyers miss. Then, ask your lawyer the exact balance due, how to send it, and by when."),
      ("Home insurance","shield","Line up home insurance to start on closing day. Ask if your lawyer needs proof.","Finally, line up home insurance to start on closing day, and ask whether your lawyer needs proof.","Requirements vary by lender and lawyer.")],
 cta="Like, comment and *share with a Caledon buyer",csay="Like, comment and share this with someone closing in Caledon. "+CTAW,
 fine=GEN,
 cap="Caledon closing. One missing document?\n\nClosing in Caledon? Four things to line up for signing day with your real estate lawyer: 1) Bring valid government photo ID, since your lawyer will verify your identity. 2) Read your mortgage documents and the statement of adjustments before you sign. 3) Ask your lawyer for the exact balance due, how to send it and by when. 4) Line up home insurance to start on closing day and ask whether your lawyer needs proof. Requirements vary by lender and lawyer, so confirm with yours.\n\n"+CHK_B+"\n\n"+GEN,
 tags="#caledon #peelregion #homebuyingtips #keyswithkrishna",
 pattern="7 specific scene cold open (closing week, one missing document)",trigger="fear of a last-minute snag, relief from a four-item list",share="the partner closing with you"),
R(id="r5",time="22:30",theme="cream",tag="QUICK TIP",area="ETOBICOKE",fmt="quick-tip (timeless idea 5: buy for the next 20 years, stairs and a main-floor bedroom and bathroom)",aud="buyer",series="timeless",extra=dict(idea=5),
 hook="Etobicoke forever home. *Stairs later?",kick="NEXT 20 YEARS",hprop="house",hsay="Etobicoke forever home. Stairs later?",
 pts=[("Think ahead","house","Staying 20 years? Count the stairs, and look for a main-floor bedroom and bathroom.","Quick tip: if you plan to stay in that Etobicoke home for twenty years, count the stairs, and look for a main-floor bedroom and bathroom.","A question to ask yourself, not advice.")],
 cta="Like, comment and *share with an Etobicoke buyer",csay="Like, comment and share this with someone house hunting in Etobicoke. "+CTAW,
 fine=GEN,
 cap="Etobicoke forever home. Stairs later?\n\nQuick tip for Etobicoke buyers: if you plan to stay a long time, think about how you will use the home in 20 years. Count the stairs, and look for a main-floor bedroom and bathroom, or space where one could go. Bungalows and homes with a main-floor layout are worth a look. This is a question to ask yourself, not advice.\n\nBuying in Etobicoke? "+INFO+"\n\n"+GEN,
 tags="#etobicokerealestate #homebuyingtips #keyswithkrishna",
 pattern="6 tease + reveal (think ahead before you buy)",trigger="relief from thinking about the layout before falling in love with a home",share="a friend buying a long-term home in Etobicoke"),
]
FEEDS=[
R(id="f1",time="16:30",theme="cream",pill="MARKET UPDATE",area="HALTON REGION",
 h1="Halton Region: new listings *down 30.1%.",
 bullets=["472 sales in November.","2,130 active listings.","Average price: $1,102,636."],
 fine="Source: TRREB Nov 2026 via Zoocasa, Dec 3, 2026. Changes vs October.",
 cap="Halton Region: new listings down 30.1%.\n\nTRREB's November 2026 figures for Halton Region, as published by Zoocasa on Dec 3, 2026: 952 new listings (down 30.1% from October), 472 sales (down 20.3% from October), 2,130 active listings (down 14.3% from October) and an average selling price of $1,102,636. Average prices in November: Oakville $1,363,757 and Milton $890,300. One month is not a trend and every home is different, so ask your Realtor® for recent sold prices near you.\nSource: TRREB November 2026 data via Zoocasa (zoocasa.com/blog/trreb-november-2026), published Dec 3, 2026, checked Dec 8, 2026.\n\nBuying or selling in Oakville, Milton or Georgetown? "+INFO+"\n\n"+GEN,
 tags="#haltonregion #oakvillerealestate #miltonontario #keyswithkrishna",fmt="single post, market stats (Halton Region, Nov 2026)",pattern="3 number that demands explanation (new listings down 30.1%)"),
]
STORIES=[
R(id="s1",time="12:30",theme="dark",pill="NEW REEL",area="MISSISSAUGA",
 h1="Renting for $2,500? One *number.",
 bullets=["New Reel tonight, 8 p.m.","A $700K home, worked out.","Real monthly numbers."],
 fine="Example only. Not mortgage advice.",
 cap="Renting for $2,500? One number.\n\nNew Reel on my page tonight at 8 p.m.: on an example $700,000 Mississauga home, how the monthly mortgage compares with $2,500 rent, worked out step by step.\n\nThinking of buying? "+INFO+"\n\nExample only. Not mortgage, tax or legal advice.",
 tags="#mortgagetips #mississaugarealestate #keyswithkrishna",fmt="reel-teaser",pattern="4 direct address (teases tonight's money-math Reel)"),
R(id="s2",time="17:30",theme="cream",pill="NEW REEL",area="CANADA",
 h1="Renewing in 2027? Watch *Dec. 9.",
 bullets=["New Reel tonight, 7 p.m.","What economists expect.","Worked out per $1,000,000."],
 fine="Sources: Desjardins, Reuters poll, Dec 4, 2026. Forecasts can change.",
 cap="Renewing in 2027? Watch Dec. 9.\n\nNew Reel on my page tonight at 7 p.m.: what economists expect from the Bank of Canada on Dec. 9, and what a higher rate could mean on an example mortgage.\n\nWant help planning around your renewal? "+INFO+"\n\nForecasts can change. Not financial or mortgage advice.",
 tags="#bankofcanada #mortgagerenewal #keyswithkrishna",fmt="reel-teaser",pattern="5 timing / countdown (teases tonight's Market Watch Reel)"),
]

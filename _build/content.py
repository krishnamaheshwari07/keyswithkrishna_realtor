# Content for 2026-12-19 batch
DATE="2026-12-19"
PH="905-452-4298"
SIGN="Krishna Rander, Realtor® | PROPERTY.CA INC., Brokerage"
RAW="https://raw.githubusercontent.com/krishnamaheshwari07/keyswithkrishna_realtor/main/posts/"+DATE+"/"
CTAW="Call nine oh five, four five two, four two nine eight."
CHK_B="Want the full step-by-step list? Comment CHECKLIST for my free buyer checklist."
INFO="Comment INFO to get full details, or call 905-452-4298."
GENB="General information only. Not legal advice."
def R(**k): return k


GENP="General information only. Not legal advice."
DISC="Details vary by situation. Not legal advice."
REELS=[
R(id="r1",time="11:00",theme="dark",tag="BUYING PROCESS",area="MISSISSAUGA",fmt="step-by-step (buying process: final walkthrough before closing)",aud="buyer",
 hook="Mississauga walkthrough. *Miss this?",kick="BEFORE YOU CLOSE",hprop="clipboard",hsay="Mississauga walkthrough. Miss this?",
 pts=[("Book it","calendar","Book your walkthrough close to closing day, before the keys change hands.","First, book your walkthrough as close to closing day as you can."),
      ("Test everything","clipboard","Run every tap, switch and appliance that is included in your deal.","Here's the part most people skip. Next, run every tap, switch and appliance that's included in your deal."),
      ("Agreed items","search","Confirm everything your offer includes is still there, in the same condition.","Then, confirm everything your offer includes is still there, and the home looks the same."),
      ("Problem found?","lawyer","See a problem? Tell your Realtor and lawyer before closing, not after.","Finally, if something's wrong, tell your Realtor and your lawyer before closing, not after.","Your agreement's terms apply. Get legal advice.")],
 cta="Like, comment and *share with a Mississauga buyer",csay="Like, comment and share this with someone closing in Mississauga. "+CTAW,
 fine=GENP,
 cap="Mississauga walkthrough. Miss this?\n\nClosing soon in Mississauga? Four things for your final walkthrough: 1) Book it close to closing day, before the keys change hands. 2) Run every tap, switch and appliance that is included in your deal. 3) Confirm everything your offer includes is still there, in the same condition. 4) See a problem? Tell your Realtor® and lawyer before closing, not after. Your agreement's terms apply, so get legal advice.\n\n"+CHK_B+"\n\n"+GENP,
 tags="#mississaugarealestate #peelregion #homebuyertips #keyswithkrishna",
 pattern="6 tease + stakes (final walkthrough, a step buyers miss)",trigger="fear of an expensive surprise after closing",share="a friend closing this year"),
R(id="r2",time="19:00",theme="cream",tag="MONEY MATH",area="BRAMPTON",fmt="money-math (everyday: minimum down payment on a $700K home, federal rule, no rate needed)",aud="buyer",series="money-math",math="everyday",
 hook="Brampton. $700K home. *Minimum down?",kick="NOT 20%",hprop="piggy",hsay="Brampton. Seven hundred thousand dollar home. Minimum down?",
 calc=[("Example home price","$700,000","example home in Brampton","$700,000","house","First, say a seven hundred thousand dollar home in Brampton."),
       ("5% of the first $500,000","$25,000","$500,000 x 5%","$25,000 down so far","piggy","Next, five percent of the first five hundred thousand is twenty-five thousand dollars."),
       ("10% of the other $200,000","$20,000","$200,000 x 10%","$45,000 down so far","calculator","Now the twist. Then, ten percent of the other two hundred thousand is twenty thousand dollars.")],
 total=("Minimum down payment, about","$45,000","about 6.4% of the price; closing costs are extra","Example only. Federal minimum down payment rule for homes priced $500,000 to $1.5 million (Financial Consumer Agency of Canada, canada.ca, checked Dec 19, 2026). Under 20% down usually needs mortgage loan insurance, and lenders may ask for more. Not mortgage, tax or legal advice.","So the minimum down payment is about forty-five thousand dollars. Lenders may ask for more."),
 cta="Like, comment and *share with a Brampton buyer",csay="Like, comment and share this with someone buying in Brampton. "+CTAW,
 fine="Example only. Not financial, tax or mortgage advice.",
 cap="Brampton. $700K home. Minimum down?\n\nExample only: a $700,000 home in Brampton, using the federal minimum down payment rule for homes priced $500,000 to $1.5 million (Financial Consumer Agency of Canada, canada.ca, checked Dec 19, 2026).\n1) 5% of the first $500,000 = $25,000.\n2) 10% of the other $200,000 = $20,000.\n3) Minimum down payment = $25,000 + $20,000 = $45,000, about 6.4% of the price.\nWith under 20% down you usually need mortgage loan insurance, lenders may ask for more, and closing costs are extra. Your own situation may differ.\n\nBuying in Brampton? "+INFO+"\n\nExample only. Not financial, tax or mortgage advice.\nCalculations by Krishna Rander's team.",
 tags="#bramptonrealestate #peelregion #downpayment #keyswithkrishna",
 pattern="1 contrarian/myth + 4 direct address (minimum down payment, Brampton)",trigger="relief that the bar may be lower than expected",share="a friend saving for a down payment"),
R(id="r3",time="20:00",theme="dark",tag="QUICK TIP",area="OAKVILLE",fmt="quick-tip (one tip: condo status certificate)",aud="buyer",
 hook="Oakville condo. Hidden *special assessment?",kick="ASK FIRST",hprop="lawyer",hsay="Oakville condo. Hidden special assessment?",
 pts=[("Status certificate","lawyer","Have your lawyer review the status certificate: reserve fund, fees, special assessments.","Before you go firm, have your lawyer review the status certificate. It covers the reserve fund, fees and special assessments.","Condo details vary. Get legal advice.")],
 cta="Like, comment and *share with a condo buyer",csay="Like, comment and share this with someone buying a condo in Oakville. "+CTAW,
 fine=GENP,
 cap="Oakville condo. Hidden special assessment?\n\nBuying a condo in Oakville? Before you go firm, have your lawyer review the status certificate. It covers things like the reserve fund, the fees and any special assessments. Condo details vary, so get legal advice.\n\nBuying in Oakville? "+INFO+"\n\n"+GENP,
 tags="#oakvillerealestate #haltonregion #condobuyer #keyswithkrishna",
 pattern="2 cost of a mistake (hidden special assessment)",trigger="fear of a surprise bill",share="the partner buying the condo"),
R(id="r4",time="21:00",theme="cream",tag="BUYING PROCESS",area="KITCHENER (KWC)",fmt="step-by-step (buying process: the weeks before closing)",aud="buyer",
 hook="Kitchener closing soon. *Insured yet?",kick="LENDERS ASK",hprop="shield",hsay="Kitchener closing soon. Insured yet?",
 pts=[("Home insurance","shield","Line up home insurance that starts on closing day; your lender may ask for proof.","First, line up home insurance that starts on closing day. Your lender may ask for proof."),
      ("Utilities, mail","movingbox","Set up utilities and mail forwarding for your closing date.","Here's the part people leave late. Next, set up utilities and mail forwarding for your closing date."),
      ("Funds to close","cheque","Ask your lawyer exactly how much to bring, and how to pay it.","Then, ask your lawyer exactly how much to bring, and how to pay it."),
      ("Confirm by phone","lawyer","Payment instructions by email? Call your lawyer's office to confirm first.","Finally, if payment instructions arrive by email, call your lawyer's office to confirm before sending anything.","Details vary. Not legal advice.")],
 cta="Like, comment and *share with a Kitchener buyer",csay="Like, comment and share this with someone closing in Kitchener. "+CTAW,
 fine=GENP,
 cap="Kitchener closing soon. Insured yet?\n\nClosing in Kitchener in the next few weeks? Four things to do now: 1) Line up home insurance that starts on closing day; your lender may ask for proof. 2) Set up utilities and mail forwarding for your closing date. 3) Ask your lawyer exactly how much to bring, and how to pay it. 4) Payment instructions by email? Call your lawyer's office to confirm first. Details vary, so ask your lawyer and lender.\n\nBuying in Kitchener? "+INFO+"\n\n"+GENP,
 tags="#kitchenerwaterloo #kitchenerrealestate #closingday #keyswithkrishna",
 pattern="4 direct address with a stake (closing soon, insurance)",trigger="fear of a last-minute closing problem",share="the partner you are buying with"),
R(id="r5",time="22:30",theme="dark",tag="BUYING PROCESS",area="GEORGETOWN (HALTON HILLS)",fmt="myth vs fact (pre-approval is not final approval)",aud="buyer",
 hook="Georgetown pre-approved. *Safe to relax?",kick="NOT FINAL",hprop="mortgage",hsay="Georgetown pre-approved. Safe to relax?",
 pts=[("Not final","mortgage","A pre-approval is not a final approval. Your lender still checks the home and your file.","First, a pre-approval isn't a final approval. Your lender still checks the home and your file."),
      ("Rate hold","calendar","Ask how long your rate hold lasts, and what happens if it runs out.","Now the twist. Next, ask how long your rate hold lasts, and what happens if it runs out."),
      ("New debt","calculator","Check with your lender before any new loan or big purchase.","Then, check with your lender before you take any new loan or make a big purchase."),
      ("Paperwork ready","clipboard","Keep income and down payment documents ready for your lender.","Finally, keep your income and down payment documents ready, so your lender isn't waiting on you.","Lender rules vary. Not mortgage advice.")],
 cta="Like, comment and *share with a Georgetown buyer",csay="Like, comment and share this with someone pre-approved in Georgetown. "+CTAW,
 fine=GENP,
 cap="Georgetown pre-approved. Safe to relax?\n\nPre-approved in Georgetown? Four things to know: 1) A pre-approval is not a final approval; your lender still checks the home and your file. 2) Ask how long your rate hold lasts, and what happens if it runs out. 3) Check with your lender before any new loan or big purchase. 4) Keep income and down payment documents ready. Lender rules vary, so confirm with your lender.\n\nBuying in Georgetown? "+INFO+"\n\n"+GENP,
 tags="#georgetownontario #haltonhills #preapproval #keyswithkrishna",
 pattern="5 timing objection / stakes (pre-approved, is it safe)",trigger="false sense of security",share="a friend who just got pre-approved"),
]
FEEDS=[
R(id="f1",time="16:30",theme="dark",pill="BUYER TIPS",area="MILTON",
 h1="Milton listing. *Real monthly cost?",
 bullets=["Last property tax bill.","12 months of heat and hydro.","Rented water heater or furnace?"],
 fine="General information only. Ask your Realtor to request these. Not legal advice.",
 cap="Milton listing. Real monthly cost?\n\nLooking at a home in Milton? The listing price is only part of the picture. Before you write an offer, ask your Realtor® to request: 1) the last property tax bill, 2) about 12 months of heat and hydro bills, and 3) whether any equipment, like a water heater or furnace, is rented, since a rental contract may carry over to you. What is available varies by seller.\n\n"+CHK_B+"\n\n"+GENP,
 tags="#miltonontario #haltonregion #homebuyertips #keyswithkrishna",fmt="single post, buyer tip (real monthly cost of a home)",pattern="4 direct address with a stake (real monthly cost)"),
]
STORIES=[
R(id="s1",time="12:30",theme="dark",pill="NEW REEL",area="BRAMPTON",
 h1="$700K in Brampton. *Minimum down?",
 bullets=["New Reel tonight, 7 p.m.","The math, step by step.","Example numbers only."],
 fine="Example only. Not financial, tax or mortgage advice.",
 cap="$700K in Brampton. Minimum down?\n\nNew Reel on my page tonight at 7 p.m.: the minimum down payment on an example $700,000 home in Brampton, worked out step by step.\n\nPlanning a purchase? "+INFO+"\n\nExample only. Not financial, tax or mortgage advice.",
 tags="#bramptonrealestate #downpayment #keyswithkrishna",fmt="reel-teaser",pattern="4 direct address (teases tonight's money-math Reel)"),
R(id="s2",time="17:30",theme="cream",pill="NEW REEL",area="KITCHENER (KWC)",
 h1="Closing in Kitchener? *Check this week.",
 bullets=["New Reel tonight, 9 p.m.","4 things before closing day.","Step by step."],
 fine=GENP,
 cap="Closing in Kitchener? Check this week.\n\nNew Reel on my page tonight at 9 p.m.: four things to do before closing day in Kitchener.\n\nBuying in Kitchener? "+INFO+"\n\n"+GENP,
 tags="#kitchenerwaterloo #closingday #keyswithkrishna",fmt="reel-teaser",pattern="4 direct address (teases tonight's Kitchener Reel)"),
]

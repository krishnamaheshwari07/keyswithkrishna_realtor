# Content for 2026-12-31 batch
DATE="2026-12-31"
PH="905-452-4298"
SIGN="Krishna Rander, Realtor® | PROPERTY.CA INC., Brokerage"
RAW="https://raw.githubusercontent.com/krishnamaheshwari07/keyswithkrishna_realtor/main/posts/"+DATE+"/"
CTAW="Call nine oh five, four five two, four two nine eight."
CHK_B="Want the full step-by-step list? Comment CHECKLIST for my free buyer checklist."
INFO="Comment INFO to get full details, or call 905-452-4298."
GENP="General information only. Not legal advice."
def R(**k): return k

REELS=[
R(id="r1",time="11:00",theme="dark",tag="BUYING PROCESS",area="BRAMPTON",fmt="step-by-step (buying process: pre-qualification vs pre-approval)",aud="buyer",
 hook="Brampton pre-qualified. *Not approved yet.",kick="NOT THE SAME",hprop="mortgage",hsay="Brampton pre-qualified? That is not approved.",
 pts=[("Quick estimate","calculator","Pre-qualification is a rough estimate from the basic numbers you share.","First, pre-qualification is only a rough estimate from the basic numbers you share."),
      ("Documents checked","mortgage","Pre-approval means a lender reviewed your documents, income and credit.","Next, pre-approval means a lender actually reviewed your documents, income and credit."),
      ("Still not final","house","Even with pre-approval, the lender still reviews the specific home you buy.","Now the twist. Then, even with pre-approval, the lender still reviews the specific home you buy."),
      ("Ask your lender","clipboard","Ask which one you have, and how long your rate hold lasts.","Finally, ask your lender which one you have, and how long your rate hold lasts.")],
 cta="Like, comment and *share with a Brampton buyer",csay="Like, comment and share this with someone buying in Brampton. "+CTAW,
 fine="General information only. Lender requirements vary.",
 cap="Brampton pre-qualified. Not approved yet.\n\nBuying in Brampton? 1) Pre-qualification is only a rough estimate from the basic numbers you share. 2) Pre-approval means a lender reviewed your documents, income and credit. 3) Even with pre-approval, the lender still reviews the specific home you buy. 4) Ask your lender which one you have, and how long your rate hold lasts.\n\n"+CHK_B+"\n\nGeneral information only. Lender requirements vary.",
 tags="#bramptonrealestate #peelregion #firsttimehomebuyer #keyswithkrishna",
 pattern="1 contrarian / myth + 4 direct address (pre-qualified is not approved)",trigger="fear of a false sense of security",share="the partner you are buying with"),
R(id="r2",time="19:00",theme="cream",tag="MONEY MATH",area="CALEDON",fmt="money-math (everyday: $1.2M home monthly mortgage and interest)",aud="buyer",series="money-math",math="everyday",
 hook="Caledon. $1.2M home. *Monthly mortgage?",kick="AND THE INTEREST?",hprop="calculator",hsay="Caledon. A one point two million dollar home. Monthly mortgage?",
 calc=[("$1.2M home, 20% down","$240,000","$1,200,000 x 20%","$240,000 down payment","piggy","First, twenty percent down on a one point two million dollar home is two hundred forty thousand dollars."),
       ("Mortgage you borrow","$960,000","$1,200,000 - $240,000","$960,000 to borrow","house","Next, that leaves a mortgage of nine hundred sixty thousand dollars."),
       ("Monthly mortgage at 4.39%","$5,255","25 years, example rate","$5,255 a month","calculator","Finally, at four point three nine percent over twenty-five years, the monthly mortgage is about five thousand, two hundred fifty-five dollars.")],
 total=("Interest over 25 years, about","$616,438","on top of the $960,000 you borrow, before property tax, insurance and heat","Example only. $960K mortgage, 25-year amortization, semi-annual compounding. 4.39% example 5-year fixed (Ratehub, Dec 30, 2026); not an offer. Lenders also apply a stress test. Not mortgage, tax or legal advice.","So over twenty-five years, the interest alone adds up to about six hundred sixteen thousand, four hundred thirty-eight dollars."),
 cta="Like, comment and *share with your co-buyer",csay="Like, comment and share this with your co-buyer in Caledon. "+CTAW,
 fine="Example only. Lenders decide. Not mortgage advice.",
 cap="Caledon. $1.2M home. Monthly mortgage?\n\nExample only: a $1.2M home with 20% down, 25-year amortization, semi-annual compounding.\n1) 20% down = $240,000.\n2) Mortgage = $1,200,000 - $240,000 = $960,000.\n3) At 4.39%, the monthly mortgage is about $5,255.\nOver 25 years that is about $1,576,438 repaid, so about $616,438 is interest. Property tax, insurance and heat are extra. Lenders also apply a stress test and debt ratios. Source: Ratehub best 5-year fixed rate 4.39%, Dec 30, 2026; example only, not an offer.\n\nBuying in Caledon? "+INFO+"\n\nExample only. Not financial, tax or mortgage advice.\nCalculations by Krishna Rander's team.",
 tags="#caledon #peelregion #mortgagemath #keyswithkrishna",
 pattern="8 price anchor + 11 interactive guess ($1.2M monthly mortgage)",trigger="surprise at the real number",share="the partner you are buying with"),
R(id="r3",time="20:00",theme="dark",tag="BUYING PROCESS",area="OAKVILLE",fmt="step-by-step (buying process: after the inspection report)",aud="buyer",
 hook="Oakville inspection found issues. *Now what?",kick="SORT BY URGENCY",hprop="clipboard",hsay="Oakville inspection found issues. Now what?",
 pts=[("Read the summary","clipboard","Start with the summary page, then ask the inspector what is urgent.","First, start with the report's summary page, then ask the inspector what is urgent."),
      ("Sort by urgency","search","Sort findings into safety issues, big repairs and minor fixes.","Next, sort the findings into safety issues, big repairs and minor fixes."),
      ("Get a quote","calculator","Get a written quote from a qualified contractor on any big repair.","Now the twist. Then, get a written quote from a qualified contractor on any big repair.","Do this before your condition date passes."),
      ("Talk it through","lawyer","Talk it over with your Realtor® and lawyer. Check the dates in your offer.","Finally, talk it over with your Realtor and lawyer, and check the dates in your offer.")],
 cta="Like, comment and *share with an Oakville buyer",csay="Like, comment and share this with someone buying in Oakville. "+CTAW,
 fine=GENP,
 cap="Oakville inspection found issues. Now what?\n\nBuying in Oakville and the inspection report is back? 1) Start with the summary page, then ask the inspector what is urgent. 2) Sort the findings into safety issues, big repairs and minor fixes. 3) Get a written quote from a qualified contractor on any big repair, before your condition date passes. 4) Talk it over with your Realtor® and lawyer, and check the dates in your offer.\n\nBuying in Oakville? "+INFO+"\n\n"+GENP,
 tags="#oakvillerealestate #haltonregion #homeinspection #keyswithkrishna",
 pattern="7 specific scene cold open (inspection report back)",trigger="fear of a costly surprise",share="the partner who is buying with you"),
R(id="r4",time="21:00",theme="cream",tag="BUYER TIPS",area="MISSISSAUGA",fmt="quick-tip (one tip: pre-listing inspection)",aud="buyer",
 hook="Mississauga listing. *Inspected already?",kick="ASK FIRST",hprop="search",hsay="Mississauga listing. Inspected already?",
 pts=[("Ask for it","clipboard","Ask if the seller had a pre-listing inspection, and ask to read the report.","Ask whether the seller had a pre-listing inspection, and ask to read the report.","Still consider your own inspection.")],
 cta="Like, comment and *share with a Mississauga buyer",csay="Like, comment and share this with someone house hunting in Mississauga. "+CTAW,
 fine="General information only.",
 cap="Mississauga listing. Inspected already?\n\nOne question before you offer on a Mississauga home: did the seller have a pre-listing inspection? Ask your Realtor® to find out, and ask to read the report. Still consider your own inspection.\n\nHouse hunting in Mississauga? "+INFO+"\n\nGeneral information only.",
 tags="#mississaugarealestate #peelregion #homebuyertips #keyswithkrishna",
 pattern="4 direct address with a stake (pre-listing inspection)",trigger="curiosity about a hidden report",share="the partner who is touring with you"),
R(id="r5",time="22:30",theme="dark",tag="BUYER TIPS",area="CAMBRIDGE",fmt="mistake-then-fix (showing checks)",aud="buyer",
 hook="Cambridge showing. *Missed these checks?",kick="TAKE 2 MINUTES",hprop="house",hsay="Cambridge showing. Missed these checks?",
 pts=[("Run the taps","search","Run each tap, flush each toilet, then look under the sinks for stains.","First, run each tap, flush each toilet, then look under the sinks for stains."),
      ("Test windows","house","Open and close a few windows and doors. Do they move easily?","Next, open and close a few windows and doors, and see whether they move easily."),
      ("Try outlets","clipboard","Plug a phone charger into outlets in each room. Note any that fail.","And the outlets? Finally, plug a phone charger into outlets in each room and note any that fail.","Tell your Realtor® about anything odd. A home inspector checks the rest.")],
 cta="Like, comment and *share with a Cambridge buyer",csay="Like, comment and share this with someone buying in Cambridge. "+CTAW,
 fine="General information only. A showing check is not an inspection.",
 cap="Cambridge showing. Missed these checks?\n\nTouring a Cambridge home? Two minutes can show a lot. 1) Run each tap, flush each toilet, then look under the sinks for stains. 2) Open and close a few windows and doors. 3) Plug a phone charger into outlets in each room and note any that fail. Tell your Realtor® about anything odd. A showing check is not an inspection, so a home inspector checks the rest.\n\n"+CHK_B+"\n\nGeneral information only.",
 tags="#kitchenerwaterloo #cambridgeontario #homebuyertips #keyswithkrishna",
 pattern="6 tease + 2 cost of a mistake (showing checks)",trigger="fear of missing something obvious",share="the partner you tour homes with"),
]
FEEDS=[
R(id="f1",time="16:30",theme="dark",pill="FHSA 2027",area="FIRST-TIME BUYERS",
 h1="Jan 1 adds *$8,000 FHSA room.",
 bullets=["$8,000 of new room each year.","$40,000 lifetime limit.","Unused room carries forward, up to $8,000."],
 fine="Source: CRA, FHSA page, Sep 17, 2026. Eligibility rules apply. Not tax advice.",
 cap="Jan 1 adds $8,000 of FHSA room.\n\nIf you have an open First Home Savings Account (FHSA), each year adds $8,000 of room, up to the $40,000 lifetime limit, and unused room can carry forward up to $8,000. Source: CRA, FHSA page updated Sep 17, 2026. Eligibility rules apply, including a qualifying home purchase. Not tax advice.\n\nPlanning your first purchase? "+INFO+"\n\nGeneral information only. Not financial or tax advice.",
 tags="#fhsa #firsttimehomebuyer #keyswithkrishna",fmt="single post, FHSA room (CRA)",pattern="3 number that demands explanation + 4 direct address"),
]
STORIES=[
R(id="s1",time="12:30",theme="dark",pill="NEW REEL",area="PEEL REGION",
 h1="Guess this monthly mortgage. *$1.2M home.",
 bullets=["New Reel tonight, 7 p.m.","20% down. 25 years.","Example numbers only."],
 fine="Example only. Lenders decide. Not mortgage advice.",
 cap="Guess the monthly mortgage on a $1.2M home.\n\nNew Reel on my page tonight at 7 p.m.: the numbers worked out step by step. Example only.\n\nPlanning a purchase? "+INFO+"\n\nExample only. Lenders decide. Not mortgage advice.",
 tags="#mortgagemath #peelregion #keyswithkrishna",fmt="reel-teaser",pattern="11 interactive guess (teases tonight's money-math Reel)"),
R(id="s2",time="17:30",theme="cream",pill="NEW REEL",area="GTA",
 h1="Inspector found issues? *Read this first.",
 bullets=["New Reel tonight, 8 p.m.","4 steps after the report.","Check your offer's dates."],
 fine=GENP,
 cap="Inspector found issues? Read this first.\n\nNew Reel on my page tonight at 8 p.m.: four steps after the inspection report comes back.\n\nBuying soon? "+INFO+"\n\n"+GENP,
 tags="#homeinspection #homebuyertips #keyswithkrishna",fmt="reel-teaser",pattern="7 specific scene cold open (teases tonight's inspection Reel)"),
]

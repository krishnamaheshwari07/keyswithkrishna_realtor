# Content for 2026-12-30 batch
DATE="2026-12-30"
PH="905-452-4298"
SIGN="Krishna Rander, Realtor® | PROPERTY.CA INC., Brokerage"
RAW="https://raw.githubusercontent.com/krishnamaheshwari07/keyswithkrishna_realtor/main/posts/"+DATE+"/"
CTAW="Call nine oh five, four five two, four two nine eight."
CHK_B="Want the full step-by-step list? Comment CHECKLIST for my free buyer checklist."
INFO="Comment INFO to get full details, or call 905-452-4298."
GENP="General information only. Not legal advice."
def R(**k): return k

CHK_S="Want the full step-by-step list? Comment CHECKLIST for my free seller checklist."


REELS=[
R(id="r1",time="11:00",theme="cream",tag="BUYING PROCESS",area="MILTON",fmt="step-by-step (buying process: seller asks to move closing date)",aud="buyer",
 hook="Seller wants later closing. *Say yes?",kick="READ THIS FIRST",hprop="calendar",hsay="Milton seller wants a later closing. Say yes?",
 pts=[("Signed offer","lawyer","Your closing date is in the signed offer. Changing it needs a signed amendment.","First, your closing date is in the signed offer, so changing it takes a signed amendment."),
      ("Your lender","mortgage","Ask your lender if your rate hold and approval still cover the later date.","Next, ask your lender whether your rate hold and approval still cover the later date."),
      ("Your plans","movingbox","Check your movers, your lease end date and your lawyer's calendar.","Now the twist. Then, check your movers, your lease end date and your lawyer's calendar."),
      ("Lawyer review","clipboard","Let your lawyer review any change before you sign it.","Finally, let your lawyer review any change before you sign it.")],
 cta="Like, comment and *share with a Milton buyer",csay="Like, comment and share this with someone buying in Milton. "+CTAW,
 fine="General information only. Not legal advice.",
 cap="Seller wants a later closing. Say yes?\n\nBuying in Milton and the seller asks to move your closing date? 1) Your closing date is in the signed offer, so changing it takes a signed amendment. 2) Ask your lender whether your rate hold and approval still cover the later date. 3) Check your movers, your lease end date and your lawyer's calendar. 4) Let your lawyer review any change before you sign it.\n\n"+CHK_B+"\n\n"+GENP,
 tags="#miltonontario #haltonregion #homebuyertips #keyswithkrishna",
 pattern="4 direct address with a stake + 7 specific scene (closing date change)",trigger="fear of losing control of the deal",share="the partner you are buying with"),
R(id="r2",time="19:00",theme="dark",tag="MONEY MATH",area="OAKVILLE",fmt="money-math (everyday: lower rate vs $50K less borrowed)",aud="buyer",series="money-math",math="everyday",
 hook="Oakville. Lower rate or *$50K less?",kick="WHICH SAVES MORE?",hprop="calculator",hsay="Oakville. Lower rate or fifty thousand less?",
 calc=[("$600K mortgage at 4.39%","$3,284","25 years, example rate","$3,284 a month, your starting point","calculator","First, a six hundred thousand dollar mortgage at four point three nine percent is about three thousand, two hundred eighty-four dollars a month."),
       ("Rate 0.5% lower (3.89%)","$3,120","$3,284 - $164","saves $164 a month","chart","Next, a rate half a percent lower brings the monthly mortgage to about three thousand, one hundred twenty dollars. That saves one hundred sixty-four."),
       ("Borrow $50K less (4.39%)","$3,011","$550K mortgage, 25 years","saves $273 a month","piggy","Then, borrowing fifty thousand dollars less at the same rate brings it to about three thousand and eleven dollars. That saves two hundred seventy-three.")],
 total=("Borrowing $50K less saves more each month, by","$109","but it needs $50K more down, and a lower rate may come with trade-offs","Example only. 25-year amortization, semi-annual compounding. 4.39% example 5-year fixed (Ratehub, Dec 29, 2026); 3.89% is a comparison rate, not an offer. Lenders decide. Not mortgage, tax or legal advice.","So in this example, borrowing fifty thousand less saves about one hundred nine dollars more each month, but it needs fifty thousand more down."),
 cta="Like, comment and *share with your co-buyer",csay="Like, comment and share this with your co-buyer in Oakville. "+CTAW,
 fine="Example only. Lenders decide. Not mortgage advice.",
 cap="Oakville. Lower rate or $50K less?\n\nExample only: a $600K mortgage, 25-year amortization, semi-annual compounding.\n1) $600K at 4.39% = about $3,284 a month.\n2) $600K at 3.89% (0.5% lower) = about $3,120 a month, saving $164.\n3) $550K at 4.39% ($50K less borrowed) = about $3,011 a month, saving $273.\nIn this example, borrowing $50K less saves about $109 more a month, but it needs $50K more down, and a lower rate may come with trade-offs. Lenders decide. Sources: Ratehub best 5-year fixed rate 4.39%, Dec 29, 2026; 3.89% is a comparison rate, not an offer.\n\nBuying in Oakville? "+INFO+"\n\nExample only. Not financial, tax or mortgage advice.\nCalculations by Krishna Rander's team.",
 tags="#oakvillerealestate #haltonregion #mortgagemath #keyswithkrishna",
 pattern="5 timing objection / 3 number that demands explanation (rate vs less debt)",trigger="surprise at the real number",share="the partner you are buying with"),
R(id="r3",time="20:00",theme="cream",tag="BUYING PROCESS",area="GEORGETOWN (HALTON HILLS)",fmt="step-by-step (buying process: closing before the lease ends)",aud="buyer",
 hook="Georgetown closing. *Lease still running?",kick="OVERLAP COSTS",hprop="calendar",hsay="Closing in Georgetown while your lease still runs?",
 pts=[("Compare dates","calendar","Put your closing date right next to your lease end date.","First, put your closing date right next to your lease end date."),
      ("Ask in writing","lawyer","Ask your landlord in writing about ending early. Do not assume.","Next, ask your landlord in writing about ending early, and do not assume the answer."),
      ("Overlap budget","calculator","Budget for a possible overlap: rent plus your new monthly mortgage.","Now the twist. Then, budget for a possible overlap of rent and your new monthly mortgage."),
      ("Plan the move","movingbox","Book movers around the real dates, not the hoped-for ones.","Finally, book movers around the real dates, not the dates you hope for.","General information only. Check your lease and ask your lawyer.")],
 cta="Like, comment and *share with a renting buyer",csay="Like, comment and share this with a renter buying in Georgetown. "+CTAW,
 fine="General information only. Check your lease and ask your lawyer.",
 cap="Georgetown closing. Lease still running?\n\nRenting now and buying in Georgetown? 1) Put your closing date right next to your lease end date. 2) Ask your landlord in writing about ending early, and do not assume the answer. 3) Budget for a possible overlap of rent and your new monthly mortgage. 4) Book movers around the real dates, not the dates you hope for.\n\nBuying in Georgetown? "+INFO+"\n\nGeneral information only. Check your lease and ask your lawyer.",
 tags="#georgetownontario #haltonhills #firsttimehomebuyer #keyswithkrishna",
 pattern="7 specific scene cold open (lease overlap)",trigger="fear of paying twice",share="a friend renting who is about to buy"),
R(id="r4",time="21:00",theme="dark",tag="BUYER TIPS",area="MILTON",fmt="quick-tip (one tip: listing price history)",aud="buyer",
 hook="Milton listing. *Price dropped twice?",kick="ASK WHY",hprop="chart",hsay="Milton listing. Price dropped twice?",
 pts=[("Ask why","chart","Ask your Realtor® for the price history and days on market, then ask why.","Ask your Realtor for the price history and days on market, then ask why it changed.","A drop can mean many things. Compare recent nearby sales.")],
 cta="Like, comment and *share with a Milton buyer",csay="Like, comment and share this with someone house hunting in Milton. "+CTAW,
 fine="General information only.",
 cap="Milton listing. Price dropped twice?\n\nOne question before you offer on a Milton home: what is the price history and how many days has it been on the market? Ask your Realtor®, then ask why it changed. A drop can mean many things, so compare recent nearby sales.\n\nHouse hunting in Milton? "+INFO+"\n\nGeneral information only.",
 tags="#miltonontario #haltonregion #homebuyertips #keyswithkrishna",
 pattern="4 direct address with a stake (price history)",trigger="curiosity about a hidden signal",share="the partner who is touring with you"),
R(id="r5",time="22:30",theme="cream",tag="BUYER TIPS",area="KITCHENER",fmt="mistake-then-fix (listing square footage)",aud="buyer",
 hook="Kitchener listing. *Square footage wrong?",kick="CHECK THE SIZE",hprop="search",hsay="Kitchener listing. Is the square footage right?",
 pts=[("Sizes vary","house","Listing square footage can be an estimate, not a guarantee.","First, listing square footage can be an estimate, not a guarantee."),
      ("Ask for proof","search","Ask your Realtor® where the number came from, and for a floor plan.","Next, ask your Realtor where that number came from, and whether there is a floor plan."),
      ("Measure it","clipboard","Measure the key rooms yourself when you tour. A tape measure is cheap.","Now the twist. Then, measure the key rooms yourself when you tour, because a tape measure is cheap."),
      ("Compare fairly","chart","Compare price per square foot only when sizes are measured the same way.","Finally, compare price per square foot only when the sizes are measured the same way.","General information only. Sizes are often approximate.")],
 cta="Like, comment and *share with a Kitchener buyer",csay="Like, comment and share this with someone buying in Kitchener. "+CTAW,
 fine="General information only. Sizes are often approximate.",
 cap="Kitchener listing. Square footage wrong?\n\nBuying in Kitchener? 1) Listing square footage can be an estimate, not a guarantee. 2) Ask your Realtor® where the number came from, and whether there is a floor plan. 3) Measure the key rooms yourself when you tour. 4) Compare price per square foot only when the sizes are measured the same way.\n\nBuying in Kitchener? "+INFO+"\n\nGeneral information only. Sizes are often approximate.",
 tags="#kitchenerwaterloo #homebuyertips #keyswithkrishna",
 pattern="2 cost of a mistake + 6 tease (listing size)",trigger="surprise at a hidden gap",share="the partner you tour homes with"),
]
FEEDS=[
R(id="f1",time="16:30",theme="cream",pill="BUYER TIPS",area="ETOBICOKE",
 h1="2027 Etobicoke buyer. *Documents ready?",
 bullets=["Pay stubs and a job letter.","Recent tax paperwork.","Bank statements for your down payment."],
 fine="Lender requirements vary. General information only.",
 cap="2027 Etobicoke buyer. Documents ready?\n\nBuying in Etobicoke in 2027? Lenders commonly ask for recent pay stubs and a job letter, recent tax paperwork, and bank statements that show where your down payment came from. Gather them before you start touring so a good home does not wait on paperwork. Lender requirements vary.\n\n"+CHK_B+"\n\nGeneral information only. Lender requirements vary.",
 tags="#etobicokerealestate #mortgagetips #keyswithkrishna",fmt="single post, document checklist",pattern="4 direct address with a stake + 6 tease"),
]
STORIES=[
R(id="s1",time="12:30",theme="dark",pill="NEW REEL",area="GTA",
 h1="Which saves more? *0.5% or $50K?",
 bullets=["New Reel tonight, 7 p.m.","Same home. Two choices.","Example numbers only."],
 fine="Example only. Lenders decide. Not mortgage advice.",
 cap="Which saves more: 0.5% off your rate, or $50K less borrowed?\n\nNew Reel on my page tonight at 7 p.m.: the monthly mortgage compared side by side. Example only.\n\nPlanning a purchase? "+INFO+"\n\nExample only. Lenders decide. Not mortgage advice.",
 tags="#mortgagemath #homebuyertips #keyswithkrishna",fmt="reel-teaser",pattern="11 interactive guess (teases tonight's money-math Reel)"),
R(id="s2",time="17:30",theme="cream",pill="NEW REEL",area="GTA",
 h1="Lease ends after closing. *Now what?",
 bullets=["New Reel tonight, 8 p.m.","4 steps before you close.","Check your lease."],
 fine=GENP,
 cap="Lease ends after your closing. Now what?\n\nNew Reel on my page tonight at 8 p.m.: four steps for renters who are about to buy.\n\nBuying soon? "+INFO+"\n\n"+GENP,
 tags="#firsttimehomebuyer #homebuyertips #keyswithkrishna",fmt="reel-teaser",pattern="7 specific scene cold open (teases tonight's lease Reel)"),
]

# Story chapters for the "Story chapters" guide. Written in our own words from the guides in research/new/chapters.json
# (checked Dec 6 2026). Mission order and the 91 main missions come from content_missions.M; this file adds what each
# chapter is about, who you play, the mission that ends it, points of no return, and the extra entries some guides list.
PCG="https://www.pcgamer.com/games/grand-theft-auto/gta-6-mission-list/"
TG="https://www.thegamer.com/grand-theft-auto-all-story-missions-list-guide/"
KG="https://www.keengamer.com/articles/guides/gta-6-walkthrough-all-chapters-and-story-missions-in-order/"
GB="https://gtabase.com/gta-6/missions"
ES="https://esports.gg/guides/grand-theft-auto-6/gta-6-missions-all-main-story-missions-and-chapters/"
BB="https://beebom.com/gta-6-missions-list-walkthrough/"
FB="https://finalboss.io/gta-6-walkthrough"
FBC=lambda n:f"https://finalboss.io/gta-6-chapter-{n}-walkthrough"
VGC5="https://www.videogameschronicle.com/guide/gta-6-chapter-5-mission-list/"
VGCCO="https://www.videogameschronicle.com/guide/gta-6-checking-out-walkthrough/"
VGCSF="https://videogameschronicle.com/guide/gta-6-chapters-and-mission-list-how-many-chapters-in-gta-6-spoiler-free"
MF5="https://metaforge.app/gta-6/gta-6-chapter-5-missables-endings"

INTRO = ("GTA 6's story has five chapters and 91 main missions. Each chapter moves Jason and Lucia to a new part of Leonida, and "
         "the last mission of each one (marked below) closes the chapter: the next chapter starts straight after it. "
         "Missions can't be replayed from a menu, so make a manual save before each chapter's last mission.")
COUNT_NOTE = ("The 91 count is the one PC Gamer, TheGamer, KeenGamer and esports.gg use. GTABase, finalboss and beebom also number "
              "story steps and objectives (shopping, paying the motel, savings goals), which gives them 109 to 118 entries, and "
              "VGC's spoiler-free list counts 95. Those extra entries are listed under each chapter as \"Also on some guides' lists\".")

# Other names for main missions (other spellings, or a guide's name for the same mission).
ALIASES = {
 "Car Service":["Car Services"],
 "Steal the Zorruso for Randy":["Clonin' Keys, Makin' Gs / Steal the Zorrusso for Randy","Clonin' Keys, Makin' Gs","Steal the Zorrusso for Randy"],
 "Cash Injections":["Call Nate / Cash Injections"],
 "South Leonida Real Estate":["South Leonida Estate"],
 "The End of the Road":["Finale"],
 "Girls' Trip":["Girl's Trip"],
}

# n: (hub, who, summary, last mission, what finishing it does, point-of-no-return note, sources)
CH = {
1:dict(hub="Key Lento and the Leonida Keys (the Prologue is in Hamlet's prison)",
  who="Lucia in the Prologue, then mostly Jason. Lucia comes back in Coming Home and plays Home Sweet Home; Day Release, Tourist Trap and Discharge Time have both.",
  summary="After a short prologue with Lucia in prison, Jason works jobs and favours around Key Lento for locals like Brian, Cal and Donnie and starts saving through BuckMe. Lucia gets out and the two begin building a home together, until the Tourist Trap job goes wrong and the chapter ends with the pair on the run, heading for the Starlet Motel.",
  last="Discharge Time", leads="Finishing Discharge Time starts Chapter 2 with What's in the Bag? at the Starlet Motel in Port Gellhorn.",
  pnr="Tourist Trap is the point of no return. Tourist Trap, Home Sweet Home and Discharge Time run back to back, you lose Jason's house, and cash in your pockets is lost (money in BuckMe Family Savings is kept). Save and deposit first.",
  missable="Lucia's balcony meditation offer after Down to Earth goes away when Chapter 1 ends (KeenGamer).",
  src=[PCG,TG,KG,GB,ES,BB,FB,FBC(1)]),
2:dict(hub="The Starlet Motel in Port Gellhorn",
  who="Mostly Lucia while Jason recovers. From Coffee Break you can switch between Jason and Lucia freely.",
  summary="With Jason laid up, Lucia keeps them going from the Starlet Motel: paying for the room, finding painkillers and taking work from people around Port Gellhorn such as Moses and Dunk. The goal is to save $15,000 to get out, and the chapter ends with the fight out of the motel and the move to Vice City.",
  last="Checking Out", leads="Finishing Checking Out starts Chapter 3 with Welcome to Vice City.",
  pnr="Checking Out is the point of no return. It needs $15,000 saved first (the Prepare for Vice City goal) and the motel stops being your home afterwards. Finish the optional jobs and robberies before you start it.",
  src=[PCG,TG,KG,GB,ES,BB,FB,FBC(2),VGCCO]),
3:dict(hub="Vice City, from the pair's apartment in Bayside",
  who="Jason and Lucia, switching. Some missions are locked to one of them.",
  summary="Settled in a Bayside apartment, the pair take work across Vice City from contacts like Dre'Quan, Boobie, Raul, Randy and Yago, while Lucia sends money to her mother. The jobs build up to a bank robbery planned with Raul, which closes the chapter.",
  last="The Cartel Heist", leads="Finishing The Cartel Heist starts Chapter 4 with Ocean Beach.",
  pnr="Guides don't mark a point of no return here. finalboss says to finish the other jobs, including Yago's race, before Raul's last call, and to save before the heist.",
  missable="Race Against Yago is time-limited and can be missed if you keep pushing the story (KeenGamer).",
  src=[PCG,TG,KG,GB,ES,BB,FB,FBC(3)]),
4:dict(hub="Ocean Beach, Vice City, with the airport (VCIA) as the big target",
  who="Jason and Lucia, switching often. Many prep jobs are played as just one of them (shown on each mission below).",
  summary="Working out of Ocean Beach, the pair deal with Valentina, the lawyer Abe and Nate while they get ready for a huge robbery at Vice City's airport. Prep jobs are split between Jason and Lucia and lead to VCIA Takedown; the chapter then wraps up the fallout and sets up a meeting with Giorgio.",
  last="Starting From Zero", leads="Finishing Starting From Zero starts Chapter 5 with Bird in the Hand.",
  pnr="GTABase calls Sunset the point of no return; the other guides don't name one. Finish the prep jobs before VCIA Takedown and save before it.",
  missable="This Is a Free Call From… is time-limited (KeenGamer), and Bad Driver! has to be done before Power Play (finalboss).",
  src=[PCG,TG,KG,GB,ES,BB,FB,FBC(4)]),
5:dict(hub="Vice City and Grassrivers, from Giorgio's penthouse to the final bridge",
  who="Jason and Lucia together.",
  summary="Following Giorgio's plan, the pair go after a seized shipment in Operation Savage Glory and have to settle things with Abe. Choices at the end of Protective Custody and in The End of the Road decide which ending you get, and free roam opens again afterwards.",
  last="The End of the Road", leads="The End of the Road is the last story mission. After it the ending plays and free roam reopens. See the Endings guide for what decides your ending.",
  pnr="Guides disagree on the point of no return: GTABase says Unfinished Business, finalboss says save before the meeting with Abe, and VGC says save before The End of the Road. Keep a separate save from before Protective Custody so you can try other endings.",
  src=[PCG,TG,KG,GB,ES,BB,FB,FBC(5),VGC5,MF5]),
}

# Order arguments, by chapter.
DISAGREE = {
1:["GTABase and finalboss order the early jobs differently: Gear Up, Unwanted Attention, Lab Fees or Pipework, then Just a Scratch.",
   "GTABase, finalboss and beebom swap Buck Me with Clean Up After Donnie, and Clear Skies with Day Release.",
   "Some guides count the Prologue as its own section rather than Chapter 1's first mission.",
   "PC Gamer hides mission 18's name to avoid spoilers; KeenGamer, GTABase, finalboss and others name it Don Gone."],
2:["beebom has Ambulance Chaser after the painkiller job, and Slam Dunk before Daily Driver.",
   "gtaboss.gg splits the chapters differently and lists names nobody else has, so we don't follow it."],
3:["GTABase's order differs a lot: Meet the Heders third, Tyrone after Mami Knows Best, South Leonida Real Estate near the end, and Hidden Charges before Bricked Up.",
   "Spellings differ: Car Service or Car Services, Zorruso or Zorrusso, South Leonida Real Estate or South Leonida Estate. Steal the Zorruso for Randy is also listed as Clonin' Keys, Makin' Gs."],
4:["GTABase and beebom put Too Much Baggage before Watch It.",
   "VGC's spoiler-free list hides the name of mission 23 (VCIA Takedown elsewhere), and PC Gamer hides mission 25 (Starting From Zero elsewhere)."],
5:["GTABase, MetaForge, beebom and finalboss's chapter page have Doggie Bag before VC Baby; PC Gamer, TheGamer, KeenGamer, esports.gg and VGC have VC Baby first.",
   "TheGamer calls the last mission Finale; PC Gamer hides its name; the others call it The End of the Road."],
}

# Extra entries some guides put in the story list. kind: story (a numbered story step most lists leave out),
# objective (a goal or errand shown as a story step), optional (a job you can skip), unclear (guides disagree).
# when: where it falls, in our words. Entries already in the build (with a map pin) are matched by name.
EXTRAS = [
 (1,"Building a Life","story","Right after Clear Skies: put together the coffee table at Jason's house.",[GB,FBC(1),BB]),
 (1,"Deposit Cash Into BuckMe","objective","A BuckMe step at an ATM.",[GB,FBC(1),BB]),
 (1,"Save for the Future","objective","The first BuckMe Family Savings goal ($5,000).",[GB,FBC(1),BB]),
 (1,"Clock Out","optional","Timed errand after Lucia calls: pick her up from work.",[GB,FBC(1)]),
 (1,"Find the Lost Drugs","optional","A boat search in the swamp, offered after Down to Earth.",[GB,FBC(1)]),
 (2,"Overnight Charges","objective","Early on: talk to Linda at the motel desk.",[GB,FBC(2),BB]),
 (2,"New Look","objective","Get a new hairstyle at the Port Gellhorn salon.",[GB,FBC(2),BB]),
 (2,"How Do I Look?","objective","Buy clothes at Bargain World.",[GB,FBC(2),BB]),
 (2,"Behind on Payments","objective","Pay what you owe for the room.",[GB,FBC(2),BB]),
 (2,"Prepare for Vice City","objective","Save $15,000. Needed before Checking Out.",[GB,FBC(2),BB]),
 (2,"Pick Up a Gun","optional","Offered after Girls' Trip.",[GB,FB]),
 (2,"Hit Avery Pawn","optional","Robbery job, opens after Coffee Break.",[GB,FB]),
 (2,"Hit Kingpin Bowling","optional","Robbery job, opens after Coffee Break.",[GB,FB]),
 (2,"Impounded Vehicle","optional","Opens after Coffee Break.",[GB,FB]),
 (3,"Encrypted Hard Drive","objective","Cal's visit to the Bayside apartment, after Dealer's Choice.",[FBC(3),BB]),
 (3,"Heist Planning","story","The briefing after Security Expert, before the bank job.",[GB,FBC(3),BB]),
 (3,"Get Your Wheels","optional","A vehicle job you can skip.",[GB,FBC(3)]),
 (4,"Pool Day","unclear","After Another Life. GTABase calls it optional and missable; finalboss and beebom list it as part of the story.",[GB,FBC(4),BB]),
 (4,"Blood Sweat and Gear","story","Lucia, after Making Gainz: gym prep for the airport job.",[GB,FBC(4),BB]),
 (4,"Pay Abe's Fee","objective","Abe's $150,000 fee, needed later for Protective Custody.",[FB,FBC(5),BB,MF5]),
 (4,"Tie Up Loose Ends","objective","A step after the airport job.",[GB,FBC(4),BB]),
 (4,"It's a Date!","optional","A date for Jason and Lucia together.",[GB,FBC(4),BB]),
 (4,"Bad Driver! (Find Felipe)","optional","After Party Hard. Timed: do it before Power Play.",[GB,FBC(4)]),
 (5,"Honest Abe","story","After Operation Savage Glory: dealing with Abe.",[GB,FBC(5),MF5,BB]),
 (5,"Unfinished Business","story","After Honest Abe, before Protective Custody. GTABase calls it the point of no return.",[GB,FBC(5),MF5,BB]),
]

# Where an extra entry falls (it comes after this main mission). Others are listed just before the chapter's last mission.
AFTER = {"Building a Life":"Clear Skies","Clock Out":"Coming Home","Find the Lost Drugs":"Down to Earth","Overnight Charges":"What's in the Bag?",
 "New Look":"What's in the Bag?","How Do I Look?":"What's in the Bag?","Behind on Payments":"What's in the Bag?","Pick Up a Gun":"Girls' Trip",
 "Hit Avery Pawn":"Coffee Break","Hit Kingpin Bowling":"Coffee Break","Impounded Vehicle":"Coffee Break","Prepare for Vice City":"Coffee Break",
 "Encrypted Hard Drive":"Dealer's Choice","Heist Planning":"Security Expert","Pool Day":"Another Life","Pay Abe's Fee":"Lawyer Up",
 "Blood Sweat and Gear":"Making Gainz","Bad Driver! (Find Felipe)":"Party Hard","Tie Up Loose Ends":"VCIA Takedown",
 "Honest Abe":"Operation Savage Glory","Unfinished Business":"Operation Savage Glory"}
# Point-of-no-return notes on single missions.
PNR = {"Tourist Trap":"Chapter 1 point of no return: you lose Jason's house and any cash you carry. Put money in BuckMe Family Savings and save first.",
 "Checking Out":"Chapter 2 point of no return: needs $15,000 saved, and the Starlet Motel stops being your home. Save first.",
 "Sunset":"GTABase calls this the Chapter 4 point of no return (other guides don't name one).",
 "Unfinished Business":"GTABase calls this the Chapter 5 point of no return (other guides disagree)."}
KIND_LABEL = {"main":"Main story mission","story":"Story step (most mission lists leave it out)","objective":"Story objective, not a mission",
 "optional":"Optional job","unclear":"Guides disagree whether it's required"}

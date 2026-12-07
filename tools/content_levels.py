# Hearts, criminal profile and fastest-way guide (data/guides.json id "levels", drawn by js/levels.js).
# Written in our own words from the guides in SOURCES. Each block may carry a "kind" the levels page draws
# in its own style; the plain fields (p, list, steps, table) are kept so the Ask chat and the plain guide
# renderer still read every block.

SOURCES = {
 "keengamer-rel": ("KeenGamer: relationship guide, raising Jason and Lucia's bond", "https://www.keengamer.com/articles/guides/gta-6-relationship-guide-how-to-raise-jason-and-lucias-bond/"),
 "gamerant-relfarm": ("GameRant: how to farm relationship levels", "https://gamerant.com/gta-6-jason-lucia-farm-relationship-level-max-grand-theft-auto-6/"),
 "raiddex-rel": ("RaidDex: relationship with Lucia, hearts and levels", "https://raiddex.com/en/gta-6/guides/relationship-lucia"),
 "gta6house-rel": ("GTA6.house: farm relationship levels fast", "https://gta6.house/guides/gta-6-farm-relationship-levels-jason-lucia"),
 "vice-hot": ("VICE: how to get Hot Together", "https://www.vice.com/en/article/how-to-get-hot-together-in-gta-6/"),
 "gtabase-lowerprofile": ("GTABase: how to lower your criminal profile", "https://www.gtabase.com/gta-6/articles/how-to-lower-criminal-profile-in-gta-6"),
 "rarethief-profile": ("Rare Thief: fastest way back to Professional", "https://rarethief.com/gta-vi-criminal-profile-how-to-get-back-to-professional/"),
 "timesaver-profile": ("Timesaver: all 5 profile levels and icons", "https://timesaver.gg/blog/gta-6-criminal-profile-explained"),
 "beebom-heat": ("Beebom: heat system, losing wanted stars", "https://beebom.com/gta-6-heat-system-lose-wanted-level-stars/"),
 "keengamer-cops": ("KeenGamer: lose the cops and clear your wanted level", "https://www.keengamer.com/articles/guides/gta-6-how-to-lose-the-cops-and-clear-your-wanted-level/"),
 "redbull-money": ("Red Bull: make money fast in single player", "https://www.redbull.com/gb-en/gta-6-make-money-fast-single-player-guide"),
 "leonida-romance": ("Leonida Interactive: sex and romance, heart levels", "https://leonidainteractive.com/wiki/guides/gta-6-sex-and-romance/"),
 "gameswiki-romance": ("The Games Wiki: sex and romance", "https://thegameswiki.com/gta6/wiki/sex-and-romance"),
 "techwiser-icons": ("TechWiser: GTA 6 icons and symbols", "https://techwiser.com/gta-6-icons-meaning/"),
 "gtabites-icons": ("GTABites: GTA 6 icons explained", "https://www.gtabites.com/guides/gta-6-icons-explained"),
 "gtabase-money": ("GTABase: full money making guide", "https://www.gtabase.com/articles/gta-6/how-to-make-money-in-gta-6-full-money-making-guide"),
}

def _split(cols):
    """A two-column block: cols for the page, list for the chat and plain renderer."""
    return [f"{c['h']}: {x}" for c in cols for x in c["list"]]

RAISE = ["Joint robberies and Illegal Operations with both of you along (best value, they pay too)",
         "Kiss or cuddle with the heart button (Square / X) once as each character, then sleep in the same bed",
         "Hold hands on the walk (hold R2 / RT, about 15 seconds)",
         "Greet with a hug or kiss and pick the optional chat prompts",
         "Buy food, drinks or clothes together, compliment a new look, open the car door",
         "Outings from the Partner Menu: minigolf, scuba, parachuting, kayaking, gym, beach walk, zoo, shopping",
         "Answer texts and calls fast, and play as Lucia now and then",
         "Pay into BuckMe Family Savings"]
LOWER = ["Ignoring texts and calls, or answering late",
         "Long stretches apart, or splitting up for solo missions (one player lost a full level on a RydeMe ride)",
         "Leaving your partner mid-outing, or alone with police after them",
         "Hitting your partner with a car, or failing a joint mission",
         "Mission choices your partner dislikes: the pool boy scene as Jason, Lucia sleeping over at Freddie Gibbs' bunker in the hurricanes side quest, saying yes to the director in Safe Word",
         "Strip club visits alone (going together is fine)",
         "A brutal criminal profile (RaidDex)"]

TO_PRO = ["Stay undetected: crouch, distract with a thrown bottle or can, whistle a guard over, grab from behind",
          "Aim for arms and legs. Focus shows lethal spots in red and safe ones in yellow",
          "Rob with threats only: take the safe code from the clerk, wipe the camera footage, leave with no stars",
          "Earn the Non-Lethal, Clean Getaway and Undetected bonuses at the end of a job",
          "Pet or feed cats and dogs, help strangers in random events, feed Dolores the snake in Chapter 1",
          "Bin your empty cup (counts once per in-game day)",
          "Let people who surrender go"]
TO_BAD = ["Killing police or chasing down fleeing people pushes you toward Violent",
          "Headshots, explosives (propane tanks too) and running people over",
          "Killing defenceless civilians, lots of cops, or pets pushes you toward Psycho (hunting doesn't count)",
          "Executing downed enemies",
          "Blowing up civilian cars and crowds is the quickest road to Irredeemable"]

HEAT = [["🚗 Vehicle", "Ditch it, steal another or repaint it at a Pay 'n' Spray"],
        ["👕 Clothing", "Change at a clothes store, or use a spare outfit kept in the trunk"],
        ["💇 Appearance", "New hairstyle, or put on a hat or face covering"],
        ["🔫 Weapon", "Stash the gun you used"],
        ["👫 Couple", "Split Jason and Lucia up; police know you as a pair"],
        ["📹 CCTV", "Stay off cameras and leave the area"]]

MONEY = [["Kenton's treasure dives", "After meeting Kenton", "About $200 a coin, a couple of thousand a hunt", "🟨 Quiet"],
         ["South Vice-Dale warehouse", "Chapter 1", "About $13,000 plus a card worth about $6,000", "🟨 Quiet, the gang is already dead"],
         ["Hunting for Bret", "Chapter 2, Jason", "Hundreds to thousands a kill", "🟨 Quiet, animals only"],
         ["Demolition Derby wins", "Once Ambrosia Raceway opens", "$3,800 to $6,300 a win", "🟨 Quiet"],
         ["Back-door store robberies", "Chapter 3", "$6,000 to $15,000", "🟨 Mostly quiet, snap gun on staff"],
         ["Car thefts for Moses and Randy", "Chapters 2 and 3", "$1,000 to $20,000 a car", "🟨 Mostly quiet with the slim jim"],
         ["Three Sheets Liquor", "Chapter 1", "About $2,300 to $7,000+", "🟨 Mostly quiet, night takedowns"],
         ["Pilot Pete's drops", "Chapter 4", "$10,000 to $20,000 a run", "Not reported"],
         ["Small bank jobs", "Chapter 3", "$5,000 to $45,000", "🟥 Loud, needs the Dye Pack Jammer"],
         ["Large bank vaults", "Chapter 4", "$65,000 to $205,000", "🟥 Loud, instant 4 stars"]]

COLS_HEARTS = [{"h": "✅ Raises hearts", "list": RAISE}, {"h": "❌ Costs hearts", "list": LOWER}]
COLS_PROFILE = [{"h": "🟨 Moves you toward Professional", "list": TO_PRO}, {"h": "😈 Moves you toward Psycho", "list": TO_BAD}]

LEVELS = {
 "id": "levels",
 "title": "Hearts, profile and the fastest ways",
 "src": ["leonida-romance", "gameswiki-romance", "techwiser-icons", "gtabites-icons", "keengamer-rel", "gamerant-relfarm", "raiddex-rel", "gta6house-rel", "vice-hot", "gtabase-lowerprofile",
         "rarethief-profile", "timesaver-profile", "pcg-profile", "gamerant-profile", "beebom-heat", "keengamer-cops",
         "redbull-money", "gtabase-money", "gtabase-endings"],
 "intro": "Every level Jason and Lucia can sit at, shown with the hearts and badges you'll see on this page, plus the quickest way to move each one where you want it: hearts up to Hot Together, the criminal profile back to Professional, wanted stars gone, and the money for the best ending. No guide has published point values, so speeds are what players have reported.",
 "blocks": [
  {"kind": "part", "anchor": "hearts", "h": "❤️ Relationship hearts",
   "p": "Jason and Lucia share one relationship level, out of 4. The game shows it as a single heart that changes with the level: broken and purple at the bottom, pink in the middle, on fire at the top. Hold Right on the D-pad and it's the heart between their two portraits, or open the map and press L1 / LB for the Jason & Lucia tab. It can drop a level but never below Running on Empty, apart from the hidden Breakdown level below."},
  {"kind": "ladder", "h": "The 4 heart levels", "src": ["leonida-romance", "gameswiki-romance", "techwiser-icons", "gta6house-rel", "keengamer-rel", "raiddex-rel"],
   "tones": ["h1", "h2", "h3", "h4"], "hearts": [1, 2, 3, 4],
   "table": {"head": ["Icon", "Level", "How the couple acts", "What it gets you"], "rows": [
    ["Broken purple heart, split in two", "1/4 Running on Empty", "Barely any affection. Hand-holding and kisses dry up, and in the portrait they stand apart with arms folded.", "Blocks the good endings. Sit here too long and it can lock."],
    ["Half-broken heart, purple fading to pink, cracked from the top", "2/4 Not So Hot", "They get along as partners, nothing more. Some guides call it Partners in Crime.", "Nothing yet. Keep going."],
    ["Whole pink heart", "3/4 Crazy in Love", "Lots of affection: kisses, holding hands, warmer chat.", "Fixing Jason's house early starts you here."],
    ["Pink heart in flames", "4/4 Hot Together", "The closest they get. In the portrait Lucia leans on Jason with her arm around him, and a double-heart icon shows over your home on the map.", "Needed for endings 7 and 8. Unlocks optional intimate scenes from the double-heart chat option."]]}},
  {"kind": "icons", "h": "Heart pop-ups", "src": ["gameswiki-romance", "techwiser-icons", "gta6house-rel"],
   "table": {"head": ["Icon", "Meaning"], "rows": [
    ["heart:up Pink heart with a plus", "Something you did raised the relationship. Shows on the right of the screen."],
    ["heart:big Flaming heart with a plus", "A big boost."],
    ["heart:down Broken purple heart with a minus", "Something you did hurt the relationship."]]},
   "note": "When the level itself changes, a bigger notice with both portraits shows in the bottom-right corner."},
  {"kind": "fast", "h": "⚡ Fastest way to Hot Together", "src": ["gamerant-relfarm", "gta6house-rel", "raiddex-rel", "vice-hot"],
   "steps": [
    "Before Coming Home, fix up Jason's house and finish the five prep errands. You start Lucia's return at Crazy in Love (3/4). The errands vanish after that mission.",
    "Kiss-and-sleep loop: face your partner and press the heart button (Square / X). Switch characters and do it again. Then sleep in the same bed until morning. That's three boosts a loop.",
    "Repeat the loop. Players report about 5 to 10 minutes per level. Kisses only count once per character until you sleep, so spamming them does nothing.",
    "No time to sleep? Run the beginner Market Range at Rodgers Ranch & Shooting Range as Jason, then as Lucia. Smaller boosts, but quick.",
    "For hearts and cash at once, do robberies and Illegal Operations together, holding hands on the walk in."],
   "time": ["Before Ch 1 ends", "3 boosts a loop", "5 to 10 min a level", "No bed needed", "Pays too"],
   "pins": [["missions-coming-home", "Coming Home"]]},
  {"kind": "split", "h": "What raises and lowers hearts", "src": ["keengamer-rel", "raiddex-rel", "gta6house-rel", "vice-hot", "gtabase-endings"],
   "cols": COLS_HEARTS, "list": _split(COLS_HEARTS)},
  {"kind": "warn", "h": "💔 Hidden level: Breakdown (0/4)",
   "p": "There's a fifth, hidden level below the four. You can only hit it in Chapter 5, when Jason and Lucia talk about the relationship before meeting Abe: if you're at Not So Hot or lower you can pick Split Up, and the level drops to Breakdown. They stay partners in crime, and it changes which endings you can get. No guide shows an icon for it.",
   "src": ["gameswiki-romance"]},
  {"kind": "warn", "h": "⚠️ Don't get stuck at the broken heart",
   "p": "GTA6.house reports that leaving the relationship at Running on Empty too long can lock it there, which shuts you out of the good endings. The level also locks once you finish the story. Fix it before Protective Custody, and make a manual save first.",
   "src": ["gta6house-rel", "gamerant-relfarm"]},

  {"kind": "part", "anchor": "profile", "h": "😈 Criminal profile",
   "p": "Jason and Lucia each have their own profile, shown as a devil face whose colour and look change with each tier. Hold Right on the D-pad, or open the Jason & Lucia menu, to check it. It moves both ways between the first four tiers. Irredeemable is permanent."},
  {"kind": "ladder", "h": "The 5 profile tiers", "src": ["timesaver-profile", "pcg-profile", "gamerant-profile", "rarethief-profile"],
   "tones": ["t1", "t2", "t3", "t4", "t5"],
   "table": {"head": ["Badge", "Tier", "What it looks like", "What it changes"], "rows": [
    ["🟨🙂", "Professional", "Yellow devil with a calm face. Violence only when needed, people knocked out not killed.", "Focus fills from non-lethal takedowns and kind acts. You can surrender. Needed for the best ending."],
    ["🟧😠", "Hardened", "Orange devil, frowning. Easy to mix up with Professional, so read the label.", "Same Focus as Professional. You can surrender."],
    ["🟪😈", "Violent", "Purple devil, gritted teeth. You skip non-lethal options and shoot cops and bystanders.", "Focus fills from headshots instead. A Violent Jason at the bridge means the Failed Escape ending."],
    ["⬜👹", "Psycho", "Light grey devil with red eyes. Lots of dead cops, civilians or pets.", "Headshot Focus. You can't surrender, and police come in lethal."],
    ["⬛💀", "Irredeemable", "Dark grey, cracked. Psycho-level violence kept up for a long stretch.", "No Focus refill. No surrender. Police shoot on sight. Permanent for that save."]]}},
  {"kind": "icons", "h": "What the pop-ups mean", "src": ["rarethief-profile", "timesaver-profile"],
   "table": {"head": ["Icon", "Meaning"], "rows": [
    ["🟡", "A yellow icon on the right of the screen: you did something clean, like Non-Lethal, Clean Getaway or Undetected."],
    ["😈", "A purple devil on the right of the screen: you did something violent and the profile took a hit."],
    ["🐌", "Slow motion with a warning: you're close to Irredeemable. You get two of these before it sticks (IGN, via Timesaver)."]]}},
  {"kind": "fast", "h": "⚡ Fastest way back to Professional", "src": ["timesaver-profile", "rarethief-profile", "gtabase-lowerprofile"],
   "steps": [
    "Stop the bleeding: no headshots, no explosives, no driving through people. Switch to a suppressed gun and melee.",
    "Replay an Illegal Operation you've already cleared, quietly: grab guards from behind, take the loot, leave before police show, and earn both end-of-job bonuses. Timesaver credits VICE with this as the quickest fix.",
    "Between runs, do quiet store robberies: mask on, get the safe code from the clerk, wipe the camera footage, walk out with no stars.",
    "Fill the gaps with kindness: pet and feed cats and dogs, help strangers, bin your empty cup once a day. These also top up Focus.",
    "If you get spotted, Retry From Checkpoint instead of fighting your way out, and keep a second save slot.",
    "Check the badge after each job. Psycho is the last tier you can climb back from."],
   "time": ["Right away", "Best single fix", "Cash too", "Small, steady", "Saves a slip", "Track it"],
   "pins": [["secrets-dolores-the-snake", "Dolores the snake"]]},
  {"kind": "split", "h": "What moves the profile", "src": ["timesaver-profile", "gtabase-lowerprofile", "rarethief-profile", "pcg-profile"],
   "cols": COLS_PROFILE, "list": _split(COLS_PROFILE)},
  {"kind": "warn", "h": "⛔ Irredeemable can't be undone",
   "p": "Every guide we read agrees there's no way back from Irredeemable on that save. GTABase says only glitches move it. The real fix is loading a save from before the slow-motion warnings, so keep a manual save at Professional before big fights.",
   "src": ["gtabase-lowerprofile", "timesaver-profile", "rarethief-profile"]},

  {"kind": "part", "anchor": "wanted", "h": "⭐ Wanted stars",
   "p": "There are 6 stars. A street fight can earn ⭐, shooting a bystander ⭐⭐ or ⭐⭐⭐, and at ⭐⭐⭐⭐⭐⭐ police bring tanks and jets. Losing the cops without killing them also keeps your profile clean."},
  {"kind": "ladder", "h": "Star states", "src": ["keengamer-cops", "beebom-heat"], "tones": ["w1", "w2", "w3", "w4"],
   "table": {"head": ["Stars", "State", "What it means", "Do this"], "rows": [
    ["☆", "Hollow", "A crime was reported but they don't know it's you.", "Leave the scene now."],
    ["⭐", "Solid", "Police can see you and are chasing.", "Break line of sight."],
    ["✨", "Flashing", "They've lost you and are searching.", "Hide, change your look, leave the search zone."],
    ["🔴", "Red", "The chase is over but the area is still hot.", "Stay out of the Hot Area until it fades."]]}},
  {"kind": "fast", "h": "⚡ Fastest way to lose the stars", "src": ["keengamer-cops", "beebom-heat"],
   "steps": [
    "Break line of sight through alleys and side streets, not long open roads.",
    "Out of sight, clear the heat icons under your stars: swap the car, change clothes or hair, stash the gun, split Jason and Lucia.",
    "Get outside the marked Hot Area on the map and stay out until it cools.",
    "At 6 stars none of this works. Only cheats clear it, and they unlock after you finish the game."],
   "time": ["First", "Biggest drop", "Then wait", "6 stars"]},
  {"kind": "icons", "h": "Heat icons under the stars", "src": ["keengamer-cops"],
   "table": {"head": ["Icon", "How to clear it"], "rows": HEAT}},

  {"kind": "part", "anchor": "money", "h": "💰 Money for the best ending",
   "p": "The best ending wants $2,000,000 in BuckMe Family Savings (goals at $5k, $15k, $100k and $2M), and paying in also helps the hearts. Money in the fund can't come back out. You can only carry $20,000 in cash, so bank it at an ATM often."},
  {"kind": "table", "h": "Earners that keep you Professional", "src": ["redbull-money", "gtabase-money", "gtabase-endings"],
   "table": {"head": ["Job", "Opens", "Reported take", "Profile-safe?"], "rows": MONEY},
   "pins": [["activities-treasure-dives", "Kenton's treasure dives"]]},
  {"kind": "fast", "h": "⚡ Fastest safe route to $2M", "src": ["redbull-money", "gtabase-endings"],
   "steps": [
    "Early: Three Sheets Liquor and the South Vice-Dale warehouse in Chapter 1, then Kenton's dives and Bret's hunts.",
    "Middle: car thefts for Moses and Randy and back-door store robberies, all done quietly.",
    "Late: bank vaults pay the most but come with 4 stars. Do them as a couple, knock people out instead of killing, and use the wanted steps above.",
    "Deposit each haul into BuckMe as you go, and pay Abe's $150,000 fee before Protective Custody."],
   "time": ["Ch 1 to 2", "Ch 2 to 3", "Ch 4", "All game"]},

  {"kind": "part", "anchor": "notes", "h": "🧭 Where guides disagree or are silent", "p": ""},
  {"h": "Open questions", "list": [
    "Level 2's name: KeenGamer says Not So Hot; RaidDex, GTA6.house and Beebom say Partners in Crime.",
    "Heart icons: Leonida Interactive, The Games Wiki, TechWiser and GTA6.house all describe a broken purple heart, a half-broken purple-to-pink heart, a whole pink heart and a flaming heart. GTABites calls the top one a glowing heart. TechWiser says the fire is inside the heart, Leonida Interactive says around it, so ours shows both. Our hearts are drawn by us to match those descriptions, not copied from the game.",
    "Profile badge colours: Timesaver says Psycho is light grey with red eyes and Irredeemable dark grey and cracked. TechWiser says Psycho is lilac with red eyes, a lilac face breaking apart marks the Breaking Point warning, and Irredeemable is grey.",
    "Intimate scenes: KeenGamer ties them to Hot Together; RaidDex says the double-heart chat option can start one earlier. Check in game.",
    "No guide publishes points, a meter or how many kind acts move the profile a tier. Times above are player reports.",
    "Headshots on armed enemies: one popular Reddit reply says they didn't cost Professional; treat that as anecdotal.",
    "Tier colours come from VICE and the GTA Wiki via Timesaver and match PC Gamer. Timesaver also sells boosting services.",
    "Wanted colours: Beebom describes them as blue while police look for you, deep red in a chase and light red while they search, which differs from KeenGamer's states above.",
    "Money figures vary by playthrough. None are confirmed by Rockstar."]}],
}

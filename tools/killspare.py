#!/usr/bin/env python3
"""Builds data/killspare.json: every kill-or-spare (life or death) story choice, per game,
with what each option leads to. Written in our own words from the guides in SOURCES.
An outcome is listed only where a guide reports it; where guides disagree the card says so.
Run: python3 tools/killspare.py   (checks that every pin id exists in the site data)"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPDATED = "2026-11-30"

SOURCES = {
 # GTA 6
 "vgc-halifax": ("VGC: Should you shoot Halifax in GTA 6?", "https://www.videogameschronicle.com/guide/should-you-shoot-halifax-in-gta-6-kill-or-spare-him-in-dubious-provenance/"),
 "screenrant-halifax": ("Screen Rant: Kill or spare Halifax", "https://screenrant.com/gta-6-kill-spare-halifax-choice/"),
 "vice-halifax": ("VICE: Trust Halifax or not?", "https://www.vice.com/en/article/gta-6-trust-halifax-or-not-missable-rewards/"),
 "gamerant-gta6": ("Game Rant: All choices in GTA 6", "https://gamerant.com/gta-6-all-choices-consequences/"),
 "techwiser-gta6": ("TechWiser: GTA 6 choices and consequences", "https://techwiser.com/gta-6-all-choices-consequences/"),
 "gta6walk": ("GTA6Walk: Choices and consequences", "https://gta6walk.com/guides/choices-and-consequences/"),
 "boostbase-gta6": ("BoostBase: GTA 6 choices", "https://www.boostbasegg.com/gta-6/guides/choices"),
 "gamersheroes-gta6": ("Gamers Heroes: GTA 6 choices guide", "https://www.gamersheroes.com/game-guides/grand-theft-auto-vi-choices-guide/"),
 # GTA IV
 "gtw-gta4": ("Grand Theft Wiki: Choices in GTA IV", "https://www.grandtheftwiki.com/Choices_in_GTA_IV"),
 "igta-gta4": ("iGrandTheftAuto: GTA IV decisions", "https://www.igrandtheftauto.com/gta4/guides/decisions"),
 "screenrant-gta4": ("Screen Rant: Kill Dwayne or Playboy X", "https://screenrant.com/grand-theft-auto-4-kill-dwayne-playboy-difference/"),
 # GTA V
 "sportskeeda-gtav": ("Sportskeeda: Choices in GTA 5 that matter", "https://sportskeeda.com/gta/choices-gta-5-matter-what-players-know"),
 "gamepressure-gtav": ("Gamepressure: GTA 5 endings", "https://www.gamepressure.com/gtav/endings/z255bf"),
 # RDR2 / RDR
 "thegamer-rdr2": ("TheGamer: RDR2's hardest decisions", "https://www.thegamer.com/red-dead-redemption-2-the-10-hardest-decisions-you-have-to-make-in-the-game-what-comes-next/"),
 "thegamer-rdr2-honor": ("TheGamer: How honor changes RDR2's story", "https://www.thegamer.com/red-dead-redemption-2-honor-changes-story/"),
 "fandom-honor": ("Red Dead Wiki: Honor", "https://reddead.fandom.com/wiki/Honor"),
 "segmentnext-rdr2": ("SegmentNext: RDR2 endings", "https://segmentnext.com/red-dead-redemption-2/mechanics/endings"),
 "gamesradar-rdr": ("GamesRadar: Red Dead Redemption's morality", "https://www.gamesradar.com/is-red-dead-redemptions-morality-the-best-yet"),
 "inverse-rdr": ("Inverse: Red Dead Redemption's honor system", "https://inverse.com/gaming/red-dead-redemption-honor-system"),
 # Episodes from Liberty City, Red Dead Online
 "gtw-tlad": ("Grand Theft Wiki: Missions in The Lost and Damned", "https://www.grandtheftwiki.com/Missions_in_The_Lost_and_Damned"),
 "tvtropes-tlad": ("TV Tropes: The Lost and Damned", "https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/GrandTheftAutoIvTheLostAndDamned"),
 "tvtropes-tbogt": ("TV Tropes: The Ballad of Gay Tony", "https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/GrandTheftAutoTheBalladOfGayTony"),
 "gtabase-rdo": ("GTABase: A Land of Opportunities missions", "https://gtabase.com/red-dead-redemption-2/online/red-dead-online-a-land-of-opportunities-story-missions"),
 "rdr2org-rdo": ("RDR2.org: A Land of Opportunities guide", "https://www.rdr2.org/guides/a-land-of-opportunities-guide/"),
}

def O(pick, now=None, later=None):
    d = {"pick": pick}
    if now: d["now"] = now
    if later: d["later"] = later
    return d

GAMES = {}

# ---------------------------------------------------------------- GTA 6
GAMES["gta6"] = {
 "intro": "Every point in the story where you decide if someone lives or dies, and what each option leads to. Killing usually costs you on the criminal profile, and the profile feeds into the ending, so sparing is the safe default when you're going for the best ending. Missions can't be replayed, so save first.",
 "items": [
  {"id": "halifax", "who": "Benedict Halifax", "mission": "Dubious Provenance", "chapter": "Chapter 3", "as": "Jason, then Lucia",
   "where": "Capri: the antique shop, then his garage or storage lockup",
   "setup": "Halifax is an antiques dealer and con artist who walks off with Jason and Lucia's statue. Jason chases him on a jet ski, a boat and on foot, and Lucia finishes the chase. Earlier in the strand you choose whether to hand him the statue and whether to trust him.",
   "options": [
     O("Spare him", "He runs off and you loot his lockup: the statue, cash and jewellery, and a Vapid '32 Hustler you can keep or sell.", "Keeps the criminal profile clean, which helps toward Professional and the best ending."),
     O("Shoot him", "Ends his part in the story, brings police attention and you have to get away through Capri's narrow streets.", "Counts against the criminal profile. Guides say it doesn't change later story missions."),
     O("Refuse the statue (earlier)", "You can call him back about the statue later.", "VICE says if you never call him back before Chapter 3 ends, you lose parts 2 and 3 of the strand and their rewards."),
   ],
   "tip": "Hand over the statue, trust him, then spare him. Every guide we read recommends sparing.",
   "disagree": "Cash in the lockup: about $2,500 (VGC) or about $1,000 (VICE). Screen Rant says you get the same rewards even if you shoot him; VGC says the loot comes with sparing. TechWiser says shooting flags Lucia as Violent. VGC's page also calls him Benjamin in one place.",
   "pin": "missions-dubious-provenance", "tags": ["statue", "Evelyn", "Hustler"],
   "src": ["vgc-halifax", "screenrant-halifax", "vice-halifax", "gamerant-gta6", "techwiser-gta6", "gta6walk", "gamersheroes-gta6"]},
  {"id": "arnold", "who": "Arnold", "mission": "Hey Arnold!", "chapter": "Chapter 1", "as": "Jason", "where": "The pier at the Crastenburg Hotel, Key Lento",
   "options": [
     O("Spare him", "Arnold swims away. Doing nothing counts as sparing (TechWiser).", "Restrained rating on the profile. Several guides say Brian pays you $10,000 in Chapter 4."),
     O("Shoot him", "No reward.", "Pushes Jason's profile toward Hardened."),
   ],
   "tip": "Spare him.",
   "disagree": "Gamers Heroes calls the kill an Aggressive bonus rather than Hardened. BoostBase says only one guide reports the $10,000 from Brian and others haven't seen it.",
   "pin": "missions-hey-arnold", "src": ["gamerant-gta6", "techwiser-gta6", "boostbase-gta6", "gamersheroes-gta6"]},
  {"id": "felipe", "who": "Felipe", "mission": "Bad Driver!", "chapter": "Chapter 4 (optional)", "as": "Jason or Lucia", "where": "Millport area",
   "options": [
     O("Spare him", "Felipe texts his thanks and Jason and Lucia lie to Andrea about it.", "Unlocks Collect Felipe's Gift, which gives you his Declasse '80 Impaler for free. Game Rant says sparing also counts for the profile."),
     O("Kill him", "$20,000.", None),
   ],
   "disagree": "Who pays the $20,000: Andrea (TechWiser, GTA6Walk) or straight into BuckMe savings (Gamers Heroes, BoostBase). Where the Impaler waits: a chapel in Millport (TechWiser) or Lost Heaven Cemetery (Gamers Heroes).",
   "pinNote": "No map pin yet for Bad Driver!", "src": ["techwiser-gta6", "gta6walk", "gamersheroes-gta6", "boostbase-gta6", "gamerant-gta6"]},
  {"id": "gustavo", "who": "Gustavo", "mission": "Child's Play", "chapter": "Chapter 4", "as": "Jason",
   "options": [O("Kill him", "Jason kills him."), O("Spare him", "Andres kills him instead.")],
   "setup": "He dies either way, and guides agree the choice doesn't touch the criminal profile.",
   "pin": "missions-child-s-play", "src": ["techwiser-gta6", "gta6walk"]},
  {"id": "monty", "who": "Monty", "mission": "The Missing Link", "chapter": "Chapter 3",
   "options": [O("Feed him to the alligator"), O("Put him down on land", "Andrea shoots him.")],
   "setup": "Monty dies either way. TechWiser says you can earn a Professional bonus by getting all of Raul's answers without lowering him fully into the water.",
   "disagree": "Game Rant and GTA6Walk list no lasting effect at all.",
   "pin": "missions-the-missing-link", "src": ["gamerant-gta6", "techwiser-gta6", "gta6walk"]},
  {"id": "nicole", "who": "Nicole", "mission": "The Cartel Heist", "chapter": "Chapter 3",
   "options": [
     O("Get the $10,000,000 out of the vault", "Nicole lives."),
     O("Trip the alarm or come up short", "Nicole dies and Felipe, the getaway driver, bails."),
   ],
   "disagree": "Only Game Rant lists this. TechWiser says there's no prompt here and it comes down to your prep and speed. Gamers Heroes puts Felipe bailing in a bank heist instead.",
   "pin": "missions-the-cartel-heist", "src": ["gamerant-gta6", "techwiser-gta6", "gamersheroes-gta6"]},
  {"id": "skunkape", "who": "Kirk or the Skunk Ape", "mission": "Skunk Apeology 101", "chapter": "Optional", "where": "The swamp",
   "options": [
     O("Shoot the ape", "$10,000 into BuckMe savings. Gamers Heroes and BoostBase say to wait until it wakes and threatens Kirk."),
     O("Shoot Kirk", "No cash. The ape carries Kirk off."),
   ],
   "setup": "Either way the helicopter crash kills Kirk and the pilot.",
   "disagree": "TechWiser calls the creature Mr. Mangrove. The reward gun is a Laird 350 sniper (TechWiser) or a rifle that no longer fires tranquilizers (Gamers Heroes).",
   "pin": "side-search-for-the-skunk-ape", "src": ["techwiser-gta6", "gamersheroes-gta6", "boostbase-gta6"]},
  {"id": "omar", "who": "Omar", "mission": "VCIA Takedown", "chapter": "Chapter 4", "as": "Jason",
   "options": [O("Spare him", None, "Counts for the criminal profile."), O("Execute him", None, "Counts against the criminal profile.")],
   "disagree": "Only Game Rant lists this one.", "pin": "missions-vcia-takedown", "src": ["gamerant-gta6"]},
  {"id": "raul", "who": "Raul", "mission": "Sunset", "chapter": "Chapter 4",
   "options": [O("Refuse to shoot", "Your partner shoots him."), O("Shoot him", "You put him out of his misery.")],
   "setup": "He dies either way.", "disagree": "Only Game Rant lists this one.", "pin": "missions-sunset", "src": ["gamerant-gta6"]},
  {"id": "mattia", "who": "Mattia or Giorgio", "mission": "Starting From Zero", "chapter": "Chapter 4 or 5", "as": "Jason",
   "setup": "Jason is handed a gun and told to shoot. The gun isn't loaded, so nobody dies.",
   "options": [
     O("Shoot Mattia", "Giorgio calls Jason crazy.", "TechWiser: counts as Ruthless (toward Hardened)."),
     O("Shoot Giorgio", None, "No effect (TechWiser)."),
     O("Shoot neither", None, "Counts as Restrained (toward Professional)."),
   ],
   "disagree": "Chapter 5 (Game Rant) or Chapter 4 (TechWiser, GTA6Walk). GTA6Walk says no option affects the profile.",
   "pin": "missions-starting-from-zero", "src": ["gamerant-gta6", "techwiser-gta6", "gta6walk"]},
  {"id": "yago", "who": "Yago", "mission": "Brother to Brother", "chapter": "Side mission",
   "options": [O("Kill him"), O("Spare him")], "setup": "Yago dies either way and you keep Yago's Elegy.",
   "pin": "side-brother-to-brother", "src": ["techwiser-gta6", "gta6walk"]},
  {"id": "smugglers", "who": "The smugglers", "mission": "Down to Earth", "chapter": "Chapter 1",
   "options": [O("Wound them", None, "Shots to the limbs count toward Professional."), O("Kill them", None, "Counts against the profile.")],
   "disagree": "Only GTA6Walk lists this one.", "pin": "missions-down-to-earth", "src": ["gta6walk"]},
  {"id": "shayna", "who": "Shayna's boyfriend", "as": "Lucia", "mission": "Pick Up Shayna or This Is a Free Call From…",
   "options": [O("Talk her down (He's Not Worth It)"), O("Tell her to shoot (He Deserves It)", "Shayna shoots him.")],
   "disagree": "Guides don't agree on the mission. Gamers Heroes gives the two lines above. TechWiser places it in Pick Up Shayna with the gun on Raph. GTA6Walk places it in This Is a Free Call From… and says fighting pays about $6,500 against about $1,200 plus house loot.",
   "pin": "side-this-is-a-free-call-from", "src": ["gamersheroes-gta6", "techwiser-gta6", "gta6walk"]},
  {"id": "mendez", "who": "Mendez", "mission": "Protective Custody", "chapter": "Chapter 5",
   "options": [
     O("Shoot (R2/RT)", "Jason and Lucia break free.", "Leads on to the bridge or the tower endings."),
     O("Wait and Take Deal (X/A)", "Mendez betrays them.", "Leads to the worst ending, Mendez's Deal, or the secret Rocco ending if they broke up and the other conditions are met."),
   ],
   "tip": "Shoot as soon as the prompt shows. See the Endings tab for the full conditions.",
   "pin": "missions-protective-custody", "src": ["gamerant-gta6", "gta6walk"]},
  {"id": "bridge", "who": "Jason and Lucia", "mission": "The End of the Road", "chapter": "Chapter 5 (finale)", "where": "Bocamar Bridge roadblock",
   "options": [
     O("Swim For It (Triangle/Y)", "Lucia gets away with the hard drive and Jason is arrested, unless the relationship, profiles and savings are high enough for the best ending."),
     O("No Surrender (R2/RT)", "Police shoot them both."),
   ],
   "disagree": "BoostBase says what happens if you Swim For It while armed isn't confirmed. GTA6Walk counts five endings; the guides on our Endings tab count eight.",
   "pin": "missions-finale-the-end-of-the-road", "src": ["gamerant-gta6", "boostbase-gta6", "gta6walk"]},
 ],
 "none": "Not listed yet: a TechWiser summary mentions a Kyle choice in Buddy? and an Eddie Acosta rooftop kill, but we couldn't read that part of the page, so they're left off until another guide confirms them.",
}

# ---------------------------------------------------------------- GTA IV
GAMES["gta4"] = {
 "intro": "Niko gets a handful of chances to let someone go. Spared targets often turn up later as random encounters, and two choices, Playboy X or Dwayne and Deal or Revenge, change rewards and the ending.",
 "items": [
  {"id": "ivan", "who": "Ivan Bytchkov", "mission": "Ivan the Not So Terrible", "options": [O("Help him up", None, "He shows up later as a random encounter, after Actions Speak Louder Than Words."), O("Step on his hand", "He falls.", "He never appears again.")], "pin": "gta4-missions-ivan-the-not-so-terrible", "src": ["gtw-gta4", "igta-gta4"]},
  {"id": "cherise", "who": "Cherise Glover", "mission": "Ruff Rider", "setup": "Jayvon Simson escapes on a bike while Cherise is left behind.", "options": [O("Spare her and chase Jayvon", None, "She becomes a random encounter after The Holland Play."), O("Shoot her", None, "No reappearance.")], "pin": "gta4-missions-ruff-rider", "src": ["gtw-gta4", "igta-gta4"]},
  {"id": "clarence", "who": "Clarence Little", "mission": "Holland Nights", "where": "A rooftop", "options": [O("Walk away", None, "He becomes a random encounter after Blood Brothers."), O("Shoot him", None, "No reappearance.")], "pin": "gta4-missions-holland-nights", "src": ["gtw-gta4", "igta-gta4"]},
  {"id": "gunman", "who": "The last gunman", "mission": "Portrait of a Killer", "setup": "Once the rest are dead, the last gunman drops his weapon.", "options": [O("Shoot him"), O("Walk away")], "disagree": "Grand Theft Wiki says it changes nothing.", "pin": "gta4-missions-portrait-of-a-killer", "src": ["gtw-gta4"]},
  {"id": "dealer", "who": "The diamond dealer", "mission": "Late Checkout", "where": "The hotel kitchen", "options": [O("Shoot him"), O("Walk away")], "setup": "He puts his hands up once the others are dead. Grand Theft Wiki says neither option changes anything.", "pin": "gta4-missions-late-checkout", "src": ["gtw-gta4"]},
  {"id": "darko", "who": "Darko Brevic", "mission": "That Special Someone", "where": "The airport", "options": [O("Shoot him"), O("Let him go")], "setup": "No gameplay effect. Only the conversation on the drive back changes.", "pin": "gta4-missions-that-special-someone", "src": ["gtw-gta4", "igta-gta4"]},
  {"id": "mcreary", "who": "Derrick or Francis McReary", "mission": "Blood Brothers", "setup": "Each brother asks Niko to kill the other. You choose from a rooftop.",
   "options": [O("Kill Derrick", "Francis rewards you.", "Niko goes to Derrick's funeral in Undertaker. iGTA says you can then call Francis once to clear a wanted level."), O("Kill Francis", None, "Niko goes to Francis's funeral in Undertaker.")],
   "disagree": "Grand Theft Wiki says killing Derrick pays $10,000, or $20,000 if you call Francis. iGTA mentions no cash, only the wanted-level call.", "pin": "gta4-missions-blood-brothers", "src": ["gtw-gta4", "igta-gta4"]},
  {"id": "playboy", "who": "Playboy X or Dwayne Forge", "mission": "The Holland Play", "setup": "Playboy asks you to kill Dwayne, then Dwayne calls asking you to kill Playboy.",
   "options": [O("Kill Playboy X", "You get Playboy's penthouse, with the GTA III Claude outfit, a pool table and parking.", "Dwayne becomes a friend you can call for backup."), O("Kill Dwayne", "Playboy pays $25,000.", "Screen Rant says Playboy later regrets it and cuts ties with Niko.")],
   "disagree": "Screen Rant says Dwayne's friendship depends on answering his email kindly; the wikis say it comes automatically.", "pin": "gta4-missions-the-holland-play", "src": ["gtw-gta4", "igta-gta4", "screenrant-gta4"]},
  {"id": "dimitri", "who": "Dimitri Rascalov", "mission": "Deal or Revenge (finale)", "setup": "The last big choice: work with Dimitri on Pegorino's deal, or go after him.",
   "options": [O("Deal", "Leads to If the Price is Right, Mr. and Mrs. Bellic and A Revenger's Tragedy.", "Changes who dies at the wedding and how the story ends."), O("Revenge", "Leads to A Dish Served Cold, Mr. and Mrs. Bellic and Out of Commission.", "A different ending.")],
   "disagree": "Grand Theft Wiki says the choice comes after One Last Thing, with Dimitri. iGTA ties it to Jimmy Pegorino right after That Special Someone.",
   "pin": "gta4-missions-one-last-thing", "src": ["gtw-gta4", "igta-gta4"]},
  {"id": "brian", "who": "Brian Jeremy", "mission": "Bad Standing", "scope": "The Lost and Damned", "as": "Johnny Klebitz",
   "options": [O("Spare him", None, "He can come back later as a random encounter. Grand Theft Wiki's summary says he comes back to kill Johnny and Johnny has to kill him then."), O("Kill him", "Ends the splinter group's leader there.")],
   "disagree": "TV Tropes says if you call in backup, Clay and Terry wipe out the group and you never get the choice.",
   "pin": "gta4-missions-bad-standing", "src": ["gtw-tlad", "tvtropes-tlad"]},
 ],
 "none": "Billy Grey's death in Get Lost is scripted, with no spare option. The Ballad of Gay Tony has no kill or spare choices in the guides we read: every death there is scripted.",
}

# ---------------------------------------------------------------- GTA V
GAMES["gtav"] = {
 "intro": "GTA V's biggest kill or spare choice is the ending, where Franklin decides the fate of Michael and Trevor. A few side missions and random events also let you kill or spare.",
 "items": [
  {"id": "finale", "who": "Michael or Trevor", "mission": "The final choice", "as": "Franklin",
   "options": [
     O("Kill Trevor (Ending A, Something Sensible)", "Michael rams Trevor into a fuel tanker and Franklin's shot sets it off.", "Trevor is gone for good and his unfinished missions can't be played."),
     O("Kill Michael (Ending B, The Time's Come)", "Trevor refuses to help. After a chase Michael falls from a tower, whether you let go or pull him up.", "Michael is gone for good and his unfinished missions can't be played."),
     O("Spare both (Ending C, The Third Way)", "Franklin calls Lester. The three fight off Merryweather and the FIB, then kill Steve Haines, Cheng, Stretch and Devin Weston.", "All three stay playable and missions can be replayed. Guides call it the canon and happy ending."),
   ],
   "tip": "Pick The Third Way, which keeps all three characters.", "pin": "gtav-missions-the-third-way-ending-c-deathwish", "src": ["gamepressure-gtav", "sportskeeda-gtav"]},
  {"id": "beverly", "who": "Beverly and his crew", "mission": "Paparazzo (Franklin's strand)", "as": "Franklin",
   "options": [O("Kill them", None, "Sportskeeda says the gold medal needs this, by an explosion."), O("Spare them")],
   "pinNote": "", "pin": "gtav-side-paparazzo", "src": ["sportskeeda-gtav"]},
  {"id": "bail", "who": "Maude's bail jumpers", "mission": "Maude's bail bond missions", "as": "Trevor",
   "options": [O("Bring them back alive", "More money."), O("Kill them", "Less money.")], "pinNote": "No map pin yet for Maude's bail bonds.", "src": ["sportskeeda-gtav"]},
  {"id": "patrick", "who": "Patrick McReary", "mission": "Getaway Driver random event",
   "options": [O("Drive them away", "About $1,000.", "Patrick becomes a heist gunman."), O("Kill them", "More money.", "Patrick is lost as a gunman.")], "pinNote": "Random event, so there's no fixed pin.", "src": ["sportskeeda-gtav"]},
  {"id": "altruists", "who": "Random event strangers", "mission": "Trevor's random events", "as": "Trevor",
   "options": [O("Do the event normally"), O("Drive them to the Altruist Cult", None, "Deliver at least four people and it leads to the Altruist cult shootout.")], "pinNote": "Random events, so there's no fixed pin.", "src": ["sportskeeda-gtav"]},
 ],
}

# ---------------------------------------------------------------- RDR2
GAMES["rdr2"] = {
 "intro": "Red Dead Redemption 2 tracks kills and mercy through honor. Sparing usually raises it, and Arthur's honor changes his ending scenes, his gravestone and what people say about him. The final mission choice decides how Arthur dies.",
 "items": [
  {"id": "final", "who": "John Marston", "mission": "Red Dead Redemption (final mission)", "chapter": "Chapter 6", "as": "Arthur",
   "options": [
     O("Help John escape", "A cliffside fight with Pinkertons and a showdown with Micah. Small honor gain.", "High honor: Arthur dies watching the sunrise (deer). Low honor: Micah shoots him (wolf)."),
     O("Go back for the money", "A fight with Micah in a cave at Beaver Hollow; Dutch stops it. Small honor loss.", "High honor: Micah leaves Arthur to die (deer). Low honor: Micah stabs him again (wolf)."),
   ],
   "setup": "Arthur's gravestone also changes with honor: flowers and an eagle at high honor, a weathered grave and a coyote at low honor.",
   "disagree": "TheGamer describes Micah beating an honorable Arthur until Dutch steps in; SegmentNext doesn't mention a beating.",
   "pin": "rdr2-missions-red-dead-redemption", "src": ["segmentnext-rdr2", "thegamer-rdr2-honor", "fandom-honor"]},
  {"id": "cleet", "who": "Cleet", "mission": "American Venom", "chapter": "Epilogue 2", "as": "John",
   "setup": "Cleet tells you where Micah is hiding.", "options": [O("Hang him"), O("Spare him", "Sadie shoots him anyway.")], "pin": "rdr2-missions-american-venom", "src": ["thegamer-rdr2"]},
  {"id": "jimmy", "who": "Jimmy Brooks", "mission": "Polite Society, Valentine Style", "chapter": "Chapter 2", "where": "Valentine",
   "options": [O("Save him", "Major honor gain."), O("Kill him", "Major honor loss.")], "pin": "rdr2-missions-polite-society-valentine-style", "src": ["fandom-honor"]},
  {"id": "milliken", "who": "Milliken", "mission": "Visiting Hours", "options": [O("Kill him", "Major honor loss."), O("Leave him")], "pin": "rdr2-missions-visiting-hours", "src": ["fandom-honor"]},
  {"id": "ashton", "who": "Ashton", "mission": "Fatherhood and Other Dreams", "options": [O("Kill him", "Small honor loss."), O("Leave him")], "pin": "rdr2-missions-fatherhood-and-other-dreams-i-and-ii", "src": ["fandom-honor"]},
  {"id": "jeanmarc", "who": "Jean-Marc", "mission": "Idealism and Pragmatism for Beginners", "where": "Saint Denis", "options": [O("Spare him", "Small honor gain."), O("Kill him", "Small honor loss.")], "pinNote": "No map pin yet for this mission.", "src": ["fandom-honor"]},
  {"id": "compson", "who": "Jeremiah Compson", "mission": "The Iniquities of History", "as": "Arthur", "options": [O("Kill him", "Honor gain (Red Dead Wiki trivia)."), O("Spare him")], "pinNote": "No map pin yet for this stranger mission.", "src": ["fandom-honor"]},
  {"id": "foreman", "who": "Anthony Foreman", "mission": "Tilly's kidnapping", "setup": "Arthur and Miss Grimshaw rescue Tilly from Foreman's gang. Tilly is safe either way.",
   "options": [O("Kill him", "Ends it there."), O("Spare him", None, "He turns up later as a bounty you can hunt.")], "pinNote": "TheGamer doesn't name the mission, so there's no pin.", "src": ["thegamer-rdr2"]},
  {"id": "cliffman", "who": "The Blackwater survivor on the cliff", "mission": "A main mission near Valentine", "setup": "A man in a suit hanging from a cliff recognises the gang from Blackwater.",
   "options": [O("Let him fall and loot him", "Valuables, honor loss."), O("Pull him up", "He's grateful and gives you a gift.")], "pinNote": "TheGamer doesn't name the mission, so there's no pin.", "src": ["thegamer-rdr2"]},
  {"id": "odriscoll", "who": "The first O'Driscoll", "mission": "Outlaws from the West", "chapter": "Chapter 1", "where": "A barn at Colter",
   "options": [O("Choke him"), O("Leave him to freeze")], "setup": "TheGamer says this one doesn't matter.", "pin": "rdr2-missions-outlaws-from-the-west", "src": ["thegamer-rdr2"]},
  {"id": "aberdeen", "who": "Bray Aberdeen", "mission": "Aberdeen Pig Farm stranger", "options": [O("Kill him", "Small honor loss.")], "pinNote": "No map pin yet for the Aberdeen farm.", "src": ["fandom-honor"]},
  {"id": "charlotte", "who": "Charlotte Balfour's attacker", "mission": "Camp encounter", "options": [O("Kill him", "Small honor loss."), O("Drive him off")], "pinNote": "Happens in camp, so there's no fixed pin.", "src": ["fandom-honor"]},
  {"id": "lenny", "who": "Lenny", "mission": "Who the Hell is Leviticus Cornwall?", "chapter": "Chapter 2", "options": [O("Save him"), O("Refuse to save him", "Major honor loss.")], "pin": "rdr2-missions-who-the-hell-is-leviticus-cornwall", "src": ["fandom-honor"]},
  {"id": "captives", "who": "Captured enemies (any time)", "scope": "Any time", "options": [O("Spare them", "Small honor gain."), O("Kill them")], "pinNote": "Applies everywhere.", "src": ["fandom-honor"]},
 ],
}

# ---------------------------------------------------------------- RDR (2010)
GAMES["rdr"] = {
 "intro": "Red Dead Redemption judges John through honor and fame. Sparing in duels, bringing bounties in alive and settling encounters without killing all raise honor.",
 "items": [
  {"id": "cannibal", "who": "The cannibal", "mission": "American Appetites (stranger)", "setup": "Once he's lassoed and hogtied you decide what happens to him.",
   "options": [O("Free him", "He's free to keep killing."), O("Leave him to starve"), O("Execute him"), O("Leave him on the train tracks")], "pin": "rdr-side-american-appetites", "src": ["gamesradar-rdr"]},
  {"id": "duels", "who": "Duel opponents", "scope": "Any time", "options": [O("Disarm him", "+200 honor."), O("Kill him")], "pinNote": "Applies everywhere.", "src": ["fandom-honor", "inverse-rdr"]},
  {"id": "bounties", "who": "Bounty targets", "scope": "Any time", "options": [O("Bring him in alive", "+200 honor."), O("Kill him", "+100 honor.")], "pinNote": "Applies everywhere.", "src": ["fandom-honor"]},
  {"id": "encounters", "who": "Strangers in random encounters", "scope": "Any time", "options": [O("Settle it without killing", "+50 honor."), O("Kill an innocent", "-50 honor. Killing a lawman, preacher or nun is -100.")], "pinNote": "Applies everywhere.", "src": ["fandom-honor"]},
 ],
}

# ---------------------------------------------------------------- Red Dead Online
GAMES["rdo"] = {
 "intro": "In the A Land of Opportunities story, some missions end with a moral choice that moves your honor. GTABase says replaying a mission and taking the other path pays out a second time.",
 "items": [
  {"id": "bandit", "who": "The bandit leader", "mission": "Opening mission", "where": "The camp by the post office",
   "options": [O("Spare him", "Honor goes up."), O("Kill him", "Honor goes down.")], "setup": "He offers a treasure map for his life. You get the map either way.",
   "pinNote": "Story missions aren't pinned on the Red Dead Online map yet.", "src": ["rdr2org-rdo"]},
  {"id": "hat", "who": "The outlaw who wants to fake his death", "mission": "If the Hat Fits", "as": "Your posse, for Mr. Horley",
   "options": [O("Refuse and take him in", "Raises your honor and your posse's."), O("Swap hats and let him go", "You follow him and get a reward.")],
   "pinNote": "Story missions aren't pinned on the Red Dead Online map yet.", "src": ["rdr2org-rdo"]},
  {"id": "love", "who": "Allison and Cliff", "mission": "Love and Honor", "where": "Twin Rocks",
   "options": [O("Help them escape", "Posse honor goes up and you get a reward."), O("Kill Cliff and bring Allison back", "Posse honor goes down.")],
   "pinNote": "Story missions aren't pinned on the Red Dead Online map yet.", "src": ["gtabase-rdo", "rdr2org-rdo"]},
  {"id": "tracks", "who": "The train thieves", "mission": "The Right Side of the Tracks", "where": "Briggs Station",
   "options": [O("Save them from the train"), O("Let them die")], "setup": "RDR2.org says either choice completes the mission.",
   "disagree": "GTABase gives the mission to Curtis Malloy; RDR2.org names Mr. Arnsdale.",
   "pinNote": "Story missions aren't pinned on the Red Dead Online map yet.", "src": ["gtabase-rdo", "rdr2org-rdo"]},
 ],
 "none": "The rest of the story, including the last missions, has no kill or spare choice in the guides we read.",
}

def main():
    data = {"updated": UPDATED, "sources": {k: {"title": t, "url": u} for k, (t, u) in SOURCES.items()}, "games": GAMES}
    problems = []
    ids = {}
    ids["gta6"] = set()
    for f in os.listdir(os.path.join(ROOT, "data")):
        if f.endswith(".json") and f not in ("index.json", "geo.json", "guides.json", "landmarks.json", "killspare.json"):
            try:
                v = json.load(open(os.path.join(ROOT, "data", f)))
                if isinstance(v, list): ids["gta6"] |= {i.get("id") for i in v if isinstance(i, dict)}
            except Exception: pass
    for g in GAMES:
        if g != "gta6":
            ids[g] = {i["id"] for i in json.load(open(os.path.join(ROOT, "games", g, "items.json")))}
        for e in GAMES[g]["items"]:
            if e.get("pin") and e["pin"] not in ids[g]: problems.append(f"{g}/{e['id']}: pin {e['pin']} not found")
            for k in e.get("src", []):
                if k not in SOURCES: problems.append(f"{g}/{e['id']}: source {k} missing")
            if not e.get("pin") and e.get("pinNote") == "": e.pop("pinNote")
    out = os.path.join(ROOT, "data", "killspare.json")
    json.dump(data, open(out, "w"), ensure_ascii=False, indent=1)
    n = sum(len(v["items"]) for v in GAMES.values())
    print(f"wrote {out}: {n} choices in {len(GAMES)} games")
    for p in problems: print("PROBLEM", p)
    return 1 if problems else 0

if __name__ == "__main__":
    sys.exit(main())

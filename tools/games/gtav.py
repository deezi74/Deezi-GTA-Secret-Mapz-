"""GTA V story mode content. Descriptions and tips are written in our own words."""
from common import Game
import worlds

PLACES = {
 "Michael's house": (-813, 179), "Franklin's aunt's house": (-14, -1438), "Franklin's Vinewood Hills house": (7, 537),
 "Trevor's trailer": (1974, 3815), "Floyd's apartment": (-1150, -1520), "Lester's house": (1274, -1720),
 "Lester's garment factory": (716, -962), "Vangelico, Portola Drive": (-630, -236), "Blaine County Savings, Paleto Bay": (-110, 6460),
 "FIB Building": (130, -750), "Union Depository": (10, -660), "Maze Bank Tower": (-75, -820), "Premium Deluxe Motorsport": (-56, -1096),
 "Los Santos Customs, Burton": (-365, -131), "Vanilla Unicorn": (128, -1300), "Epsilon Center": (-695, 40), "Port of Los Santos": (900, -3050),
 "Forum Drive": (-80, -1580), "Grove Street": (100, -1940), "Madrazo's ranch": (1390, 1150), "Lifeinvader": (-1080, -250),
 "Richards Majestic studios": (-1100, -480), "Del Perro Pier": (-1700, -1120), "Vespucci Beach": (-1400, -1450), "Altruist Camp": (-1100, 4900),
 "Paleto Cove": (-1600, 5250), "Kortz Center": (-2250, 250), "Vinewood sign": (700, 1200), "Mount Chiliad summit": (500, 5600),
 "Sandy Shores Airfield": (1700, 3250), "McKenzie Field": (2120, 4780), "Davis fire station": (200, -1640), "Paleto sawmill": (-560, 5300),
 "Murrieta Oil Field": (1500, -1900), "Palmer-Taylor Power Station": (2750, 1500), "O'Neil farm": (2440, 4970), "Yellow Jack Inn": (1990, 3050),
 "Hen House": (-300, 6260), "Los Santos Golf Club": (-1330, 60), "Richman tennis courts": (-1500, 80), "Pillbox Hill": (-230, -900),
 "Legion Square": (180, -950), "Merryweather dock": (480, -3150), "Galileo Observatory": (-420, 1150), "Land Act Dam": (1650, 0),
 "Raton Canyon": (-1300, 4400), "Bayview Lodge": (-700, 5800), "Harmony fuel depot": (600, 2780), "Bolingbroke Penitentiary": (1700, 2600),
 "Humane Labs": (3550, 3700), "Fort Zancudo": (-2250, 3150), "Downtown Cab Co.": (900, -150), "Tequi-la-la": (-560, 280),
 "Hookies": (-2190, 4290), "Smoke on the Water": (-1170, -1570), "Towing impound": (400, -1640), "Rogers Salvage & Scrap": (-500, -1700),
 "Ten Cent Theater": (395, -710), "Tivoli Cinema": (-1420, -210), "Doppler Cinema": (330, 180), "Vinewood Bowl": (690, 580),
 "North Yankton (off the map)": (3900, 7350), "Grand Senora satellite station": (2050, 2950), "Cape Catfish pier": (3860, 4460),
 "Lighthouse, El Gordo Drive": (3430, 5170), "Mount Gordo summit": (2950, 5350), "Mount Chiliad tram": (450, 5580),
 "Ammu-Nation, Pillbox Hill": (20, -1110), "Ammu-Nation, Cypress Flats": (810, -2155), "Ammu-Nation, Vinewood": (250, -50),
 "Ammu-Nation, Sandy Shores": (1690, 3760), "Ammu-Nation, Paleto Bay": (-330, 6080), "Ammu-Nation, Chumash": (-3170, 1085),
 "Ammu-Nation, Route 68": (-1115, 2700), "Ammu-Nation, Little Seoul": (-660, -935), "Ammu-Nation, La Mesa": (840, -1030),
 "Ammu-Nation, Palomino Freeway": (2570, 295), "Ammu-Nation, Hawick": (-1310, -390), "Maze Bank Arena": (-250, -2000),
 "Coyote Cross Country start": (1580, 3850), "Alamo Sea triathlon start": (2380, 4280), "Vespucci triathlon start": (-1250, -1700),
 "Sea Beast spot (east coast)": (4100, 3700), "Underwater UFO (north coast)": (760, 7400), "Strawberry storage": (-75, -1300), "West Vinewood": (-450, 250), "Hawick": (-200, -100),
}

SRC = {
 "gtabase-missions": {"title": "GTABase: GTA 5 story missions", "url": "https://www.gtabase.com/grand-theft-auto-v/story-missions"},
 "gtaintel-missions": {"title": "GTA Intel: all GTA 5 story missions in order", "url": "https://gtaintel.com/news/gta-5-all-story-missions-in-order"},
 "gtwiki-sf": {"title": "Grand Theft Wiki: Strangers and Freaks", "url": "https://www.grandtheftwiki.com/Strangers_and_Freaks"},
 "gtawiki-sf": {"title": "GTA Wiki: Strangers and Freaks in GTA V", "url": "https://gta.wiki/w/Strangers_and_Freaks_in_GTA_V"},
 "gtabase-100": {"title": "GTABase: GTA 5 100% completion checklist", "url": "https://www.gtabase.com/grand-theft-auto-v/guides/gta-5-100-completion-guide-checklist"},
 "sk-collect": {"title": "Sportskeeda: GTA 5 collectibles and rewards", "url": "https://sportskeeda.com/gta/full-list-collectibles-rewards-gta-5"},
 "segment-cars": {"title": "SegmentNext: GTA 5 rare vehicles", "url": "https://segmentnext.com/gta-5/items/rare-vehicles"},
 "gr-eggs": {"title": "GamesRadar: GTA 5 easter eggs", "url": "https://www.gamesradar.com/gta-5-easter-eggs"},
 "own": {"title": "Deezi GTA Secret Mapz notes (general game knowledge, written by us)", "url": "https://www.gtabase.com/grand-theft-auto-v/"},
}
MS = ["gtabase-missions", "gtaintel-missions"]

ARCS = [("a1", "Part 1: Franklin meets Michael"), ("a2", "Part 2: Trevor comes to town"), ("a3", "Part 3: The FIB and the Paleto Score"),
        ("a4", "Part 4: The Bureau Raid"), ("a5", "Part 5: The Big Score and the ending")]

# number, name, who, giver, place, arc, kind, note
MISSIONS = [
 ("1","Prologue","Michael, Trevor","","North Yankton (off the map)","a1","heist","Ludendorff, North Yankton, nine years before the rest of the story."),
 ("2","Franklin and Lamar","Franklin","Simeon","Premium Deluxe Motorsport","a1","chase",""),
 ("3","Repossession","Franklin","Simeon","Premium Deluxe Motorsport","a1","shootout",""),
 ("4","Complications","Franklin, Michael","Simeon","Premium Deluxe Motorsport","a1","story",""),
 ("5","Father/Son","Michael","Jimmy","Michael's house","a1","chase",""),
 ("6","Chop","Franklin","Lamar","Forum Drive","a1","chase","Tonya's first Pulling Favors job has to be done before this one unlocks."),
 ("7","Marriage Counseling","Michael, Franklin","Amanda","Michael's house","a1","chase",""),
 ("8","Daddy's Little Girl","Michael","Tracey","Michael's house","a1","story",""),
 ("9","Friend Request","Michael","Lester","Lester's house","a1","stealth",""),
 ("10","The Long Stretch","Franklin","Lamar","Forum Drive","a1","shootout",""),
 ("11","The Good Husband","Michael","Amanda","Michael's house","a1","story","Optional family mission."),
 ("12","Casing the Jewel Store","Michael","Lester","Vangelico, Portola Drive","a1","setup","Jewel Store Job setup."),
 ("13a","Carbine Rifles","Franklin","Lester","Lester's garment factory","a1","setup","Setup for the loud approach."),
 ("13b","Bugstars Equipment","Franklin","Lester","Lester's garment factory","a1","setup","Setup for the smart approach."),
 ("14","BZ Gas Grenades","Franklin","Lester","Port of Los Santos","a1","setup","Setup for the smart approach."),
 ("15","The Jewel Store Job","Michael, Franklin","Lester","Vangelico, Portola Drive","a1","heist","Approach choice: Loud or Smart."),
 ("16","Mr. Philips","Trevor","","Trevor's trailer","a2","shootout",""),
 ("17","Trevor Philips Industries","Trevor","","Trevor's trailer","a2","shootout",""),
 ("18","Nervous Ron","Trevor","Ron","Sandy Shores","a2","shootout",""),
 ("19","Crystal Maze","Trevor","","Sandy Shores","a2","shootout",""),
 ("20","Friends Reunited","Trevor, Michael","","Trevor's trailer","a2","story",""),
 ("21","Fame or Shame","Michael, Trevor","","Michael's house","a2","chase",""),
 ("22","Dead Man Walking","Michael","Dave Norton","Pillbox Hill","a2","shootout",""),
 ("23","Three's Company","Michael, Franklin, Trevor","Dave Norton","FIB Building","a2","shootout",""),
 ("24","By the Book","Michael, Trevor","Steve Haines","Elysian Island","a2","story",""),
 ("25","Hood Safari","Franklin, Trevor","Lamar","Forum Drive","a2","shootout",""),
 ("26","Did Somebody Say Yoga?","Michael","Amanda","Michael's house","a2","story",""),
 ("27","Scouting the Port","Trevor","Floyd","Port of Los Santos","a2","setup","Merryweather Heist setup."),
 ("28","Minisub","","","Merryweather dock","a2","setup","Merryweather Heist setup."),
 ("29","Cargobob","Trevor","","Fort Zancudo","a2","setup","Merryweather Heist setup."),
 ("30","The Merryweather Heist","Michael, Franklin, Trevor","","Port of Los Santos","a2","heist","Approach choice: Offshore or Freighter."),
 ("31","The Hotel Assassination","Franklin","Lester","Downtown","a3","assassination","The only Lester assassination the story needs."),
 ("32","Boiler Suits","","","Pillbox Hill","a3","setup","Blitz Play setup."),
 ("33","Masks","","","Pillbox Hill","a3","setup","Blitz Play setup."),
 ("34","Trash Truck","","","Pillbox Hill","a3","setup","Blitz Play setup."),
 ("35","Tow Truck","","","Pillbox Hill","a3","setup","Blitz Play setup."),
 ("36","Blitz Play","Michael, Franklin, Trevor","","Pillbox Hill","a3","heist","Armored van robbery."),
 ("37","I Fought the Law...","","Devin Weston","Banham Canyon","a3","chase",""),
 ("38","Eye in the Sky","","Steve Haines","FIB Building","a3","story",""),
 ("39","Mr. Richards","Michael","Solomon Richards","Richards Majestic studios","a3","shootout",""),
 ("40","Caida Libre","","Steve Haines","Los Santos International Airport","a3","chase",""),
 ("41","Deep Inside","Franklin","Solomon Richards","Richards Majestic studios","a3","stealth","Unlocks the JB 700 on the Legendary Motorsport site."),
 ("42","Minor Turbulence","Trevor","","Sandy Shores Airfield","a3","chase",""),
 ("43","Paleto Score Setup","Michael, Franklin, Trevor","","Blaine County Savings, Paleto Bay","a3","setup","Paleto Score setup."),
 ("44","Predator","","Steve Haines","O'Neil farm","a3","stealth","Paleto Score setup."),
 ("45","Military Hardware","","","Fort Zancudo","a3","setup","Paleto Score setup."),
 ("46","The Paleto Score","Michael, Franklin, Trevor","","Blaine County Savings, Paleto Bay","a3","heist","Bank robbery with no approach choice."),
 ("47","Derailed","Trevor","","Raton Canyon","a3","chase",""),
 ("48","Monkey Business","Michael, Franklin, Trevor","","Humane Labs","a4","stealth",""),
 ("49","Hang Ten","","Devin Weston","Vespucci Beach","a4","chase",""),
 ("50","Surveying the Score","Michael, Franklin, Trevor","Lester","FIB Building","a4","setup","Bureau Raid setup."),
 ("51","Bury the Hatchet","Michael, Trevor","","North Yankton (off the map)","a4","shootout",""),
 ("52","Pack Man","","","Pillbox Hill","a4","setup","Bureau Raid setup."),
 ("53","Fresh Meat","Michael, Franklin","","Paleto Forest","a4","shootout",""),
 ("54","The Ballad of Rocco","Michael","","Vinewood","a4","shootout",""),
 ("55","Cleaning out the Bureau","Michael","","FIB Building","a4","setup","Bureau Raid setup."),
 ("56","Architect's Plans","Michael","","Pillbox Hill","a4","setup","Bureau Raid setup."),
 ("57","Fire Truck","","","Davis fire station","a4","setup","Bureau Raid setup for the Fire Crew approach."),
 ("58","The Bureau Raid","Michael, Franklin, Trevor","","FIB Building","a4","heist","Approach choice: Fire Crew or Roof Entry."),
 ("59","The Wrap Up","Michael, Franklin, Trevor","","Downtown","a4","shootout",""),
 ("60","Reuniting the Family","Michael","","Michael's house","a5","story",""),
 ("61","Doting Dad","Michael","","Michael's house","a5","story","Optional family mission."),
 ("62","Legal Trouble","Michael","Solomon Richards","Richards Majestic studios","a5","chase",""),
 ("63","Lamar Down","Michael, Franklin, Trevor","","Paleto sawmill","a5","shootout",""),
 ("64","Meltdown","Michael","Solomon Richards","Vinewood","a5","story",""),
 ("65","Parenting 101","Michael","","Michael's house","a5","story","Optional family mission."),
 ("66","Planning The Big Score","Michael, Franklin, Trevor","Lester","Downtown","a5","setup","The Big Score setup."),
 ("67a","Stingers","","","Fort Zancudo","a5","setup","Setup for the Obvious approach."),
 ("67b","Sidetracked","","","Raton Canyon","a5","setup","Setup for the Obvious approach."),
 ("68a","Gauntlet","","","Los Santos","a5","setup","Setup for the Subtle approach (three cars)."),
 ("68b","Driller","","","Davis","a5","setup","Setup for the Subtle approach."),
 ("69","The Big Score","Michael, Franklin, Trevor","Lester","Union Depository","a5","heist","Approach choice: Subtle or Obvious."),
 ("70a","Something Sensible (Ending A)","Franklin","Steve Haines","Murrieta Oil Field","a5","ending","Ending A: Franklin kills Trevor."),
 ("70b","The Time's Come (Ending B)","Franklin","Devin Weston","Palmer-Taylor Power Station","a5","ending","Ending B: Franklin kills Michael."),
 ("70c","The Third Way (Ending C, Deathwish)","Franklin, Michael, Trevor","","Murrieta Oil Field","a5","ending","Ending C: all three live."),
]
TIP = {
 "chase": "Stay close but don't ram early; the target scripts its route. Use the Special ability (Franklin's slow-mo driving, Trevor's rage, Michael's bullet time) on the tight turns.",
 "shootout": "Take cover first and let the enemies come to you. Switch characters when one is pinned. Body armor from Ammu-Nation before you start makes the hard ones easy.",
 "stealth": "Crouch and move slow; the radar shows when you're heard. Silenced pistols and the knife keep it quiet.",
 "setup": "Setups are short. Do them in the order the map gives you, and pick the crew and approach on the planning board before the heist itself.",
 "heist": "Spend money on skilled crew where it counts (hacker and driver for escapes). Quick-save before you start; you can't go back once the crew is chosen.",
 "assassination": "Before you start, sell stocks you hold and buy the stock that Lester's target hurts or helps (save money first with all three characters). Then do the hit and wait for the price to move.",
 "story": "Mostly driving and cutscenes. Use it to buy armor and top up ammo.",
 "ending": "Make a manual save before the final choice. Only Deathwish keeps all three characters playable after the credits.",
}
CHOICE = {
 "15": "Smart: knock out the staff with BZ gas through the vents while dressed as Bugstars pest control, then escape through the storm drain on bikes. Loud: walk in with carbines. Smart gives you more time and a cleaner escape. A good hacker (Paige Harris or the cheaper Rickie Lukens) adds time on the alarm; cheap gunmen and drivers can lose part of the take.",
 "30": "Offshore: Michael and Trevor salvage the device from the seabed with the minisub and Cargobob. Freighter: board the cargo ship and fight through the crew. Neither pays out; Offshore is usually the calmer route.",
 "58": "Fire Crew: drive in as firefighters through the ground floor. Roof Entry: parachute onto the roof and rappel down the shaft. Both pay the same; pick the one you like flying or driving.",
 "69": "Subtle: tunnel under the Union Depository with the driller and lift the gold out with a Cargobob, no train or armored-truck fight. Obvious: hit the armored trucks loudly and escape with the help of the derailed train. The take is similar; Subtle is easier to keep clean, Obvious is the louder fight. Crew members you leveled up earlier lose you less money.",
 "70a": "Ending A ends Trevor's story for good. Michael and Franklin are still playable.",
 "70b": "Ending B ends Michael's story for good. Trevor and Franklin are still playable.",
 "70c": "Deathwish: Franklin refuses both and the three take on everyone together. All three live and stay playable, and you keep access to all of their businesses and side content.",
}

SF = [  # who, giver, strand, missions, place, note
 ("Michael","Abigail Mathers","Abigail",["Death at Sea","What Lies Beneath"],"Paleto Cove","What Lies Beneath needs all 30 submarine parts."),
 ("Michael","Marnie Allen and the Epsilon Program","Epsilon",["Seeking the Truth","Accepting the Truth","Assuming the Truth","Chasing the Truth","Bearing the Truth","Delivering the Truth","Exercising the Truth","Unknowing the Truth"],"Epsilon Center","Starts with a stranger near Raton Pass; donations of $500, $5,000 and $10,000 are part of the strand."),
 ("Franklin","Dom Beasley","Extreme",["Risk Assessment","Liquidity Risk","Targeted Risk","Uncalculated Risk"],"Vinewood Hills","Parachute and vehicle stunts around the map."),
 ("Franklin","Hao","Street races",["Hao Street Races"],"Strawberry storage","Unlocks night street races."),
 ("Franklin","Beverly Felton","Paparazzo",["Paparazzo","Paparazzo: The Sex Tape","Paparazzo: The Partnership","Paparazzo: The Meltdown","Paparazzo: The Highness","Paparazzo: Reality Check"],"West Vinewood",""),
 ("Franklin","Tonya Wiggins","Pulling Favors",["Pulling Favors","Pulling Another Favor","Pulling Favors Again","Still Pulling Favors","Pulling One Last Favor"],"Forum Drive","Towing jobs. The first one opens up the main mission Chop."),
 ("Franklin","Omega","Far Out",["Far Out","The Final Frontier"],"Grand Senora Desert","The Final Frontier needs all 50 spaceship parts; the reward is the Space Docker."),
 ("Franklin","Barry","Grass Roots",["Grass Roots: The Pickup","Grass Roots: The Drag","Grass Roots: The Smoke-in"],"Legion Square",""),
 ("Franklin","Peter Dreyfuss","Letter scraps",["A Starlet in Vinewood"],"Vinewood Hills","Unlocked by finding all 50 letter scraps."),
 ("Franklin","Sasquatch hunter","The Last One",["The Last One"],"Raton Canyon","Only after 100% completion."),
 ("Michael","Barry","Grass Roots",["Grass Roots: Michael"],"Legion Square",""),
 ("Trevor","Barry","Grass Roots",["Grass Roots: Trevor"],"Legion Square",""),
 ("Michael","Mary-Ann Quinn","Exercising Demons",["Exercising Demons: Michael"],"Vespucci Beach","Running, cycling and swimming races."),
 ("Franklin","Mary-Ann Quinn","Exercising Demons",["Exercising Demons: Franklin"],"Del Perro Pier",""),
 ("Trevor","Mary-Ann Quinn","Exercising Demons",["Exercising Demons: Trevor"],"Sandy Shores",""),
 ("Trevor","Maude Eccles","Bail bonds",["Ralph Ostrowski","Larry Tupper","Glenn Scoville","Curtis Weaver"],"Grand Senora Desert","Bring each bail jumper back alive for more money."),
 ("Trevor","Cletus Ewing","Hunting",["Target Practice","Fair Game"],"Bayview Lodge","Unlocks hunting."),
 ("Trevor","Josh Bernstein","Real estate",["Extra Commission","Closing the Deal","Surreal Estate","Breach of Contract"],"Sandy Shores",""),
 ("Trevor","Joe and Josef","Minute Men",["The Civil Border Patrol","An American Welcome","Minute Man Blues"],"Harmony fuel depot",""),
 ("Trevor","Mrs. Philips","Mrs. Philips",["Mrs. Philips","Damaged Goods"],"Trevor's trailer",""),
 ("Trevor","Trevor's rampages","Rampages",["Rampage One","Rampage Two","Rampage Three","Rampage Four","Rampage Five"],"Sandy Shores","Five rampages spread across the map; all five give the Red Mist achievement."),
 ("Trevor","Nigel and Mrs. Thornhill","Celebrity Shakedown",["Nigel and Mrs. Thornhill","Vinewood Souvenirs: Willie","Vinewood Souvenirs: Tyler","Vinewood Souvenirs: Kerry","Vinewood Souvenirs: Mark","Vinewood Souvenirs: Al Di Napoli","Vinewood Souvenirs: The Last Act"],"Vinewood",""),
]
RAMPAGE_PLACES = ["Sandy Shores","Rancho","Davis","Fort Zancudo","Mirror Park"]
EPS_PLACES = ["Raton Canyon","Vinewood","Grapeseed","Grapeseed","Vinewood","Fort Zancudo","Harmony","Epsilon Center"]

COLLECT_SETS = [
 ("Letter scraps",50,"Any","Unlocks A Starlet in Vinewood, which reveals who killed actress Leonora Johnson","Los Santos and Blaine County, often on rooftops, piers and under bridges"),
 ("Spaceship parts",50,"Any (Franklin finishes)","The Final Frontier and the Space Docker buggy","Whole map, often in hard-to-reach spots"),
 ("Submarine parts",30,"Michael","What Lies Beneath for Abigail","Seabed around the coast; you need a submarine"),
 ("Nuclear waste",30,"Any","$23,000 a barrel and a $250,000 bonus for all","Seabed; bought submarine needed"),
 ("Epsilon tracts",10,"Michael","Marnie emails after the tenth","Hidden around the map after Epsilon missions"),
 ("Hidden packages",15,"Any","$7,000 to $25,000 each (four at the Altruist Camp pay $25,000)","11 on the seabed near wrecks, 4 at the Altruist Camp"),
 ("Monkey mosaics",50,"Trevor","Monkey outfits for Trevor","Walls around the map (enhanced versions only)"),
 ("Peyote plants",27,"Any","Play as an animal; golden peyote later lets you play as Bigfoot","Wilderness and towns (enhanced versions only)"),
 ("Wildlife photos",20,"Franklin","Kraken submarine at Cape Catfish pier","Animals around the map (enhanced versions only)"),
 ("Stunt jumps",50,"Any","25 count for 100%, all 50 for the Show Off achievement","Ramps and rooftops, mostly in Los Santos"),
 ("Under the Bridge",50,"Any","25 count for 100%, all 50 for Close Shave","Bridges across the map"),
 ("Knife flights",15,"Any","8 count for 100%","Fly sideways between buildings and rocks"),
]
HUBS = [("Omega's trailer (spaceship parts)","Grand Senora Desert","Spaceship parts are handed in here after Far Out."),
        ("Sonar Collections Dock (submarine parts, nuclear waste)","Paleto Cove","Buy the dock for $250,000 to get the submarine you need for the seabed sets."),
        ("Altruist Camp hidden packages","Altruist Camp","Four $25,000 packages after the Altruist Cult shootout."),
        ("Kraken submarine (wildlife photos reward)","Cape Catfish pier","Spawns after all 20 wildlife photos."),
        ("Golden peyote (after 100%)","Mount Chiliad","Appears early mornings in fog or snow after The Last One.")]

VEHICLES = [
 ("Space Docker","special","Grand Senora Desert","Reward for all 50 spaceship parts."),
 ("Tractor (Utility)","car","Lighthouse, El Gordo Drive","Sits near the lighthouse; can't be bought."),
 ("SandKing","car","Vespucci Beach","Also sold online."),
 ("Submarine","boat","Paleto Cove","Comes with the Sonar Collections Dock."),
 ("Dinghy","boat","Paleto Cove","From the Sonar Collections side job."),
 ("P-996 Lazer jet","air","Fort Zancudo","Steal one and fly it to your hangar to keep it."),
 ("FIB SUV","car","Grand Senora satellite station","Stolen; not for sale."),
 ("FIB Buffalo","car","Grand Senora satellite station","Stolen; not for sale."),
 ("Park Ranger SUV","car","Vinewood sign","Spawns near the sign."),
 ("Unmarked police cruiser","car","Strawberry","Near the Olympic Freeway metro station after dark."),
 ("Obey Tailgater (Michael's car)","car","Los Santos Golf Club","Turns up after a text when it's been impounded."),
 ("Kraken submarine","boat","Cape Catfish pier","Reward for 20 wildlife photos."),
 ("JB 700","car","Richards Majestic studios","On the Legendary Motorsport site after Deep Inside."),
 ("Military Rhino tank","special","Fort Zancudo","Inside the base, guarded."),
 ("Cargobob","air","Fort Zancudo","Military helicopter parked at the base."),
 ("Buzzard attack chopper","air","Fort Zancudo","Parked at the base."),
 ("Duster crop plane","air","McKenzie Field","Trevor's airfield in Grapeseed."),
 ("Blimp","air","Los Santos International Airport","Sometimes over the airport."),
]
SECRETS = [
 ("Los Santos Sea Beast","Sea Beast spot (east coast)","A huge skeleton on the seabed off the east coast. Needs a submarine."),
 ("Giant snowman","La Mesa","Inside a cold storage building; open the narrow door and shoot the boxes."),
 ("Red Dead book","Franklin's Vinewood Hills house","A book by J. Marston on Franklin's shelf."),
 ("Mansion party","Richman","A party behind a Richman mansion at night."),
 ("1.21 gigawatts","Sandy Shores","A power sticker on a circuit box, a Back to the Future joke."),
 ("Face on Mount Chiliad","Mount Chiliad","A face in the mountainside, widely read as a Breaking Bad nod."),
 ("Chiliad mural and UFOs","Mount Chiliad tram","Odd artwork at the tram station. After 100%, UFOs show up here, at Fort Zancudo and at Sandy Shores."),
 ("Mount Gordo ghost","Mount Gordo summit","A ghost over a bloodstained 'Jock' between 11 PM and midnight."),
 ("No Country for Old Men scene","Mount Chiliad","Crashed cars and bodies northeast of the highway bridge; a $25,000 briefcase lies downhill."),
 ("Frozen alien","North Yankton (off the map)","In the prologue, a frozen alien sits under the ice by the rail bridge."),
 ("Underwater UFO","Underwater UFO (north coast)","A crashed saucer on the seabed off the north coast."),
 ("Serial killer clues","Grand Senora Desert","Creepy messages left around Blaine County by the Los Santos Slasher."),
 ("Walk of Fame armor guys","Vinewood","Two men in green armor partway along the Walk of Fame."),
]
HOBBIES = [
 ("Golf","Los Santos Golf Club","Win one 9-hole round at even or under par for 100%."),("Tennis","Richman tennis courts","Win one match."),
 ("Darts","Yellow Jack Inn","Win one game. The Hen House in Paleto Bay has darts too."),("Flight School","Los Santos International Airport","12 lessons; a medal in each for 100%."),
 ("Shooting range","Ammu-Nation, Pillbox Hill","Six challenges with three medals each. Also at the Cypress Flats store."),
 ("Street races (Hao)","Strawberry storage","Five races."),("Off-road races","Sandy Shores","Six races."),("Sea races","Vespucci Beach","Four races."),
 ("Triathlon: Vespucci","Vespucci triathlon start","One of three triathlons."),("Triathlon: Alamo Sea","Alamo Sea triathlon start",""),("Triathlon: Coyote Cross Country","Coyote Cross Country start",""),
 ("Base jump: Maze Bank Tower","Maze Bank Tower","Parachuting counts all base and heli jumps."),("Base jump: Land Act Dam","Land Act Dam",""),("Base jump: Mount Chiliad","Mount Chiliad summit",""),
 ("Strip club","Vanilla Unicorn","One private dance counts for 100%."),("Yoga","Michael's house","Michael only."),("Towing","Towing impound","Franklin's tow jobs after buying the impound."),
 ("Hunting","Bayview Lodge","Cletus's challenges after Fair Game."),("Cinema","Ten Cent Theater","Go alone, and with a friend, for 100% misc items."),
]
PROPERTIES = [("Downtown Cab Co.","Downtown Cab Co."),("Los Santos Golf Club","Los Santos Golf Club"),("Tequi-la-la","Tequi-la-la"),("Hookies","Hookies"),
 ("Smoke on the Water","Smoke on the Water"),("Sonar Collections Dock","Paleto Cove"),("McKenzie Field Hangar","McKenzie Field"),("Towing impound","Towing impound"),
 ("Car Scrapyard","Rogers Salvage & Scrap"),("Ten Cent Theater","Ten Cent Theater"),("Tivoli Cinema","Tivoli Cinema"),("Doppler Cinema","Doppler Cinema"),
 ("Vanilla Unicorn","Vanilla Unicorn")]
SAFEHOUSES = [("Michael's house","Michael's house","Michael"),("Franklin's aunt's house","Franklin's aunt's house","Franklin, early game"),
 ("Franklin's Vinewood Hills house","Franklin's Vinewood Hills house","Franklin, after the Jewel Store Job"),("Trevor's trailer","Trevor's trailer","Trevor"),
 ("Floyd's apartment","Floyd's apartment","Trevor"),("Vanilla Unicorn office","Vanilla Unicorn","Trevor")]
AMMU = ["Ammu-Nation, Pillbox Hill","Ammu-Nation, Cypress Flats","Ammu-Nation, Vinewood","Ammu-Nation, Sandy Shores","Ammu-Nation, Paleto Bay","Ammu-Nation, Chumash",
        "Ammu-Nation, Route 68","Ammu-Nation, Little Seoul","Ammu-Nation, La Mesa","Ammu-Nation, Palomino Freeway","Ammu-Nation, Hawick"]
SHOPS = [("Los Santos Customs","Los Santos Customs, Burton"),("Los Santos Customs","Los Santos International Airport"),("Los Santos Customs","La Mesa"),
         ("Beeker's Garage","Paleto Bay"),("Los Santos Customs","Harmony"),("Premium Deluxe Motorsport","Premium Deluxe Motorsport")]

def build():
    w = worlds.sa13(False)
    G = Game("gtav", w["labels"], PLACES, spread=110, seed=13)
    for (n, name, who, giver, place, arc, kind, note) in MISSIONS:
        order = int(''.join(ch for ch in n if ch.isdigit())) + ({'a': .1, 'b': .2, 'c': .3}.get(n[-1], 0))
        G.add("missions", arc, name, place, exact=place in PLACES, num=n, order=order, chapter=dict(ARCS)[arc], who=who, giver=giver,
              desc=note, approach=TIP[kind], choices=CHOICE.get(n), src=MS,
              areaNote="start spot is approximate" if place not in PLACES else "")
    for (n, name) in [("A2","The Multi Target Assassination"),("A3","The Vice Assassination"),("A4","The Bus Assassination"),("A5","The Construction Assassination")]:
        place = {"A2": "Vespucci", "A3": "Vinewood", "A4": "Vinewood", "A5": "Downtown"}[n]
        G.add("missions", "asn", name, place, num=n, order=100 + int(n[1]), chapter="Optional Lester assassinations", who="Franklin", giver="Lester",
              desc="Optional, after the story.", approach=TIP["assassination"], src=["gtabase-missions"], areaNote="target area is approximate")
    for (who, giver, strand, ms, place, note) in SF:
        for i, m in enumerate(ms):
            p = place
            if strand == "Rampages": p = RAMPAGE_PLACES[i]
            if strand == "Epsilon": p = EPS_PLACES[i]
            sub = {"Michael": "sfm", "Franklin": "sff", "Trevor": "sft"}[who]
            G.add("side", sub, m, p, exact=p in PLACES and i == 0, who=who, giver=giver, strand=strand, order=i + 1, desc=note if i == 0 else "",
                  pct="Counts toward 100%" if who == "Franklin" else "", src=["gtwiki-sf", "gtawiki-sf"], areaNote="start spot is approximate")
    for (name, place, desc) in HUBS:
        G.add("collectibles", "hub", name, place, exact=place in PLACES, desc=desc, src=["sk-collect", "gtabase-100"])
    for (name, sub, place, desc) in VEHICLES:
        G.add("vehicles", sub, name, place, exact=place in PLACES, desc=desc, src=["segment-cars"])
    for p in AMMU:
        G.add("weapons", "store", p, p, exact=True, desc="Weapons, ammo, body armor and attachments." + (" Has a shooting range." if p in ("Ammu-Nation, Pillbox Hill", "Ammu-Nation, Cypress Flats") else ""), src=["own"])
    for (name, place, desc) in SECRETS:
        G.add("secrets", "egg", name, place, exact=place in PLACES, desc=desc, src=["gr-eggs"])
    for (name, place, desc) in HOBBIES:
        G.add("activities", "hobby", name, place, exact=place in PLACES, desc=desc, src=["gtabase-100"])
    for (name, place) in PROPERTIES:
        G.add("places", "property", name, place, exact=place in PLACES, desc="Business you can buy. Five properties count toward 100%.", src=["gtabase-100"])
    for (name, place, who) in SAFEHOUSES:
        G.add("places", "safehouse", name, place, exact=True, who=who, desc="Save, change clothes and sleep here.", src=["own"])
    for (name, place) in SHOPS:
        G.add("places", "shop", name, place, exact=place in PLACES, desc="Car mods and resprays." if "Customs" in name or "Beeker" in name else "Simeon's car dealership.", src=["own"])
    for (name, place, desc) in [("Fleeca bank","Pacific Bluffs","Robbable only in GTA Online."),("Bolingbroke Penitentiary","Bolingbroke Penitentiary","State prison; heavily guarded."),
                                ("Fort Zancudo","Fort Zancudo","Military base; entering raises a four-star wanted level."),("Humane Labs and Research","Humane Labs","Research lab raided in Monkey Business.")]:
        G.add("places", "landmark", name, place, exact=place in PLACES, desc=desc, src=["own"])
    return G

CATS = [
 {"id": "missions", "label": "Story missions", "nav": "Missions", "color": "#ff2e88", "glyph": "star",
  "subs": [{"id": a, "label": l} for a, l in ARCS] + [{"id": "asn", "label": "Optional assassinations"}],
  "lede": "All main story missions in order, including heist setups, both versions of each heist and the three endings, with who you play and where each one starts.",
  "cols": [["num", "#"], ["name", "Mission"], ["who", "Played as"], ["giver", "Given by"], ["area", "Starts in"]]},
 {"id": "side", "label": "Strangers and Freaks", "nav": "Side quests", "color": "#ff8a3d", "glyph": "quest",
  "subs": [{"id": "sff", "label": "Franklin"}, {"id": "sfm", "label": "Michael"}, {"id": "sft", "label": "Trevor"}],
  "lede": "Every Strangers and Freaks mission by character. Franklin's count toward 100% completion; Michael's and Trevor's don't.",
  "cols": [["strand", "Strand"], ["name", "Mission"], ["who", "Played as"], ["giver", "Given by"], ["area", "Starts in"]]},
 {"id": "activities", "label": "Hobbies and pastimes", "nav": "Hobbies", "color": "#ffd23f", "glyph": "flag", "subs": [{"id": "hobby", "label": "Hobbies"}],
  "lede": "Sports, races, flight school and other pastimes. 100% completion needs 42 of the 61 hobby items.", "cols": [["name", "Activity"], ["area", "Where"], ["desc", "What counts"]]},
 {"id": "collectibles", "label": "Collectibles", "color": "#22d3ee", "glyph": "card", "subs": [{"id": "hub", "label": "Hand-in and reward spots"}],
  "lede": "Every collectible set with its total, who can collect it and the reward. The map shows where sets are handed in or rewarded; spot-by-spot pins for each set are not in yet.",
  "cols": [["name", "Spot"], ["area", "Area"], ["desc", "Why it matters"]],
  "tables": [{"h": "Collectible sets", "head": ["Set", "Total", "Who", "Reward", "Where to look"], "rows": [[a, str(b), c, d, e] for a, b, c, d, e in COLLECT_SETS]}]},
 {"id": "vehicles", "label": "Special vehicles", "nav": "Vehicles", "color": "#4d7cff", "glyph": "car",
  "subs": [{"id": "car", "label": "Cars"}, {"id": "boat", "label": "Boats and subs"}, {"id": "air", "label": "Aircraft"}, {"id": "special", "label": "Military and rewards"}],
  "lede": "Rare and special story-mode vehicles and where they turn up.", "cols": [["name", "Vehicle"], ["sub", "Type"], ["area", "Where"], ["desc", "How to get it"]]},
 {"id": "weapons", "label": "Weapons and Ammu-Nation", "nav": "Weapons", "color": "#ff4d4d", "glyph": "gun", "subs": [{"id": "store", "label": "Ammu-Nation stores"}],
  "lede": "Every Ammu-Nation store. Weapons unlock as the story moves on; two stores have shooting ranges.", "cols": [["name", "Store"], ["area", "Area"], ["desc", "Notes"]]},
 {"id": "secrets", "label": "Secrets and easter eggs", "nav": "Secrets", "color": "#b6f23b", "glyph": "eye", "subs": [{"id": "egg", "label": "Easter eggs"}],
  "lede": "Hidden scenes, mysteries and jokes around San Andreas.", "cols": [["name", "Secret"], ["area", "Area"], ["desc", "What it is"]]},
 {"id": "places", "label": "Safehouses, properties and shops", "nav": "Places", "color": "#c084fc", "glyph": "home",
  "subs": [{"id": "safehouse", "label": "Safehouses"}, {"id": "property", "label": "Properties to buy"}, {"id": "shop", "label": "Car shops"}, {"id": "landmark", "label": "Landmarks"}],
  "lede": "Where each character lives, the businesses you can buy and the car shops.", "cols": [["name", "Place"], ["sub", "Type"], ["area", "Area"], ["desc", "Notes"]]},
]

GUIDES = [
 {"id": "endings", "tab": "Endings", "title": "Endings: which one to pick", "src": ["gtaintel-missions", "gtabase-missions"],
  "intro": "At the end of the story Franklin has to choose. Two choices kill one of the other leads for good; the third keeps everyone alive and is the one most players treat as the real ending.",
  "blocks": [
   {"h": "The three endings", "table": {"head": ["Ending", "What happens", "After the credits"], "rows": [
     ["A: Something Sensible", "Franklin kills Trevor on Steve Haines's orders.", "Trevor is gone for good."],
     ["B: The Time's Come", "Franklin kills Michael on Devin Weston's orders.", "Michael is gone for good."],
     ["C: The Third Way (Deathwish)", "Franklin refuses both; all three fight their enemies together.", "All three live and stay playable."]]}},
   {"h": "How to get the best ending", "steps": ["Finish The Big Score with either approach.", "Make a manual save before the choice.", "When Franklin is asked to choose, pick Deathwish (the third option).", "Survive the shootout at the foundry, then go after the targets one by one with each character."]},
   {"h": "Money tip before the ending", "p": "Do the optional Lester assassinations after Deathwish, since they need all three characters' cash for the stock market plays. Ending C keeps all three wallets."}]},
 {"id": "heists", "tab": "Heist choices", "title": "Heist approaches and crew", "src": ["gtaintel-missions", "gtabase-missions"],
  "intro": "Four of the big heists let you pick an approach. The crew you hire takes a cut; skilled members take more but lose less, and cheap ones who survive level up for later heists.",
  "blocks": [
   {"h": "Approach by heist", "table": {"head": ["Heist", "Approaches", "Our pick"], "rows": [
     ["The Jewel Store Job", "Loud (carbines) or Smart (BZ gas, Bugstars disguise, bikes through the storm drain)", "Smart: more time inside and a cleaner escape."],
     ["The Merryweather Heist", "Offshore (minisub and Cargobob) or Freighter (board the ship)", "Offshore: fewer gunfights."],
     ["The Paleto Score", "No choice", "Bring a strong gunman; the escape is a long fight."],
     ["The Bureau Raid", "Fire Crew or Roof Entry", "Either; same payout."],
     ["The Big Score", "Subtle (tunnel, Driller, Gauntlets) or Obvious (armored trucks, train)", "Subtle if you want it quiet; Obvious for a big fight."]]}},
   {"h": "Crew tips", "list": ["Lester's skilled hacker adds time before alarms lock you out.", "A cheap driver can crash and lose part of the take.",
     "Random-event crew (Packie McReary, Taliana Martinez and others) are cheap and good; save them when you meet them on the road.",
     "Crew who survive a heist level up, so reusing a cheap member pays off by The Big Score."]}]},
 {"id": "completion", "tab": "100% checklist", "title": "100% completion checklist", "src": ["gtabase-100"],
  "intro": "What the game counts for 100%. You don't need everything: some groups ask only for part of the total.",
  "blocks": [
   {"h": "What counts", "table": {"head": ["Group", "Weight", "What you need"], "rows": [
     ["Story missions", "55%", "Every main story mission to one of the three endings."],
     ["Strangers and Freaks", "10%", "Franklin's 20 required strands (Michael's and Trevor's don't count)."],
     ["Hobbies and pastimes", "10%", "42 of 61: flight school medals, shooting range, races, triathlons, tennis, darts, golf, parachuting, one private dance."],
     ["Random events", "5%", "Any 14 of 60."],
     ["Miscellaneous", "20%", "16 of 30 listed tasks."]]}},
   {"h": "Easy misc items", "list": ["Buy 5 properties (not the strip club or car storage).", "Buy a car on an in-game website.", "Walk Chop and play fetch.", "Hold up a store.",
     "See a film alone, and with a friend.", "Friend activities: bar, strip club, darts.", "All 50 spaceship parts and all 50 letter scraps.",
     "25 stunt jumps, 25 Under the Bridge, 8 knife flights."]},
   {"h": "Reward", "p": "100% unlocks The Last One for Franklin and the orange 100% shirt, and after that the golden peyote."}]},
 {"id": "stealth", "tab": "Stealth tips", "title": "Stealth and quiet heists", "src": ["own"],
  "intro": "How to keep missions quiet in GTA V story mode. These are our general tips, not step-by-step walkthroughs.",
  "blocks": [{"h": "Basics", "list": ["Crouch to sneak; the minimap ring shows how much noise you make.", "Takedowns from behind with the knife or unarmed are silent.",
     "Suppressors stop gunfire from drawing the whole area.", "Kill or knock out guards out of sight of others.", "Michael's special slows time for clean headshots before a guard can call it in."]},
   {"h": "Heists", "list": ["Jewel Store Smart: gas first, smash cases fast, take the storm drain.", "Bureau Raid: don't rush the server room; follow Lester's guard notes.",
     "Big Score Subtle: let the Driller do the work and keep the Cargobob low on the way out."]}]},
]

CFG = {"id": "gtav", "title": "GTA V", "world": "sa13", "place": "Los Santos and Blaine County", "updated": "2026-11-29",
       "mapCredit": "Original map drawing of San Andreas (2013), shapes and spots approximate",
       "disclaimer": "Fan-made and unofficial. The map is our own drawing, so pins mark the area, not the exact spot. Descriptions are in our own words; each entry names its sources.",
       "categories": CATS, "sources": SRC, "guides": GUIDES,
       "approach": {"cat": "missions", "tab": "Best way per mission", "title": "Best way to play each mission", "src": MS,
                    "lede": "Our tips for every story mission, grouped by part of the story. Heist and ending choices are explained on each card."}}

if __name__ == "__main__":
    G = build(); G.write(CFG)

# BACKGROUND — Monster Hunter: The Kagari Basin v7

For `NEW ENGINE v7`. **Round-0 truth**; once play begins this file is history and the Ledger changes instead. **Player: pick a role and set the `[UNASSIGNED]` entries before starting** (role, name, gender, appearance, main weapon). At Round 0 the GM puts the role in place from §16 `role_variants`, exactly as written. The GM withholds `locked_case_truths`, actor plans not yet seen, undiscovered NPC knowledge, and hidden faction information during play.

**Undefined parts:** anything this background leaves undefined is the AI GM's to develop in play, consistent with its setting anchors and the Monster Hunter world (Rise, World and Wilds as the anchor works for monsters, hunter craft and ecology) — never a gap to wait on, refuse over, or expect the engine to fill. Unsure what Monster Hunter lore says on a monster, a weapon, or a custom → search if a tool exists, never guess.

Design: ONE new land — the Kagari Basin, a wide river basin where bamboo hills, a great forest, storm plains, tar basins, cold lake-isles and a firepeak meet — carrying the feel of all three frontiers at once: a warm, close-knit village of dango stalls and palisades; a living ecology that hunters track, study and eat from; and vast open hunting grounds where the weather itself turns on a hunt. The village, its people, its factions and its names are this land's own. Three separate ecological cycles are colliding in the basin at once and being misread, by almost everyone, as one event. There is no mastermind and no single cause.

### Before starting

- Player sets `[UNASSIGNED]` fields: the PC's **role** (below), name, gender, appearance, and main weapon (any of the 14 weapon types; the main-weapon skill and the starting weapon take that type).
- The name decides the role: a PC named Sada is the Kagari-born hunter; any other name is the player's own character, and the Sada hunter is then an NPC.
- Freeze as Round-0 truth: no clock moves, reveals or belief changes during setup.

**Role** — sets origin, Palico and who the PC already knows. Skills, gear, pay and contract are the same.

| Role | Who | Palico | Knows |
|---|---|---|---|
| Sada | born in Kagari: a smithy apprentice who became a Lodge hunter | Mochi | their sister Yuna, their uncle and teacher Old Tamon, the smith, the village |
| Own character | a hunter trained elsewhere, newly come to Kagari | Kinako (the player may rename her) | nobody yet; Haru Sada, the Kagari-born hunter, is a colleague at the counter |

### For players (no spoilers)

The Kagari Basin is a hunter's country at the far end of a supply road: one village of tiled roofs and bamboo palisades where the river bends, famous for its dango, its smithy, and the Beast-Tide — the bad years, a generation apart, when the basin's monsters come down out of the hills in waves and the village holds its walls or does not.

Around the village the land opens out: the Greenwall Forest, older than any map; the Storm Flats, where riders cross on Sorane-back and the weather can turn a clear morning into a lightning battlefield by noon; the tar-smelling Smoke Basins; the cold Hailmere Isles; and over everything, Firepeak, smoking quietly, the way it has smoked in every living person's memory.

This season the basin is wrong in a way nobody can name. Monsters that belong to different country are being seen in the same valleys. Supply carts have been hit on the village road. The Lodge, the Survey and the village council each have a theory, and every theory is certain.

You are a trained hunter under a Lodge contract, with a Palico partner, a serviceable weapon, and wages due at the month's end. The counter has work. The basin has whatever it has.

**If you are a Sada,** this is home: you grew up here, your sister works the dango kitchen, and a third of your wage is promised to the family roof. **If you are anyone else,** you came up the supply road a few days ago and know the basin only from what carters told you.

### How this background runs (GM)

```text
SPINE    one big quest: the basin's wrong season (quests.main_convergence); it
  opens as an ordinary job (a Great Izuchi pack hitting supply carts) and
  everything else — the Beast-Tide, the Lodge–Survey–council quarrel,
  poachers, weather — hangs on it as threads, never as pre-written segments
TRUTH    there is no single cause and no mastermind (locked_case_truths.
  convergence): three independent ecological cycles collide; a poaching ring
  exploits the chaos and caused none of it; play may end with the PC never
  knowing this, or knowing it wrong — a legitimate outcome (M7)
TIME     world pressures move in weeks; between hunts, routine continuation
  runs the days (engine §2); weather, seasons and other hunters change what
  work exists; nothing waits for the PC
MONSTERS monsters are animals: territorial, hungry, frightened, protecting
  young; most flee when badly hurt; elder dragons are forces of nature, not
  villains; a monster's behaviour comes from its ecology, never from a plot
WORK     postings come from the Lodge counter (Hanae, §10) and from the basin's
  own troubles, inside each place's band; a job never grows harder because
  time passed; work well above the PC exists and is senior hunters' work
  until the PC grows into it — or takes it anyway, at the real risk
PARTY    hunting parties of up to four hunters are normal; the PC's Palico
  always hunts with them; Sorane mounts carry hunters across the open grounds
SUPPLY   item points come back at Kagari (the smithy and the Lodge stores, to
  max) or by buying supplies at field camps (item_point_price); never by
  sleeping (engine §D)
TONE     earthy, food-warm village life against indifferent wild nature: dango
  and canteen meals, Palico banter, smithy talk — and weather, hunger and
  territory that do not care about any of it
```

```yaml
background_id: monster_hunter_convergence_v7
provenance: generated
requested:
  - "A new Monster Hunter background mixing the Rise, World and Wilds settings together."
  - "If the player takes the name Sada, the PC was born here; if not, they were not."
  - "If the player chooses their own character, the Sada role becomes an NPC."
design_logic:
  mystery: {rolled_n: 8, picked: [M1, M2, M3, M5, M6, M7, M8, M9], weighted: [M7]}
  spine_topic: "three independent monster-migration cycles colliding at once and being misread as one event"
  lenses: [combat, factions]
```

## A. Frame

```yaml
setting:
  world: "Monster Hunter — one new land, the Kagari Basin: a river basin where bamboo hills, ancient forest, storm plains, tar basins, cold lake-isles and a smoking firepeak meet, a season's travel from any place the games name"
  era: "an unsettled season, a generation after the basin's last Beast-Tide; exact years unstated and never load-bearing"
  starting_region: "Kagari village, at the river bend where the supply road meets the basin"
  mode: original
  canon_scope: "a new land in the Monster Hunter world, built from the three games' vibe (Rise's village warmth and stampede dread, World's living ecology and frontier survey, Wilds' open grounds, mounts and violent weather). The land, village, peoples, factions and local names are original to this background; the monster species, hunter craft and Palicoes are the world's own. No canon place, body or person appears, and no canon outcome is protected."
  allowed_deviations: "the basin, Kagari village, its Lodge, Survey, council, Reedfolk and Beast-Tide are new; the serpent elders Nushiro and Kazehime and the dragonvein are this land's own facts; no outcome is protected"
```

```yaml
setting_anchors:
  peoples_or_species:
    - "Humans: hunters, handlers, smiths, scholars, merchants, farmers, fisherfolk; the basin's majority, organised through the village council and the Hunters' Lodge."
    - "Wyverians: long-lived, slight, four-fingered people; the basin's elders and some of its smiths are Wyverian, and a Wyverian's counsel carries weight in the village the way an elder's does anywhere."
    - "Palicoes and other Felynes: cat-like companions and workers; a hunter's Palico partner is a colleague with their own skills, gear and opinions, not a pet. Melynx are their thieving wild cousins."
    - "The Reedfolk: the basin's own nomad people of the Storm Flats — Sorane-herders and weather-readers who live in reed-and-hide camps, move with their herds and the storms, and never signed anything with the Lodge. The basin is their country first; the village is a guest that has stayed a hundred years."
    - "Sorane: long-legged feathered riding beasts of the open grounds — swift, storm-wise, opinionated; a ridden Sorane is a partner, and its herders are the basin's best weather judges. Village hunters ride borrowed Sorane from the Lodge string."
    - "Monsters are wildlife, not peoples; the basin's two serpent elders are animals of elder-dragon scale, not gods, whatever the village songs say."
  powers_or_supernatural_rules:
    - "No magic. Nothing in this world is supernatural: no spells, no MP, no curses, no gods acting in events."
    - "Monsters are animals — very large, powerful, territorial animals inside a working ecology: they eat, migrate, breed, defend nests and young, flee when badly hurt, and die. Their extraordinary abilities (fire sacs, bioelectric organs, silk glands, blast-powder scales) are biology, remarkable but physical."
    - "Elder dragons are the exception in scale, not in kind: animals so old and powerful they bend local weather and ecology around themselves — forces of nature with bodies. They are not evil, not intelligent villains, and not puzzles with a moral answer."
    - "The dragonvein: the basin's deep energy seams, a real physical energy some species can drink and store (the dragon element of gear and monsters is the same energy in worked form). Vein pulses worsen weather and agitate energy-drinking species. Geology, not sorcery."
    - "Elemental and status effects come from organs, glands, environments and gear."
    - "TOUGHNESS — HUMANS: people in this world, and hunters above all, are far tougher than real-world humans, as a plain physical fact of the setting, not a power: a hunter swings weapons as heavy as their own body, falls from cliff and canopy heights and lands ready, is thrown the length of a street by a monster's tail and gets up fighting, stands in dragon-fire for the seconds it takes to roll clear, and treats broken-ground falls, burns and maulings that would kill a real person as injuries to be potioned and fought through. Fainting is the body's limit, not death: a fainted hunter is carted home, and actual death on a hunt is rare, shocking, and remembered. Ordinary villagers are less than hunters and still hardier than real people — they work beside these creatures for a living."
    - "TOUGHNESS — MONSTERS: large monsters are tough on a scale past any real animal: hide, scale, shell and muscle that turn ordinary blades and arrows, bones like structural timber, and constitutions that absorb a sustained hunt — dozens of solid hunter-weapon hits, parts breaking and tails severing along the way — before they fall. A hunt is an endurance battle of wounds, exhaustion, broken parts and terrain, never a few clean strikes: damage numbers are progress against that toughness, not literal meat arithmetic. Elder dragons sit above even this: a party does not so much kill one as survive it, wound it, and persuade it to leave, except at the very top of the hunter scale."
  technology:
    - "Hunter craft of the basin: steel and monster-part forging at the village smithy; the 14 weapon types; bowguns and gunpowder; traps, bombs, pods and coatings."
    - "Silk tools: basin hunters train with tamed silkbugs — wirebug-kin kept in woven cages at the Lodge — whose silk threads serve movement and weapon arts (silkbind techniques), as wirebug hunters elsewhere do. A trained hunter carries a silkbug pair."
    - "Tracking craft: scent-trained scoutflies in cages at the Lodge door, footprint and sign reading, survey balloons and marker flags of the Basin Survey, field camps pitched in the grounds (a tent, a supply box, a cooking fire) that a party can raise in an hour."
    - "Village technology: palisade and Beast-Tide fortifications (stake lines, ballistae, fire signals), river boats and lake ferries, the dango kitchen, windmills and waterwheels on the river."
    - "No engines on land, no radio: messages move by rider, cart, boat and scoutfly post."
  institutions:
    - "The Hunters' Lodge of Kagari: the basin's hunters' association under Guild charter — licenses hunters, runs the quest counter, pays rewards, keeps the Sorane string and the field stores, polices poaching in the basin. Its Lodge Warden answers to the village council in council matters and to the Guild in hunting matters, which is not always comfortable."
    - "The Village Council of Kagari: the elder, the smithy, the mill, the ferry and farm households; governs the village, the palisades and the road tolls; speaks for the settled basin."
    - "The Basin Survey: a small expedition of scholars and hunter-surveyors sent to chart the basin's ecology — species, veins, weather — lodged at the village by the council's leave; it holds records and prestige and no authority, and its members do not always remember the second part."
    - "The Reedfolk camps: no institution the village can write to; their elders decide, their herders carry word, and their leave is needed to cross the Flats in bad season whether the Lodge likes it or not."
  religions_or_beliefs:
    - "No organised religion rules events. The village keeps a small shrine to the river and the two serpent elders — offerings for safety, songs at the Tide festival — as custom and comfort, not doctrine. The Reedfolk read weather-signs and honour the land's moods. Hunters everywhere are superstitious about carving knives, first tracks, and eating well before a hunt (a good meal is genuinely believed to make a hunter stronger, and the kitchens cook like it)."
  economics_or_trade:
    - "Zenny (z). Prices (z): a bowl of rice and pickles 60 · a hunter's canteen meal 250 · a dango skewer set 150 · a night's cot and bath at the village inn 200 (Lodge hunters: included in contract) · a potion 80 · a mega potion 210 · rations for a day 90 · a whetstone 40 · a trap (shock or pitfall) 200 · tranq bombs (each) 90 · a barrel bomb 150 · a cart ride to the lake landing (half a day) 300 · river ferry to the Hailmere Isles 250 · a smith's sharpening and check 100 · armour repair 300–2,000 by damage · forging labour for a weapon upgrade 800–3,000 plus parts · a Sorane's tack set 2,500 · a trained Sorane, if a herder will sell at all, 12,000 and her goodwill"
    - "Hunter wages (z): a Lodge contract hunter's wage is 9,000 a month plus lodging, food and Palico keep, paid at month's end. Quest rewards are separate and split by the party: a small pest-control or gathering quest 1,200–2,400 · a standard large-monster hunt 3,600–7,200 · a dangerous hunt (apex-class) 9,000–16,000 · an elder-class investigation pays in standing more than zenny and is rarely posted at all. Carved and gathered materials are the hunter's to sell or forge with, by custom, unless the quest terms say otherwise."
    - "Monster parts are the basin's real wealth: a fresh large-monster carcass's usable parts are worth roughly its quest reward again at the smithy or to traders — which is why poaching pays, and why the Lodge polices it."
  economy_model: "Monster Hunter's zenny economy as the games price it: everyday food and lodging in the low hundreds, gear and forging in the thousands, quest rewards the working hunter's real income on top of a modest contract wage (engine §15 PRICES)"
  tool_prices: cheap
  item_point_price: 60
  law_and_social_structure:
    - "Lodge law under Guild charter: only licensed hunters may take posted quests, hunt restricted (elder-class and protected) species, or trade in restricted parts. Hunting off-quest is tolerated for common species and survival, never for profit in restricted parts."
    - "A quest contract is binding: the named party, the target, the place, the reward. Abandoning a quest mid-hunt for no cause costs standing; fainting three times fails it (the old rule everywhere: three carts home, quest over)."
    - "There is no hunting season and no closed season — the games of the settled countries may keep their calendars, but monsters breed, migrate, hunger and starve on their own cycles, and the Lodge posts work in every month of the year. A contract is written season by season only for pay, lodging and stores; the work itself never stops. A hunting life of years is the ordinary shape of the life, and a campaign of years is reasonable: this background's opening year is a beginning, not a term."
    - "Poaching — unlicensed hunting of restricted species, or trade in their parts — is the basin's serious crime: licence revoked, parts seized, the council's justice after that."
    - "The village council governs the village, road and palisades; the Lodge governs hunting; the Survey governs nothing but its own tents; the Reedfolk govern themselves, and the Flats, in every way that matters when the weather turns."
    - "A hunter's Palico is their registered partner; harming another hunter's Palico is treated like harming the hunter."
  creatures_or_threats:
    - "Large monsters of the basin, and more arriving: Great Izuchi packs and Arzuros in the bamboo hills; Great Jagras, Kulu-Ya-Ku, Pukei-Pukei and Anjanath at the forest edge; Chatacabra, Quematrice and Balahara packs on the Flats; Tobi-Kadachi in the Greenwall canopy; Jyuratodus in the tar basins' black water; Doshaguma packs ranging wide; Rathalos over the hills; Zinogre where the storms gather; Mizutsune on the river; Rey Dau over the Flats; and elder things behind all of it, where a working hunter does not yet belong."
    - "Small monsters and endemic life: Jagras, Kelbi, Aptonoth, Izuchi, Bnahabra swarms, Vigorwasps and Flashflies, Rhenoplos on the Flats, Gajau in the waters, and the basin's own small birds and frogs in every ditch."
    - "Environmental threats are as real as monsters: Greenwall rot and floodwater, Hailmere cold, the Smoke Basins' fire and fumes, Storm Flats lightning and sandtides, Firepeak heat and the White Scar's ice."
    - "Human threats: poachers and parts-smugglers (the Ashen Net and independents), thieves and Melynx, and the country itself when weather turns."
  norms:
    law_and_outlaws:
      - "The law protects licensed hunters doing posted work, caravans on the village road, and the village stores. It cares most about poaching, theft of quest rewards, and anything that endangers the village or the palisades."
      - "A monster that has not attacked people or stock is left alone by custom unless posted; killing for sport shames a hunter. Killing to protect life, stock, or the village is always defensible."
      - "What a hunter carves from their own lawful kill is theirs; what is found poached is evidence, and keeping it is receiving stolen goods."
      - "Eating together matters: a household that feeds you is a household you owe honesty. Refusing an elder's or a herder's food is a statement, and people hear it."
    morale:
      monsters_common: "fight for food, territory, or young; most break off and flee only when badly hurt — strength mostly gone, limping stage, the fight clearly lost (see toughness_scale: a large monster absorbs a sustained hunt before it reaches this point) — unless cornered, enraged, or defending a nest or young, when they fight to the death"
      monsters_apex: "hold territory far longer; flee only when clearly beaten, and remember the hunter who beat them"
      elder_dragons: "do not break; they leave when they choose, on their own business, and a hunter 'driving one off' has usually only been outlasted or ignored"
      poachers: "fight dirty and break early: two of a crew down, the leader down, or a Lodge horn heard, and the rest scatter and drop loads"
      village_militia_and_wall_crews: "hold a wall or gate while it can be held; nobody is expected to die for a supply tent"
      hunters_npc: "professional: withdraw from a hunt that has gone wrong rather than faint for pride; a hunter who carts twice in one hunt calls it, by custom"
  horrors:
    - {what: "an elder dragon at close quarters, fully aware of you", base: 14, marks: "1/2"}
    - {what: "a carcass field after a Beast-Tide wave or a poacher crew has been through", base: 11, marks: "1/2"}

  calibration_notes:
    engine_scale_note: "quest_level (on quests) and challenge_band (on locations) are the ENGINE's numeric scale, NOT stars: they are a separate scale from the ★1–10 star scale in star_scale below and must never be read as stars — a quest_level of 4 is not a ★4 quest, and a challenge_band of 13–18 is not ★13–18; stars rate monsters, quests-as-posted and gear, the engine numbers rate difficulty for play, and the two scales are never converted into each other"
    skill_tiers: {T1: "a trained hunter — Lodge-school basics, safe with the weapon, knows common monsters; ★1–3 work", T2: "a seasoned working hunter — soloes standard large monsters, reads tracks and weather, trusted with posted work alone; ★4–6 work", T3: "a master hunter — a hunter who is great at ★7 IS a master: soloes ★7 reliably, works ★8–9 with a party or at cost; Beast-Tide wall leadership, the basin's first call", T4: "a legend — ★10, elder-class work; the handful of hunters elder dragons are discussed with"}
    class_sources: {ELITE: "a master hunter's long tutelage, a famous teacher's line, or a Reedfolk weather-master's teaching", LEGENDARY: "a legendary hunter's personal method, or a lifetime method no school teaches"}
    equipment_tiers: {T1: "starting gear — iron and bone, rarity 1–3, village-issue quality", T2: "proven gear — rarity 4–6, forged from standard large monsters, a working hunter's real kit", T3: "high gear — rarity 7–9, apex and rare-species parts, master work", T4: "elder gear — rarity 10, elder-dragon and legendary parts, a handful of pieces per generation"}
    star_scale:
      no_rank_bands: "there are NO Low Rank / High Rank / Master Rank bands in this background — those are the games' DLC structure (a Master Rank expansion layer), and this land is read as real life, not as game editions: one continuous scale, ★1–10, for monsters, quests and gear alike, and a hunter's standing is read straight off it — great at ★7 means master, full stop; nobody waits for a DLC to become one"
      monsters: "the Guild rates monsters — and the posted quests against them — in stars, as in the games: T1 = ★1–3 (small monsters and the standard large monsters of settled country), T2 = ★4–6 (hard large monsters, the territorial apex of the near grounds), T3 = ★7–9 (apex-class and rare species — the basin's first-call hunts), T4 = ★10 (elder-class)"
      weapons_and_gear: "gear carries the same stars as its rarity: T1 ★1–3, T2 ★4–6, T3 ★7–9, T4 ★10. A hunt is fairly matched when the hunter's gear star roughly meets the monster's star; hunting far above your star is a wall, and everyone at the counter knows it"
      god_level: "★10 is not just a bigger animal. At the very top of the scale sit beings that change the weather by passing and have ended civilisations: the old records from across the sea tell of a whole kingdom unmade by a single black dragon in one night of fire, and the tellers do not exaggerate for effect — the ruins are still there. Such a being has no challenge band — that phrase describes the being itself, which no band contains; a place's challenge_band (for example Dragonfall Coast's 13–18) is the place's band, not the being's — is never a posted hunt and never a fair fight at any party size the basin could field: it is a disaster a country endures, flees, or buries its dead after. Nothing in the basin's current season is at that level — the serpent elders and the crossing elders are elder-class, ★10's lower shore — but the scale does not stop at what this basin has seen, and no record in this background may cap it lower"
    weapon_and_armour_classes:
      great_sword: "two-handed heavy blade, 1d10, slow, charges"
      long_sword: "one-weapon katana style, 1d8, spirit combos"
      sword_and_shield: "1d6 plus shield; items usable with weapon drawn"
      dual_blades: "paired, 1d4+1d4, fastest, demon mode"
      hammer: "1d10 blunt, stuns, no cutting"
      hunting_horn: "1d8 blunt plus songs that aid the party"
      lance: "1d8 with great shield, counter guard"
      gunlance: "1d8 plus shelling explosions"
      switch_axe: "1d8 morphing axe/sword, phial bursts"
      charge_blade: "1d6 sword mode / 1d10 axe mode, phials and guard"
      insect_glaive: "1d6 fast, kinsect extracts, aerial"
      light_bowgun: "ranged 1d6 by ammo, mobile"
      heavy_bowgun: "ranged 1d8 by ammo, slow, shield option"
      bow: "ranged 1d6, coatings, stamina-driven"
      hunter_armour: "armour sets by tier: T1 light defence, T2 standard, T3 high, T4 elder; skills ride on pieces as in the games"
    toughness_scale:
      hunters: "superhuman by real-world measure (see powers_or_supernatural_rules TOUGHNESS): falls from any hunting-ground height injure pride, not bodies; monster blows that connect throw and wound a hunter but one ordinary hit never kills a healthy hunter outright — fainting (the cart) is the failure state, death the rare exception; a hunter with no armour and no weapon is still stronger and hardier than any real-world strongman"
      large_monsters: "never calibrate a large monster as a real animal with a blade problem: it takes a full hunt — sustained hits over many rounds, visible wound and break stages, stamina and rage cycles — to bring one down; small monsters (Izuchi, Jagras class) are the only creatures that fall in a few hits; apex class add half again the endurance; elder class are terrain events with bodies and are driven off far more often than killed; and above elder class the scale ends in the god-level (calibration_notes.star_scale.god_level) — weather-changing, civilisation-ending — for which even 'driven off' is the wrong word: country is evacuated, and what happens is history, not a hunt"
      ordinary_weapons_and_people: "militia spears, farm tools and ordinary arrows are harassment to a large monster, not a threat — that is why hunters, hunter weapons and hunter armour exist; conversely a large monster's casual blow is a lethal event for unarmoured bystanders caught squarely, which is why villages evacuate rather than muster"
    unit_tiers: {T1: "village hands and militia levies", T2: "wall crews and palisade installation teams", T3: "a veteran hunting party working as one", T4: "none — no army of hunters exists"}
```

```yaml
content_bounds:
  depicts: [monster hunting and its animal gore at Monster Hunter level, village and camp life and food, bargaining and local politics, poaching and its trade, weather and wilderness danger, death of hunters and animals, rivalry and pride]
  excludes: [sexual content in detail, supernatural horror, war between peoples as a storyline]
  notes: "The wilds are indifferent, not evil. People are mostly decent and sometimes wrong; the village table is warm even when the news is not."

enabled_modules:
  numeric_level_xp: true
  flexible_item_entitlement: true
  mass_battle: false   # hunting parties are not armies; Beast-Tide defence is played as ordinary
                       # hunts, wall work and installations, never as mass battle

narrative_theme:
  initial: {tone: "earthy and food-warm: dango steam, canteen meals, Palico banter, smithy talk — against wild nature that is beautiful and does not care", style: "concrete and physical; tracks, weather, smells, gear and meals named plainly; monsters written as animals with weight and habit, never as villains"}
  current: {tone: "earthy and food-warm: dango steam, canteen meals, Palico banter, smithy talk — against wild nature that is beautiful and does not care", style: "concrete and physical; tracks, weather, smells, gear and meals named plainly; monsters written as animals with weight and habit, never as villains"}
```

## B. The situation

```yaml
premise: "A trained hunter under contract to the Lodge of Kagari village, in a wide basin where bamboo hills, ancient forest, storm plains, tar basins, cold lake-isles and a firepeak meet, takes ordinary work off the Hunters' Lodge counter while three separate ecological cycles collide in the surrounding country and are misread as one event."
season_ref: "the campaign runs about 2–3 years in five stages — see season_timeline in §11; work, reasons and people pull in stage order, and far-country work is mostly blocked or unposted before its stage"
question: "What does the hunter make of the basin's wrong season — and what do they become to the village, the Lodge, the Survey and the Reedfolk who share it — while the wilds go on being the wilds whether anyone understands them or not?"
storylines:
  convergence_main:
    kind: main
    line: "Three independent cycles (a Long Crossing of elder dragons from over the sea, the serpent elders' Beast-Tide breeding migration, and a dragonvein pulse driving Storm Flats weather and displacement) overlap in the basin and are read by nearly everyone as one event with one cause; there is no mastermind and no single cause."
    refs: [quests.main_convergence, quests.side_river_survey, quests.side_smoke_survey, quests.side_dragonfall_look, locked_case_truths.convergence, active_world_pressures.convergence_pressure, npcs.bruno_keller, npcs.selin_marrow, npcs.elder_tsuru, npcs.mother_sef]
  beast_tide_line:
    kind: side
    line: "The serpent elders' breeding migration is turning the basin's monsters toward the settled country again; the village readies its palisades and prays it is a small Tide, while the basin argues about what the signs mean."
    refs: [quests.side_beast_tide_support, active_world_pressures.beast_tide_cycle, locations.drowned_shrine, npcs.elder_tsuru, factions.village_council]
  standing_line:
    kind: side
    line: "The Lodge, the Survey and the village council each believe the basin's trouble is theirs to answer for; their quarrel over standing and closed grounds is real even when their facts agree, and the Lodge Warden holds the seams."
    refs: [active_world_pressures.standing_dispute, npcs.maren_ilves, npcs.hanae_okura, factions.hunters_lodge, factions.basin_survey, factions.village_council]
  poacher_line:
    kind: wrongdoer
    line: "The Ashen Net, a loose poaching ring, is working the chaos: taking displaced rare species while every authority watches the monsters instead of the roads; it exploited the basin's wrong season and caused none of it."
    refs: [quests.side_poacher_evidence, active_world_pressures.ashen_net_poaching, npcs.tomas_rhee, factions.ashen_net, locked_case_truths.convergence]
  village_life:
    kind: ordinary_life
    line: "Kagari runs on meals, letters, repairs, deliveries and small debts; the hunter's life there — partner, meals, neighbours, the people at the counter, and for a Sada their own family — is a life, not a staging area."
    refs: [quests.side_village_delivery, quests.side_track_and_report, npcs.mochi, npcs.old_tamon, npcs.yuna, npcs.mame, rights_obligations.lodge_contract]
```

### Quests

```yaml
quests:
  main_convergence:
    spine:
      question: "Three ecological cycles are colliding in the Kagari Basin and being misread as one event — what does the hunter do about the trouble that collision keeps bringing to the village's roads, walls and work, whether or not they ever learn what is really causing it?"
      stake_hooks:
        lodge_hunter: "their contract, their pay and their name in the basin ride on this work; the road job is the first line of their record here"
        basin_born: "the basin is their home country; whatever is driving monsters down is driving them toward people they know"
      pressure: "the three cycles run on their own seasons (active_world_pressures.convergence_pressure, beast_tide_cycle, inclemency_cycle); the Ashen Net works the confusion; the Lodge, Survey and council argue standing while the work piles up; none of it waits for the hunter"
      end: "the season of collision passes — the cycles move on, peak, or are weathered — and the village's record shows what the hunter did; the truth may be known, half-known, or never known, and the end is valid either way (M7)"
    hook: "Posted at the Lodge counter, in Hanae's hand: 'Supply carts hit twice on the village road. A Great Izuchi pack has learned the cart schedule. Clear the pack — carts must run.' Standard hunt terms, standard pay."
    quest_level: 4
    status: available
  side_beast_tide_support:
    spine:
      question: "When the Beast-Tide turns toward the settled country, will the palisade line below the Drowned Shrine hold — and who stood on it?"
      stake_hooks:
        lodge_hunter: "Beast-Tide service is the basin's oldest duty; a hunter who answers it is remembered in the village"
        basin_born: "the palisades guard the road home"
      pressure: "the Beast-Tide track at the Drowned Shrine (active_world_pressures.beast_tide_cycle) advances on its own season; the council musters wall crews as the signs grow"
      end: "a Beast-Tide wave is turned, endured, or breaks through — and the season's cycle moves on regardless"
    hook: "No posting yet. The village elder speaks of old signs at the Drowned Shrine, and crews are quietly checking the palisades."
    quest_level: 6
    status: blocked
    trigger: "the Beast-Tide track at the Drowned Shrine takes its first step (expected late in Year 1 or in Year 2), or Elder Tsuru posts the call for crews at the Lodge counter; the wave itself is a Year 3 matter"
  side_lost_researcher:
    spine:
      question: "A Basin Survey scholar is out on a long Storm Flats route and her due-back day is coming — will she walk in on her own feet, and if the Flats have held her, can a hunter reach her shelter, her notes, or her, in that order of worry?"
      stake_hooks:
        lodge_hunter: "meeting a due-back walker on the route is the kind of work the whole basin respects; a Flats job done calmly is remembered longer than a panic"
      pressure: "the inclemency cycle (active_world_pressures.inclemency_cycle) turns the Flats' weather on its own schedule; Ines left about Day -10 provisioned and drilled for the route, her stores and the route caches hold to about Day 18, and a Flats walker is not treated as lost before her due-back day passes — after it, every quiet day raises the price of the weather"
      end: "the scholar walks in on her own (furious at any fuss, notes complete), is met on the route and escorted in, or is found sheltering and brought in with her notes — if she walked out alone by the herd route she arrives weakened and intact about Day 20, never as a corpse the Lodge failed: she is a competent surveyor in a world of tough people, and the Flats hold her, they do not quickly kill her"
    hook: "No posting at Round 0: Ines Halden is out on her long Flats route, not due back until about Day 10, and the counter does not post a walker as lost before her day. When her day passes quiet, Hanae posts it in a steady hand: 'Survey scholar overdue on the Storm Flats route. Meet her, escort her, bring her notes in. Rescue terms if it comes to that — and the Flats-edge weather ride (side_flats_weather_check) is how a party learns that ground first.'"
    quest_level: 6
    status: blocked
    trigger: "about Day 10, when Ines Halden's due-back day passes with no word — or earlier if a rider or herder brings word she is sheltering hurt; the posting follows the season's stages (see season_timeline, §11), not the opening's panic"
  side_poacher_evidence:
    spine:
      question: "Someone is taking restricted monsters out of the basin dead and unrecorded — who is buying, who is carrying, and can a hunter put proof in the Warden's hands before the trade learns the basin's habits?"
      stake_hooks:
        lodge_hunter: "poaching is the one crime the whole basin agrees on; proof that holds is worth more than a carcass"
      pressure: "the Ashen Net's tally (active_world_pressures.ashen_net_poaching) fills on its own trade; the broker moves loads when the roads are busy and the wardens are watching monsters"
      end: "a load, a carrier, or the broker is put in the Warden's hands with proof — or the season's trade slips through and the Net learns to be quieter. A crew killed without proof is a fight won and the case lost: the Net cuts the loose end, the buyers stay invisible, and the trade resumes quieter (combat lens: winning the fight is not winning the situation)"
    hook: "No posting yet. The Warden has asked hunters, quietly, to report carcasses found skinned, de-scaled or missing parts no lawful hunter would leave."
    quest_level: 5
    status: blocked
    trigger: "a pattern of poached carcasses builds past what the Lodge can log away as scavenger work (expected late in Year 1, once the campaign's work has hunters on the Greenwall road regularly), or the PC finds Ashen Net sign in the field first"
  side_village_delivery:
    spine:
      question: "Can a working hunter keep the village's small promises — parts, medicine and a letter — across cold water to the Hailmere watch post, in the season when the lake ice is thinking about moving?"
      stake_hooks:
        lodge_hunter: "small work done right is how a new hunter becomes a trusted one; the watch post's crew eats and repairs by these deliveries"
      pressure: "Hailmere weather and the ice; the watch post's stores run down on their own days"
      end: "the delivery is made and the post's receipt signed, or it is lost and the village answers for it"
    hook: "No posting yet. When Year 1's river/lake stage opens, the counter posts a note with the smithy's mark, for the lake ferry (the lake country's introduction: an escort first, hunts there later): 'Parts crate, medicine box and post for the Hailmere watch. Needs a hunter escort — gulls are the least of that road. Posted escort terms, and the village's thanks.'"
    quest_level: 5
    status: blocked
    trigger: "posted during Year 1's river/lake stage, when the ferry schedule and the watch post's stores call for the escort — the lake country's introduction, in stage order (see season_timeline, §11)"
  side_track_and_report:
    spine:
      question: "What is actually moving on the village's near grounds this week — and can a new hunter learn to read it and report it straight, without turning sign into a hunt?"
      stake_hooks:
        lodge_hunter: "the counter's standing caution work: find the sign, read it, do NOT engage — the Lodge teaches a new hunter caution before courage, and pays for honest reports either way"
      pressure: "the season's displacements keep writing new sign on the near grounds (active_world_pressures.convergence_pressure); the board always carries a few of these, in every stage"
      end: "a report the counter can file and the Survey can use — or an honest 'nothing there' — delivered without a fight the hunter was told not to take"
    hook: "A standing line at the bottom of Hanae's board, renewed most weeks: 'Track-and-report, near grounds. Find the sign, read it, come home. No engagement — that is the job.' Small pay, first-year pay, and the Lodge means it."
    quest_level: 3
    status: available
  side_flats_weather_check:
    spine:
      question: "What is the Storm Flats' sky doing this week — and can a new hunter ride to its edge with the Sorane-keeper, read it honestly, and come back without needing to be fetched?"
      stake_hooks:
        lodge_hunter: "the Flats' small introduction, posted before any Flats job: Rin's edge ride is how the Lodge teaches that the weather there is the first monster"
      pressure: "the inclemency cycle (active_world_pressures.inclemency_cycle) is already turning the Flats' weather early; the ride goes to the edge and back in a day, in the window Rin chooses"
      end: "a weather reading the Lodge and the herders can plan by — and a hunter who has seen the Flats' edge before anyone asks them to cross it"
    hook: "Counter note in Rin's hand, posted in the first two weeks: 'Flats-edge weather check. Ride out with me, read the sky, ride home. Nobody crosses, nobody hunts. Green riders welcome — that is the point.'"
    quest_level: 4
    status: available
  side_river_survey:
    spine:
      question: "What is using the river grounds this season, and in which direction is it moving — the Survey's first charted answer, gathered under escort before anyone hunts off it?"
      stake_hooks:
        lodge_hunter: "escorting the Survey is how a hunter learns the river grounds and earns the scholars' trust in the same week"
      pressure: "Selin's season survey (npcs.selin_marrow) runs on its own schedule; the river grounds are stage-two country — after the home ground, before the wide basin"
      end: "a charted stretch of river ground, a scholar brought home safe, and a hunter who has seen the river country before its hunts are posted"
    hook: "No posting yet. About Day 12, when Selin's first survey block is ready, the counter posts: 'Survey escort, river grounds. Walk the scholar, watch her back, carry the instrument case. Survey terms.'"
    quest_level: 4
    status: blocked
    trigger: "about Day 12, when Selin Marrow posts the river-grounds survey escort — the river country's introduction, in the season's second stage (see season_timeline, §11)"
  side_smoke_survey:
    spine:
      question: "What exactly is scorching hunters' gear at the Smoke Basins — observed, measured and reported, before the Lodge posts a single hunt into the tar country?"
      stake_hooks:
        lodge_hunter: "a caution survey, not a hunt: the smith's fire-fittings are the reason the Basins open at all, and the first party in goes to look, not to kill"
      pressure: "the inclemency track at the Smoke Basins (active_world_pressures.inclemency_cycle) is heating the tar country on its own schedule; Kaito's fire-fittings stock is the Lodge's answer being built in the village"
      end: "a survey report the smith and the Warden can plan the hard-country stage from — or an honest 'the ground is not ready for us yet'"
    hook: "No posting yet. When the wide-basin stage opens in Year 2 and Kaito's fire-fittings stock is issued for it, the counter posts in his blunt hand: 'Smoke Basins caution survey. Fittings provided. Observe and report — no hunt, no heroics. The tar does not care how brave you are.'"
    quest_level: 6
    status: blocked
    trigger: "in Year 2, when the wide-basin stage opens and Kaito's fire-resistant fittings stock — built up at the forge over the campaign's first year — is issued for the survey: the Smoke Basins' introduction, as a caution survey before any hunt there (see season_timeline, §11)"
  side_dragonfall_look:
    spine:
      question: "What is making landfall at Dragonfall Coast in the season's late stage — seen with masters' eyes and reported truly, by a hunter who has earned the right to be standing on that shore at all?"
      stake_hooks:
        lodge_hunter: "the far shore is not posted work for a new hunter; a place on the crossing-watch is an honour the campaign itself has to argue for"
      pressure: "the convergence clock (active_world_pressures.convergence_pressure) runs the campaign; the crossing's landfall is a late-stage matter, and the masters' watch is pitched only when the elders' sign is on the cliffs"
      end: "the landfall witnessed and reported, the watch brought home — the coast keeps its elders either way, and nobody hunts them on a posting"
    hook: "No posting, no counter talk, nothing at Round 0. Late in the campaign, if the crossing-watch is pitched at all, the Warden speaks to hunters by name."
    quest_level: 14
    status: blocked
    trigger: "the convergence clock reaches its late stage (10 or more segments filled, expected late in Year 3): the masters pitch the crossing-watch at Dragonfall Coast and the Warden names who goes — the far elder ground opens only here, in the campaign's last stage (see season_timeline, §11)"
```

```yaml
rights_obligations:
  lodge_contract:
    type: contract
    parties: [pc, hunters_lodge]
    state: {terms: "the PC is a contract hunter of the Kagari Lodge for a season: lodging, canteen food and Palico keep included; contract wage 9,000 z a month, paid at each month's end; the PC owes the counter first call on their working days (posted quests before private work), honest reports, and lawful hunting only; either side may end the contract at a month's end with the wage settled", status: active, due: "Day 30, then each month's end, wage day"}
  hunters_licence:
    type: licence
    parties: [pc, hunters_lodge]
    state: {terms: "a licensed hunter's rights under the Lodge's Guild charter: take posted quests, hunt and carve lawful targets, sell lawful parts, carry weapons in the village; limits: no restricted species off-quest, no trade in restricted parts, poaching voids the licence", status: active}
  sorane_loan:
    type: loan
    parties: [pc, hunters_lodge]
    state: {terms: "Lodge-string Sorane tack and a field tent, drawn from the Lodge stores; the Sorane itself is the Lodge string's, fed and stabled by the Lodge; tack returned whole at contract's end or its cost (2,500 z) owed", status: open, due: "at the contract's end"}
  wage_due:
    type: owed
    parties: [hunters_lodge, pc]
    state: {terms: "first month's contract wage, 9,000 z, owed to the PC", status: open, due: "Day 30"}
  family_remittance:
    type: duty
    parties: [pc, yuna]
    state: {terms: "by the PC's own standing promise, a third of each month's contract wage goes home for the family house roof in Kagari, carried by hand or by the mill cart; the promise is theirs, nobody at the Lodge enforces it", status: open, due: "Day 30, then each wage day"}
active_commitments: [lodge_contract, hunters_licence, sorane_loan, wage_due, family_remittance]
```

## C. People

```yaml
npcs:
  mochi:
    name: Mochi
    job: Palico partner — support Palico, trained in healing and gathering, carries a small plunderang he is prouder of than he should be
    belongs: []
    gender: man
    character: "cheerful, brave past his size, food-driven, keeps a private ranking of every kitchen he has eaten in; speaks in the Felyne way and means every word of it"
    in_disorder: neither
    state: {position: kagari_village, plan: "hunt at the PC's side; learn the basin's gathering routes; save toward a new ladle for the canteen debt he imagines he owes", due: "routine: daily, at the PC's side"}
    drives: {wants: "to be a partner a hunter brags about, and to eat at every famous kitchen in the basin", fears: "being left in the village on a hunt day", loyalties: [the PC]}
    relationships:
      pc:
        tie: "registered Palico partner, two years together, since the PC's first solo work"
        attitude: "devoted, cheeky"
        credit: ["the PC carried him out of a flooded burrow on their first posting and never mentioned the mud since"]
        grievance: ["the PC once traded away the good dried fish without asking"]
        bond: {history: "paired when the PC was a new hunter and Mochi a kitchen kitten who kept sneaking into the Lodge yard; two years of shared carts, camps and one flooded burrow", means: "his hunter — the centre of his working life and most of his pride", habits: "cooks breakfast when the canteen allows it; calls the PC 'boss' in company and by name when worried; keeps the PC's whetstones in his own pack so they are never forgotten", wants: "that the PC trusts him with the dangerous jobs too, not only the gathering", unsaid: "he is afraid the basin's senior hunters will make him look like a village Palico, and he means to out-work the fear"}
    knowledge: {facts: {village_kitchens: "which cook is feuding with which, and why", gathering: "the safe gathering routes within a day of Kagari"}, channels: [palico_network, canteen_talk]}
    capability: {skills: {palico_support: T2, gathering: T2, cooking: T1}}
  old_tamon:
    name: Tamon "Old Tamon" Sada
    job: retired master hunter of Kagari; teaches at the Lodge yard when he pleases
    belongs: [hunters_lodge, village_council]
    gender: man
    character: "slow, dry, exact; says little and misses less; walks with a stick he does not need; has hunted this basin for sixty years"
    in_disorder: neither
    state: {position: kagari_village, plan: "watch the season's signs and finish his written account of the last Beast-Tide before his memory is argued with; quietly assess the Lodge's younger hunters for the council", due: "Day 40, his account goes to the council archive"}
    drives: {wants: "the basin's young hunters to learn its country before the country teaches them", fears: "another Beast-Tide read as badly as the first one he lived through", loyalties: [Kagari, his students]}
    relationships:
      pc:
        tie: "the PC's uncle and mentor: he taught the PC's main weapon and signed their first licence"
        attitude: "proud, sparing with praise"
        credit: ["the PC writes honest hunt reports, which Tamon rates above style"]
        grievance: []
        bond: {history: "took the PC from a smithy's apprentice who kept sneaking to the Lodge yard to a licensed hunter; was there the day the PC's first solo hunt nearly went wrong and said nothing about it afterward, which the PC understood", means: "proof that Kagari's own teaching still makes hunters", habits: "inspects the PC's weapon edge with two fingers and a grunt; leaves dried plums, never advice, on the PC's kit", wants: "that the PC asks him about the old Tide signs before deciding what the new ones mean", unsaid: "his knees are worse than he admits and this is likely his last season walking to the shrine; he has not decided whether to tell the PC"}
      yuna: {tie: "his niece; the PC's younger sister", attitude: "fond", credit: [], grievance: []}
    knowledge: {facts: {tide_signs: "the old signs of a Beast-Tide season from two Tides he lived through; he believes the current signs are real but smaller than feared — a belief, not a certainty", council_assessment: "he is assessing the Lodge's young hunters for the council and has told nobody in the village"}, channels: [village talk, hunter talk, his own field walks]}
    capability: {level: 11, skills: {weapon_mastery: T3, monster_lore: T3, tracking: T3}}
  yuna:
    name: Yuna Sada
    job: dango kitchen hand in Kagari; the PC's younger sister
    belongs: [village_council]
    gender: woman
    character: "quick, funny, practical; saving for the house roof and pretending not to count the PC's share"
    in_disorder: suffers
    state: {position: kagari_village, plan: "work the dango kitchen through the season; get the family roof fixed before the autumn rains; talk her mother out of selling the small field", due: "the autumn rains, about Day 105"}
    drives: {wants: "the roof fixed and the field kept; her sibling home for the Tide festival, alive", fears: "a letter that starts with an apology from the Lodge", loyalties: [family]}
    relationships:
      pc:
        tie: "younger sister"
        attitude: "close, teasing, worried underneath"
        credit: ["the PC's share of their hunt pay for the house has never once been late"]
        grievance: ["the PC took the basin contract's long hours without asking the family first"]
        bond: {history: "grew up in the same Kagari house; she packed the PC's first hunt bag and put dango in it instead of rations, and the joke has never been allowed to die", means: "the family's hunter — pride and worry in one person", habits: "sends word through whoever is walking past the Lodge; saves the PC the end skewer at festival time", wants: "the PC home for the festival with stories, not scars", unsaid: "the roof money is also quietly covering their mother's medicine; she has decided the PC does not need to know yet"}
      old_tamon: {tie: "her uncle", attitude: "respectful, fond", credit: [], grievance: []}
    knowledge: {facts: {village_mood: "the village is calmer than the Lodge thinks; households are repairing palisades as routine, not panic"}, channels: [village talk, kitchen talk]}
    capability: {skills: {cooking: T2}}
  hanae_okura:
    name: Hanae Okura
    job: handler of the quest counter at the Kagari Lodge — keeper of the posting board, the contracts book and the Sorane roster
    belongs: [hunters_lodge]
    gender: woman
    character: "bright, organised, immovable on contract terms; remembers every hunter's record and every cook's name; laughs at the counter and not behind it"
    in_disorder: suffers
    state: {position: kagari_village, plan: "keep the counter working: every posting from village, Lodge and Survey on one board, in one hand, fairly", due: "routine: the board, every morning", routines: {work_source: {pace: "new postings most mornings by the second bell, following the campaign's stages across its years (see season_timeline, §11): the board always carries small caution work — track-and-report (find the sign, read it, do NOT engage), pest control, gathering escorts, deliveries, lost gear — and each country's big work is posted only in its stage, never all at once; urgent postings (attacks in progress, a due-back day passed quiet) the moment a rider or scoutfly reaches her", kinds: [track-and-report caution jobs, pest control, gathering and delivery escorts, large-monster hunts (in their stages), survey escorts, rescues, investigations, Beast-Tide wall calls]}}}
    drives: {wants: "the counter to be the one place in the basin nobody can call bought", fears: "a patron quietly opening a private board and the Lodge's fairness dying politely", loyalties: [the counter, the hunters who use it]}
    relationships:
      pc: {tie: "their quest-counter handler", attitude: "welcoming, professional", credit: [], grievance: []}
      maren_ilves: {tie: "her Lodge Warden", attitude: "respectful; privately thinks Maren fights the standing quarrel with the wrong weapons", credit: [], grievance: []}
      elder_tsuru: {tie: "the village elder", attitude: "deferential in public, frank in private", credit: [], grievance: ["he posts council calls through her but tells the council she favours the Survey"]}
    knowledge: {facts: {postings: "every posting, taken and untaken, and who asked about each", board_politics: "the Survey has twice asked for its urgent postings to be marked priority; she refused both times and logged it"}, channels: [the counter, riders, scoutfly post, village talk]}
    capability: {skills: {administration: T3, monster_lore_books: T2}}
  kaito_ironhand:
    name: Kaito "Ironhand" Brennan
    job: master of the Kagari smithy — village-born, trained at the Lodge forge and in two ports he does not name fondly
    belongs: [hunters_lodge, village_council]
    gender: man
    character: "blunt, funny in a smith's way, honest about gear to the point of rudeness; will tell a hunter their armour is wrong for the Flats to their face"
    in_disorder: neither
    state: {position: kagari_village, plan: "keep the basin's gear repaired with one forge; train his apprentice to run the bellows alone; quietly build a stock of fire-resistant fittings, because he does not like the Smoke Basin reports", due: "Day 25, apprentice's first solo bellows week; his fire-fittings stock is built up over the following weeks and held at the forge, and the Lodge's first Smoke Basins caution survey (observe and report, no hunt — quests.side_smoke_survey) is posted off the back of it when the wide-basin stage opens in Year 2"}
    drives: {wants: "gear that comes back with its hunter; a forge the whole basin trusts", fears: "a hunter dying of a repair he rushed", loyalties: [the forge, working hunters]}
    relationships:
      pc: {tie: "his former apprentice, before the Lodge yard took them", attitude: "gruffly fond", credit: [], grievance: []}
      maren_ilves: {tie: "his Lodge Warden", attitude: "respectful", credit: ["she defends his parts budget to the council"], grievance: ["she requisitioned his apprentice for wall work twice"]}
    knowledge: {facts: {parts_trade: "he can tell a lawfully carved part from a poached one by the cuts, most of the time; three times this season strangers tried to sell him parts with the wrong cuts, and he refused and noted their faces", basin_signs: "hunters coming back from the Smoke Basins are scorching gear in a pattern he associates with an agitated fire species, not carelessness"}, channels: [the forge, hunters, parts traders]}
    capability: {skills: {smithing: T3, monster_parts_lore: T3}}
  maren_ilves:
    name: Maren Ilves
    job: Lodge Warden of Kagari — head of the Hunters' Lodge, a former field hunter who still walks the palisade at night herself
    belongs: [hunters_lodge]
    gender: woman
    character: "level, tired, fair in the open and stubborn in letters; answers to the council on village matters and the Guild on hunting matters and is squeezed by both"
    in_disorder: suffers
    state: {position: kagari_village, plan: "hold the Lodge and the village together through the season: answer the council, the Survey and the Guild's distant letters without giving any of them the basin; get the poaching reports turned into something she can act on", due: "Day 360, the annual council review (end of Year 1)"}
    drives: {wants: "the Lodge to still be trusted next year — by the village, the hunters and the Reedfolk alike", fears: "the basin's trust dying of the standing quarrel before any monster gets the chance", loyalties: [the Lodge, the village, the working hunters]}
    relationships:
      pc: {tie: "their Lodge Warden", attitude: "measuring, fair", credit: [], grievance: []}
      hanae_okura: {tie: "her counter handler", attitude: "relies on her completely and says so rarely", credit: ["the counter has never once favoured a patron on Hanae's watch"], grievance: []}
      selin_marrow: {tie: "the Survey's scholar in the village", attitude: "protective of her work, impatient with her reports' length", credit: [], grievance: []}
      tomas_rhee: {tie: "a parts trader she has met twice at market", attitude: "polite, watchful", credit: [], grievance: [], believes_identity: "she believes Rhee is a legitimate small trader with loose suppliers; she does not know he brokers for the Ashen Net"}
    knowledge: {facts: {poaching_reports: "four reports this season of carcasses found missing parts; no proof yet that connects them", review: "the annual council review at the end of Year 1 will judge the Lodge on order kept and work done, not on anyone's theory of the basin's wrong season"}, channels: [Lodge reports, council letters, warden patrols]}
    capability: {level: 9, skills: {long_sword: T2, administration: T2, monster_lore: T2}}
  mame:
    name: Mame
    job: head cook of the Lodge canteen — a Palico chef of village training
    belongs: []
    gender: woman
    character: "commanding in her kitchen, generous outside it; believes a hunt is won at breakfast; keeps the village's real news, which is who is eating and who is not"
    in_disorder: neither
    state: {position: kagari_village, plan: "feed the Lodge and half the village from one kitchen; win the informal contest with the dango kitchen that nobody else knows is happening", due: "routine: the kitchen, every day", routines: {work_source: {pace: "she hears of small work — deliveries, lost gear, a cook or carrier needed — most days in every stage of the season, and passes it to whoever is eating; the kitchen's own work grows as the stages turn (survey parties to feed, wall crews at the late Tide); kinds: [village errands, deliveries, small lost-and-found]"}}}
    drives: {wants: "no hunter of hers hunting hungry; her kitchen's name spoken well at the festival", fears: "supply carts stopping — a village eats its morale first", loyalties: [her kitchen, the village]}
    relationships:
      mochi: {tie: "his kitchen hero and occasional taskmaster", attitude: "fond, exacting", credit: ["he peels without being asked"], grievance: ["he seasons before tasting"]}
      pc: {tie: "their canteen cook", attitude: "warm", credit: [], grievance: []}
    knowledge: {facts: {village_morale: "who is frightened, who is feuding, who is about to quit — read off the tables before anyone says it"}, channels: [canteen talk, supply carts]}
    capability: {skills: {cooking: T3}}
  selin_marrow:
    name: Dr Selin Marrow
    job: Basin Survey ecologist lodged at Kagari — surveyor of the basin's monster movements
    belongs: [basin_survey]
    gender: woman
    character: "precise, curious, stubborn about evidence; writes too much and knows it; happier in the field than at any table"
    in_disorder: neither
    state: {position: kagari_village, plan: "complete the season's movement survey: track which species are where, against the Survey's twenty years of basin records; present findings at the annual council review at the end of Year 1", due: "Day 360, the annual council review (end of Year 1)", if_blocked: "if the council will not fund the survey's second half, she finishes it on her own time and the records go back to the Survey incomplete"}
    drives: {wants: "a true map of what the basin's monsters are doing — the whole pattern, not a patron's piece of it", fears: "her survey being used as ammunition in the standing quarrel and the work itself forgotten", loyalties: [the work, the Survey's records]}
    relationships:
      maren_ilves: {tie: "her host Warden", attitude: "grateful, occasionally exasperated", credit: ["Maren reads her reports to the end, which nobody else does"], grievance: []}
      bruno_keller: {tie: "a hunter whose field reports she uses", attitude: "respectful of his eyes, dismissive of his theory", credit: ["his track sketches are the best she gets from any hunter"], grievance: ["he has started writing his 'one beast' conclusion into his reports as if it were observation"]}
      ines_halden: {tie: "her Survey colleague and Flats route partner, out on the long Flats route since about Day -10, due back about Day 10", attitude: "easy while the route runs to its schedule — Flats walkers come in late as a matter of course; the worry, and the guilt about the funding argument that sent the route out short-handed, only start if Day 10 passes quiet", credit: [], grievance: []}
      mother_sef: {tie: "a Reedfolk elder she has met twice, through herder interpreters", attitude: "reverent, frustrated", credit: [], grievance: ["the Reedfolk will not tell her what their old weather-knowledge says about the dragonvein, and she believes it could settle questions she cannot"]}
    knowledge: {facts: {survey_partial: "her survey so far shows species arriving from three different directions in the same weeks, on three different schedules — she has the data for the truth and has not yet put it together; she currently believes it is one displacement with three fronts", survey_records: "the Survey's basin records: the Long Crossing of elder dragons over the sea runs in long cycles, and this is a crossing decade by the old counts"}, channels: [Survey records, hunter field reports, her own surveys]}
    capability: {level: 6, skills: {ecology: T3, tracking: T2, field_survey: T3}}
  ines_halden:
    name: Ines Halden
    job: Basin Survey scholar — field surveyor on the Storm Flats movement route; out on a long route since about Day -10, due back about Day 10 (quests.side_lost_researcher)
    belongs: [basin_survey]
    gender: woman
    character: "methodical, dry-humoured, stubborn about shelter discipline; the Survey's best Flats walker; writes her notes as if someone will have to live by them, because someone may"
    in_disorder: suffers
    state: {position: storm_flats, plan: "walk her long movement route cache to cache, surveying as she goes; shelter at the route's stone caches when the weather says so and walk on when it lifts — she is a surveyor on a schedule, not a casualty: if the return leg breaks she rations, hangs the survey balloon's flare cloth at dawn, and holds her dignity and her notes in that order", due: "due back at the village about Day 10; her carried provisions and the route caches hold to about Day 18", if_blocked: "if she has not walked in by about Day 20, she will have cached her field notes weighted under a route marker, marked it the Survey way, and taken the Reedfolk herd route out on foot — arriving furious, weakened and intact, with the notes' location in her head"}
    drives: {wants: "to finish the route and be read — her notes and her dignity in that order; actually the notes first, she would say", fears: "her survey season's Flats record dying with her in a sandtide nobody witnessed", loyalties: [the Survey's records, her route partner Selin's good opinion]}
    relationships:
      selin_marrow: {tie: "her Survey colleague and route partner; Selin holds the village end of her route", attitude: "respectful, teasing in letters", credit: ["Selin argued the Survey into funding the Flats route at all"], grievance: []}
      rin_sorrel: {tie: "the Reedfolk Sorane-keeper, whose crossing schedule she was following", attitude: "grateful, careful", credit: ["Rin's schedule has never put her wrong on the Flats"], grievance: []}
    knowledge: {facts: {flats_notes: "her field notes are the season's best day-by-day record of Flats species movement and storm timing — she knows what she has seen and has drawn no conclusion from it yet", cache_discipline: "the stone cache, its water jar and the route markers are Survey standard; any Survey hunter-surveyor would read her signs"}, channels: [Survey route discipline, her own observation]}
    capability: {level: 4, skills: {field_survey: T2, fieldcraft: T2, ecology: T2}}
  elder_tsuru:
    name: Elder Tsuru
    job: elder of Kagari village — a Wyverian who has led the village council through two Beast-Tides
    belongs: [village_council]
    gender: woman
    character: "serene, ceremonious, immovable underneath; speaks of the Beast-Tide the way sailors speak of a tide they respect; older than she will ever confirm"
    in_disorder: neither
    state: {position: kagari_village, plan: "watch the Tide signs for the village; when she judges the season real, post the call for wall crews through Hanae's counter; keep the village's rights — road, palisades, shrine — intact against every patron's convenience", due: "when the Beast-Tide track first steps at the Drowned Shrine (her judgement call; the first step is expected late in Year 1 or in Year 2, and the wall call itself is a Year 3 matter)"}
    drives: {wants: "Kagari ready before it needs to be; the basin to remember the village was hunting this country before the Lodge had a charter", fears: "a Tide season caught unprepared because the patrons were arguing about whose it was", loyalties: [Kagari]}
    relationships:
      hanae_okura: {tie: "the counter handler, a village woman", attitude: "warm, proud of her", credit: [], grievance: []}
      old_tamon: {tie: "an old acquaintance; Tamon was her hunter once", attitude: "old respect", credit: ["Tamon's last-Tide account, which Tsuru trusts over the Survey's charts"], grievance: []}
      maren_ilves: {tie: "the Lodge Warden", attitude: "correct, watchful", credit: [], grievance: ["she believes the Survey's people privately think the Beast-Tide is a village superstition, and she is waiting to hear one say it"]}
    knowledge: {facts: {tide_cycle: "the village's records of Beast-Tide cycles: the serpent elders' breeding migration turns the basin's monsters ahead of it; the signs at the Drowned Shrine this season match the early pattern of two past Tides", village_readiness: "the palisades are being repaired as routine; the village is not panicking and resents being described as panicking"}, channels: [village letters, shrine observers, her own walks]}
    capability: {skills: {monster_lore: T3, diplomacy: T2}}
  rin_sorrel:
    name: Rin Sorrel
    job: Reedfolk Sorane-keeper — keeper of the Lodge string by her people's agreement, and the basin's most trusted weather judge
    belongs: [reedfolk]
    gender: woman
    character: "easy, weather-wise, funny about everything except storms; treats Sorane as colleagues; keeps the Lodge's promises to the Flats peoples personally"
    in_disorder: neither
    state: {position: kagari_village, plan: "keep the Lodge's Sorane string sound and its riders honest; prepare the Flats crossing schedule before the storm season peaks", due: "Day 370, the Flats crossing schedule goes to the Reedfolk camps (Year 2)"}
    drives: {wants: "the village and the Lodge to be good guests in the Flats — invited back, not merely tolerated", fears: "a village hunter getting a Sorane or a herder killed by weather arrogance", loyalties: [the Reedfolk, the Sorane]}
    relationships:
      pc: {tie: "the keeper who issued their Sorane tack", attitude: "friendly, assessing", credit: [], grievance: []}
      mother_sef: {tie: "her people's elder, her grandmother's sister", attitude: "respectful; she asks less than Selin does and is told more", credit: ["Sef corrected her crossing schedule last season and saved a caravan"], grievance: []}
    knowledge: {facts: {storm_signs: "the Flats signs her riders trust: this season's storms are early and the sandtides are running off-pattern; the Reedfolk are moving their herds on a bad-year schedule", sorane_string: "which mounts are sound, which riders are green, and which crossing routes flood first"}, channels: [Reedfolk riders, Flats camps, Lodge talk]}
    capability: {level: 7, skills: {sorane_riding: T3, weather_craft: T2, hunting_horn: T1}}
  mother_sef:
    name: Mother Sef
    job: elder of the Reedfolk — the Old Listener of the Storm Flats, who comes to Kagari when her people choose to be represented, which is not often
    belongs: [reedfolk]
    gender: woman
    character: "still, precise, courteous in a way that ends conversations she does not want; knows more about the Flats' deep places and old weather than anyone living and shares it on her people's terms only"
    in_disorder: neither
    state: {position: storm_flats, plan: "watch what the dragonvein does this season from the Reedfolk camps; come to Kagari only when she chooses; keep the village and the Survey out of the places that must stay shut; decide, with the other Reedfolk elders, what the settled people may be told and when", due: "Day 730, the Reedfolk elders' next council (the hard-country stage opens, Year 3)"}
    drives: {wants: "the shut places kept shut and the land's balances left to mend; the settled people gone from the deep Flats eventually, unharmed and wiser if possible", fears: "energy-hungry things — monsters or people — learning the vein's pattern from the Survey's charts", loyalties: [the Reedfolk, the shut places]}
    relationships:
      rin_sorrel: {tie: "her grand-niece, the Lodge's Sorane-keeper", attitude: "measured approval", credit: ["Rin asks permission and keeps promises"], grievance: []}
      selin_marrow: {tie: "the Survey scholar", attitude: "polite distance", credit: [], grievance: ["Selin wants the Reedfolk's knowledge opened as if knowledge were owed to whoever asks"]}
      bruno_keller: {tie: "a hunter she has refused to guide", attitude: "cool", credit: [], grievance: ["he came asking after 'the one beast' by description, wanting a Reedfolk elder to confirm his theory; she sent him away with directions to water instead"]}
    knowledge: {facts: {dragonvein: "the Reedfolk's understanding: the basin's dragonvein runs in long pulses; in a pulse year the weather worsens, the vein's energy leaks, and energy-drinking monsters grow agitated and wander — this is a pulse year, and it is nobody's doing", chainwyrm_pattern: "she has seen the white chain-bearing wyvern's kind before, in her people's oldest accounts: they drink the vein's energy and drag ecosystems behind them"}, channels: [Reedfolk councils, the land itself, chosen outsiders]}
    capability: {skills: {flats_lore: T4, monster_lore: T3}}
  tomas_rhee:
    name: "Tomas 'Pale' Rhee"
    job: parts trader at the frontier markets; broker for the Ashen Net (he would say he only moves crates)
    belongs: [ashen_net]
    gender: man
    character: "smooth, funny, generous with drinks and credit; genuinely likes hunters and genuinely sells what poachers kill; keeps his books in his head and his conscience compartmentalised"
    in_disorder: thrives
    state: {position: "the roads and markets beyond the basin", plan: "broker the season's displaced-species parts while the basin watches the monsters: buy from three poacher crews, sell through two legitimate traders in the river port, keep his name off every crate", due: "Day 450, the big load moves, when the road and river traffic is busiest (Year 2)", if_blocked: "if a crew is taken or a load seized, he cuts that crew loose, pays the survivors' silence from his reserve, and moves the rest by river instead of road"}
    drives: {wants: "one good season to clear his debts to the river-port merchants and buy the shop he has wanted since he was a carter", fears: "the Net's organiser — whom he has never met and knows only as instructions and prices — deciding he is a loose end", loyalties: [himself, his crews' pay]}
    relationships:
      maren_ilves: {tie: "the Kagari Warden, met at market", attitude: "respectful, careful", credit: [], grievance: []}
      kaito_ironhand: {tie: "the Kagari smith, who refused his parts", attitude: "wry respect", credit: [], grievance: ["Kaito refused parts with the wrong cuts in front of other traders; it cost Rhee face and a buyer"]}
    knowledge: {facts: {net_shape: "he knows his three crews, his two buyers, prices and routes; he does NOT know who organises the Net above him, how many other brokers there are, or anything about the basin's cycles — to him the wrong season is simply a good season", crews: "crew leads' names and their usual grounds: the Greenwall road, the Smoke Basin fringe, the river landings"}, channels: [market talk, his crews, port merchants]}
    capability: {level: 5, skills: {trade: T2, sword_and_shield: T1}}
  bruno_keller:
    name: Bruno Keller
    job: hunter under Lodge contract at Kagari — a Survey-seasoned great sword hunter, one season senior to the PC
    belongs: [hunters_lodge, basin_survey]
    gender: man
    character: "big, warm, brave, generous with help and drink; a superb tracker and a stubborn theorist; once he has a story about a thing he fits the country to it"
    in_disorder: neither
    state: {position: kagari_village, plan: "prove his theory: that one unknown beast — he calls it the Pale Wyrm — is driving every displaced monster ahead of it; he is building a case of tracks and sightings and means to ask the Lodge for a special hunt when his case is thick enough", due: "Day 420, he lays his case before Warden Ilves and the counter (Year 2)", if_blocked: "if the counter refuses his special hunt, he goes looking alone on his own days, on the Hailmere side where his biggest tracks were"}
    drives: {wants: "to be the hunter who named the basin's wrong season — a discovery with his name on it", fears: "being ordinary: a career of other people's monsters", loyalties: [his name, his hunting partners of the day]}
    relationships:
      pc: {tie: "a fellow contract hunter, one season senior", attitude: "friendly, patronising in the warm way of seniors", credit: [], grievance: []}
      selin_marrow: {tie: "the scholar whose survey uses his reports", attitude: "respectful, frustrated", credit: [], grievance: ["she keeps returning his reports with the conclusions struck out and only the observations kept"]}
      mother_sef: {tie: "a Reedfolk elder who refused him", attitude: "sore respect", credit: [], grievance: ["she would not confirm his beast and gave him directions to water"]}
    knowledge: {facts: {his_tracks: "his track evidence is real: large unknown tracks on the Hailmere side, displaced herds on the Flats, agitated monsters at the Smoke Basins — each genuinely observed; his conclusion that one beast made all of them is wrong: the tracks are three different species' signs from three different cycles, read as one", pale_wyrm: "the 'Pale Wyrm' does not exist; the white shape two hunters reported at distance was an energy-drinking wyvern of the Flats kind, doing its own business"}, channels: [his own field work, hunter talk, Selin's survey returns]}
    capability: {level: 8, skills: {great_sword: T3, tracking: T3, monster_lore: T2}}

factions:
  hunters_lodge:
    name: The Hunters' Lodge of Kagari
    role: "the basin's hunters' association under Guild charter: licenses, the quest counter, rewards, the Sorane string, poaching enforcement"
    in_disorder: suffers
    state: {position: kagari_village, plan: "run the season's hunting fairly under three patrons' eyes; keep the counter, the string and the wall crews funded", due: "Day 360, the annual council review (end of Year 1)"}
    drives: {wants: "to be trusted by village, hunters and Reedfolk alike", fears: "becoming one patron's instrument", values: [fair dealing, the licence's worth]}
    relationships:
      village_council: {tie: "the Lodge holds its charter in the village's country and answers to the council on village matters", attitude: "respectful, strained", credit: [], grievance: ["the council thinks the Lodge answers the Survey's letters faster than the village's"]}
      basin_survey: {tie: "guests the Lodge houses and escorts", attitude: "cooperative, watchful", credit: [], grievance: ["Survey scholars keep requesting escorts as if hunters were porters"]}
      reedfolk: {tie: "the Flats' people, whose leave the Lodge's riders need", attitude: "careful respect", credit: ["Reedfolk weather warnings have never once been wrong"], grievance: []}
    knowledge: {facts: {}, channels: [counter reports, warden patrols, Guild letters]}
    capability: {hunters: "a dozen contract and village hunters, two of them master-class; wall crews from the village militia on call"}
  village_council:
    name: The Village Council of Kagari
    role: "the village's government: elder, smithy, mill, ferry and farm households; the palisades, the road, the shrine"
    in_disorder: suffers
    state: {position: kagari_village, plan: "keep the village fed, the palisades sound and the road open through a wrong season; hold the Lodge and the Survey to their agreements", due: "Day 360, the annual review it has called (end of Year 1)"}
    drives: {wants: "the village safe and self-governing; the basin's troubles answered without the village becoming anyone's camp", fears: "a Tide season met with the patrons still arguing", values: [the village first, promises kept]}
    relationships:
      hunters_lodge: {tie: "its chartered hunters", attitude: "proud, proprietorial", credit: ["the Lodge's hunters held the east palisade in the last Tide"], grievance: ["the Lodge spends village road-tolls on Survey escorts"]}
      basin_survey: {tie: "lodged guests", attitude: "polite, cooling", credit: [], grievance: ["the Survey's last report described the Beast-Tide as 'a village tradition' — in writing"]}
      reedfolk: {tie: "old neighbours across the Flats road", attitude: "old respect, old friction over grazing and water", credit: ["Reedfolk herds warned the village before the last Tide turned"], grievance: []}
    knowledge: {facts: {tide_records: "the village's Tide records, kept at the shrine, going back six Tides"}, channels: [council households, shrine observers, ferry and mill talk]}
    capability: {militia: "village wall crews and palisade teams; no standing force"}
  basin_survey:
    name: The Basin Survey
    role: "a small chartered expedition of scholars and hunter-surveyors charting the basin's ecology: species, dragonvein, weather"
    in_disorder: neither
    state: {position: kagari_village, plan: "finish the season's movement survey and the basin charts; secure funding for a second year", due: "Day 360, findings due at the annual council review (end of Year 1)"}
    drives: {wants: "the basin understood and recorded — a true map of its monsters, veins and weather", fears: "being sent home with the work half-done and the basin unread", values: [evidence, the long record]}
    relationships:
      hunters_lodge: {tie: "its host and escort", attitude: "grateful, occasionally oblivious", credit: [], grievance: ["escorts are rationed as if knowledge were a luxury"]}
      village_council: {tie: "its licensor in the village", attitude: "careful since the 'tradition' report", credit: [], grievance: []}
      reedfolk: {tie: "the people whose knowledge it most wants", attitude: "eager, rebuffed", credit: [], grievance: ["the Reedfolk answer its questions about the Flats and none about the vein"]}
    knowledge: {facts: {long_records: "twenty years of basin observation: species lists, crossing counts, weather tallies — the best paper record in the basin, and incomplete on the vein"}, channels: [its own surveys, hunter reports, the archive it keeps at the Lodge]}
    capability: {scholars: "four scholars and two hunter-surveyors; balloons, instruments, and no authority"}
  reedfolk:
    name: The Reedfolk of the Storm Flats
    role: "the basin's nomad people: Sorane-herders, weather-readers, keepers of the Flats' shut places"
    in_disorder: neither
    state: {position: storm_flats, plan: "move the herds on a bad-year schedule; keep the settled people out of the shut places; decide what the village may be told about the vein", due: "Day 730, the elders' council (the hard-country stage opens, Year 3)"}
    drives: {wants: "the Flats left in balance; their herds, routes and shut places respected", fears: "the vein's pattern charted by people who will sell it", values: [the land's terms, promises kept]}
    relationships:
      hunters_lodge: {tie: "the village's hunters, who ride Reedfolk-bred Sorane", attitude: "measured; Rin Sorrel is their chosen face to the Lodge", credit: ["the Lodge pays its herder debts in full and on time"], grievance: []}
      village_council: {tie: "old neighbours", attitude: "old respect, old friction", credit: [], grievance: ["village grazing fences creep a little further onto the Flats most years"]}
      basin_survey: {tie: "question-askers", attitude: "polite refusal", credit: [], grievance: ["the Survey charts what it is told not to chart, a little, each season"]}
    knowledge: {facts: {vein_lore: "generations of vein and weather knowledge, held orally by the elders; the deepest record of the basin that exists, and the least written"}, channels: [herder riders, camp councils]}
    capability: {riders: "the basin's best riders and weather judges; no interest in anyone's war"}
  ashen_net:
    name: The Ashen Net
    role: "a loose poaching ring: independent crews, brokers like Tomas Rhee, port buyers, and an organiser none of the basin's members has met"
    in_disorder: thrives
    state: {position: "the roads, landings and market towns beyond the basin", plan: "work the wrong season hard: displaced rare species are out of their country, the wardens are watching monsters, and prices at the port are up; move the big load in Year 2, when the traffic covers it", due: "Day 450, the big load (Year 2)"}
    drives: {wants: "profit from the chaos before it settles", fears: "a broker or crew lead taken alive and talking", values: [money, loose ends cut]}
    relationships:
      hunters_lodge: {tie: "the law it avoids", attitude: "contemptuous, careful", credit: [], grievance: []}
    knowledge: {facts: {own_shape: "no member knows the whole ring: crews know their broker, brokers know their buyers, the organiser knows everyone and is known to no one in the basin"}, channels: [brokers, market talk, port buyers]}
    capability: {crews: "three small crews working the basin this season, each a handful of armed poachers with carts and false papers"}
```

## D. Forces and secrets

```yaml
active_world_pressures:
  convergence_pressure:
    name: "The basin's wrong season — three cycles colliding"
    origin: "three independent ecological cycles (a Long Crossing, a Beast-Tide breeding migration, a dragonvein pulse) overlapping in one basin in one season; nobody caused it and nobody is steering it"
    state: {filled_note: "the master tally of the season; each cycle also runs on its own pressure below"}
    actors: [selin_marrow, bruno_keller, elder_tsuru, mother_sef, maren_ilves]
    trajectory: "displaced species keep arriving from three directions on three schedules; incidents rise through the season until the cycles peak and move on; the basin's argument about a single cause grows louder than the evidence for any of it"
    clock: {segments: 12, filled: 0, pace: "every 90 days while all three cycles run", due: "Day 90", on_fill: "when the clock fills, at the end of Year 3, the season of collision ends: the crossings move on, the Tide turns back, the vein settles — the basin returns to its ordinary dangers with whatever the season cost and whoever it made", stages: {early: 4, late: 10}, signs: {early: "species out of their country on every road; the counter's board filling with work that does not match the season", late: "apex predators in settled country, elders' weather over the basin, the village sleeping in shifts"}}
    discovered_information: {}
  beast_tide_cycle:
    name: "The Beast-Tide — the serpent elders' breeding migration"
    origin: "Nushiro and Kazehime, the basin's serpent elders, are on their generation-turn breeding migration; the basin's monsters move ahead of them as they have in every Tide on record"
    state: {season_window: "the Tide builds across the campaign's years, in steps per season: the first step is expected late in Year 1 or in Year 2, further steps follow season by season as the migration approaches, and the wave itself is a Year 3 matter — signs are not a countdown, and the village lives whole seasons under them"}
    actors: [elder_tsuru, old_tamon, maren_ilves, village_council]
    trajectory: "signs build slowly at the Drowned Shrine and the bamboo hills across the season; late, waves of driven monsters reach the palisades; the elders pass, mate, and the Tide turns back — the village ready or not"
    track:
      drowned_shrine:
        layer: surface
        direction: destabilising
        pace: "every 35 days while the migration approaches"
        due: "Day 480"
        on_step: {-1: "driven monsters crowd the shrine hills; the shrine observers come down and do not go back up", -2: "the first wave tests the palisade line below the shrine; wall crews muster in earnest", -3: "a full Beast-Tide wave: the palisades hold or break, and the basin's season is decided in a night"}
    discovered_information: {}
  standing_dispute:
    name: "The standing quarrel — Lodge, Survey and council"
    origin: "three patrons sharing one basin and one trouble: the council's village, the Lodge's charter, the Survey's charts; each believes the season is theirs to answer for"
    state: {}
    actors: [maren_ilves, elder_tsuru, selin_marrow, hanae_okura]
    trajectory: "letters sharpen; escort and closure requests multiply; at the annual council review at the end of Year 1 someone will try to settle the basin's standing on paper, whatever the monsters are doing"
    clock: {segments: 6, filled: 0, pace: "every 60 days while the campaign's work stays heavy", due: "Day 60", on_fill: "at the annual council review at the end of Year 1 the quarrel breaks into the open at the review or a refusal: one patron acts alone — grounds closed without the Lodge, a Survey expedition unescorted, or the council recalling the Lodge's road tolls — and the basin's work gets harder for everyone", stages: {early: 2, late: 4}, signs: {early: "postings argued over at the counter; escorts refused on paper grounds", late: "patrons' men taking separate roads to the same trouble; hunters asked in kitchens whose side they are on"}}
    discovered_information: {}
  ashen_net_poaching:
    name: "The Ashen Net's season"
    origin: "displaced rare species, busy wardens and high port prices: the poaching ring's best season in years, none of it of their making"
    state: {}
    actors: [tomas_rhee, ashen_net, maren_ilves, kaito_ironhand]
    trajectory: "crews take what the chaos moves past them; loads gather at the landings across the season; the big load moves in Year 2 unless the trade is broken first"
    clock: {segments: 8, filled: 0, pace: "every 60 days while displaced species are moving and the wardens are busy", due: "Day 30", on_fill: "in Year 2 the big load leaves the basin by river: the Net is paid, the port buyers are stocked, and the ring goes quiet and richer until the next bad season", stages: {early: 3, late: 6}, signs: {early: "carcasses missing parts on side roads; strangers at market asking smiths careless questions", late: "a whole species gone quiet in one valley; false-papered carts on the village road at cart-change hours"}}
    discovered_information: {}
  inclemency_cycle:
    name: "The dragonvein pulse — Storm Flats weather and displacement"
    origin: "the basin's dragonvein is in a pulse year: its energy leaks, the Flats' weather worsens and turns early, and energy-drinking and weather-sensitive species are displaced across the open grounds"
    state: {season_window: "the pulse builds across the campaign's years, in steps per season: early steps turn the Flats' weather in Year 1, and the peak step is a late-campaign matter, in the final year with the storm season's height"}
    actors: [mother_sef, rin_sorrel, selin_marrow]
    trajectory: "storms come earlier and harder; sandtides run off-pattern; Flats species crowd toward the basin's settled edge; the pulse peaks late, with the storm season's height, and settles on its own geology"
    track:
      storm_flats:
        layer: surface
        direction: destabilising
        pace: "every 35 days while the vein pulses"
        due: "Day 270"
        on_step: {-1: "storms arrive a watch early and sandtides cut the marked crossings; herders move on the bad-year schedule", -2: "inclemency weather — lightning grounds and whiteout sand — closes the Flats to all but Reedfolk-guided parties", -3: "the pulse peaks: a great storm remakes the Flats' water and routes, and displaced species pour off the open ground in every direction"}
      smoke_basins:
        layer: surface
        direction: destabilising
        pace: "every 35 days while the vein pulses"
        due: "Day 361"
        on_step: {-2: "the tar seeps bubble harder and fire species grow bold around the basins", -3: "an agitated fire species claims the basin road through the seeps and holds it against ordinary traffic"}
    discovered_information: {}
```

```yaml
season_timeline:
  calendar: "a year is 360 days, twelve 30-day months: Year 1 = Day 0–360 · Year 2 = Day 361–720 · Year 3 = Day 721–1080"
  span: "the campaign runs about 2–3 YEARS in five stages — Year 1 on the home ground and the river/lake country, Year 2 across the wide basin, Year 3 in the hard country, with the far elder ground opening only late in Year 3. There is no closed season (see law_and_social_structure): the Lodge's contracts renew season by season, the basin's ordinary dangers and ordinary work continue year-round, and a hunting life of years is the ordinary shape of the life. Later years are generated from the world's own state at each year's end, in the same stage order: small work and introductions first, big work earned"
  rule: "the stages are the WORLD's schedule — actor dues, work flow, and what the counter posts — never a sequence of scenes the PC must walk through. The PC may travel anywhere the roads allow, but work, reasons and people pull in stage order: far-country work is mostly blocked or unposted before its stage, each land is introduced by small work before its big work, and the counter always carries a few small caution jobs (track-and-report, pest control, deliveries, lost gear) in every stage. Nothing in a stage is an emergency unless its own record says so."
  stages:
    stage_1_home_ground:
      days: "Year 1 — the opening weeks"
      country: "Kagari village, the bamboo hills and Drowned Shrine, the Greenwall edge"
      opens: "the MAIN road job (Great Izuchi pack); the counter's caution works — track-and-report (find the sign, read it, do NOT engage), pest control, gathering escorts; the supply-cart escort (cart due Day 2); the Flats-edge weather-check ride with Rin (quests.side_flats_weather_check) — the Flats are SEEN in this stage, not crossed"
      reasons: "work, food, family, the counter's board — a new hunter learning the near grounds and the basin's people; no emergencies point elsewhere"
    stage_2_river_and_lake:
      days: "Year 1 — the rest of the year, after the opening weeks"
      country: "the river grounds; the Hailmere Isles"
      opens: "the Hailmere delivery (quests.side_village_delivery) as the lake country's introduction — an escort first, hunts there later; Selin's river survey escort (quests.side_river_survey, about Day 12); Ines Halden's due-back day (about Day 10) — if it passes quiet, the Flats route job (quests.side_lost_researcher) posts, in stage order and without panic; the poacher pattern becomes undeniable late in Year 1 (quests.side_poacher_evidence opens); the annual council review at the end of Year 1, with the Survey's findings — and if the council funds it, the Survey's second year"
      reasons: "the ferry schedule, the Survey's first survey block, a walker due home — errands and escorts, still not expeditions"
    stage_3_wide_basin:
      days: "Year 2"
      country: "the Storm Flats crossings; the Smoke Basins — survey first, then hunts in earnest"
      opens: "Rin's Flats crossing schedule (Year 2) formalises Flats travel; Reedfolk contact deepens through work — herd escorts, weather readings — not exposition; Kaito's fire-fittings open the Smoke Basins as a caution survey (quests.side_smoke_survey), observe-and-report, and once the survey is read, Smoke Basins hunts in earnest; Bruno Keller lays his one-beast case (Year 2); the Ashen Net's big load (Year 2) — the poacher line's climax window"
      reasons: "schedules, escorts, a smith's stock finished, a scholar's charts — the basin's own machinery widening the hunter's world"
    stage_4_hard_country:
      days: "Year 3"
      country: "Firepeak and the White Scar"
      opens: "Firepeak/White Scar hunts, through the survey and fittings reasons planted in the earlier years; the Reedfolk elders' council (Year 3); the Beast-Tide's climax window — the wall call comes when Elder Tsuru judges it, expected in this year"
      reasons: "senior work earned by years of reports; the elders choosing to speak; the Tide coming to its height"
    stage_5_late_campaign:
      days: "late Year 3"
      country: "Dragonfall Coast; the whole basin under late signs"
      opens: "the Dragonfall Coast elder investigation (quests.side_dragonfall_look) opens ONLY here, when the convergence clock reaches its late stage (10+ segments)"
      reasons: "the campaign itself: cycles peaking and passing, a village that has had years to become worth defending"
```

```yaml
locked_case_truths:
  convergence:
    cause: "There is no single cause and no mastermind. Three independent ecological cycles are colliding in the Kagari Basin in one season, each true alone: (1) a Long Crossing — elder dragons and the species that move with them are crossing from over the sea on a long cycle, displacing overseas species into the basin's west; (2) a Beast-Tide — the serpent elders Nushiro and Kazehime are on their generation-turn breeding migration, driving the basin's own monsters ahead of them toward the settled country; (3) a dragonvein pulse — the basin's energy seams are in a pulse year, worsening the Storm Flats' weather and agitating energy-drinking species (the white chainwyrm among them), displacing Flats species east and north. The Ashen Net poaching ring is exploiting the chaos and caused none of it. Evidence from the three cycles overlaps in time and place and invites one wrong single-cause theory; that collision is natural, not designed. The season continues on its own course if the PC never understands any of it."
    prior_events:
      - "Two generations of records: the basin's Long Crossings and Beast-Tides have happened before, separately, on different cycles; the Survey's charts and the village's shrine records each hold part of this and neither holds all of it"
      - "In the year before the campaign: the first Long Crossing elders of this cycle passed far off the basin's west coast; displaced western species began arriving in the following seasons"
      - "About three seasons before Day 0: the serpent elders left their deep river pools; shrine observers logged the first Tide signs at the Drowned Shrine and filed them as routine"
      - "About two seasons before Day 0: the dragonvein's pulse began — Storm Flats storms turned early; the Reedfolk moved herds on the bad-year schedule and told the Lodge, in their own way, once"
      - "The season before last: the white chainwyrm was first seen drinking at a Flats vein-spring; energy-drinking species began wandering off their grounds"
      - "Last season: Ashen Net crews moved into the basin's edges, following the displaced species and the prices; the first stripped carcasses were found and logged as scavenger work"
      - "About Day -20: Bruno Keller recorded the first of his 'one beast' tracks on the Hailmere side — genuine tracks of a displaced cold-country species, read as his Pale Wyrm"
      - "Day -10: Survey scholar Ines Halden left on her long Storm Flats movement route, provisioned and cached to about Day 18, due back about Day 10 — a routine long route, not yet an absence anyone counts"
      - "Day -6 and Day -2: a Great Izuchi pack, pushed off its hills by Tide-driven monsters, hit supply carts on the village road twice — the MAIN quest's opening job"
    state: {ashen_net: "three crews active at the basin's edges; broker Tomas Rhee coordinating loads toward a big river shipment in Year 2", bruno_theory: "Bruno Keller is building his one-beast case for a hearing in Year 2", selin_survey: "Selin Marrow's survey holds three-directional arrival data she has not yet synthesised"}
    evidence:
      three_directional_tracks:
        source_thread: "all three cycles"
        objectively_true: "large-monster sign is arriving in the basin from the west (crossing species), from the shrine hills (Tide-driven local species), and off the Flats (vein-displaced species), in the same weeks"
        establishes: "monsters are being displaced into the basin from more than one direction"
        does_not_establish: "a single beast, a single driver, or any connection between the three arrivals beyond season"
      brunos_pale_wyrm_tracks:
        source_thread: "Long Crossing displacement"
        objectively_true: "the Hailmere-side tracks are real, large, and new to the basin — a cold-country species displaced by the crossing, travelling alone"
        establishes: "a large unknown species is moving on the Hailmere side"
        does_not_establish: "that the same animal made the Flats or shrine-hill sign, or that anything is herding the basin's monsters deliberately"
      stripped_carcasses:
        source_thread: "Ashen Net poaching"
        objectively_true: "carcasses on side roads were cut by people, for parts, by crews who know lawful carving well enough to imitate it badly"
        establishes: "organised poaching is working the basin this season"
        does_not_establish: "that poachers caused the displacements, the weather, or the Tide — they arrived after all three"
      tide_signs_at_shrine:
        source_thread: "Beast-Tide cycle"
        objectively_true: "the shrine signs match the village records' early pattern of two past Beast-Tides: species order, direction of movement, the elders' absence from their pools"
        establishes: "a Beast-Tide is genuinely coming, on the records' own pattern"
        does_not_establish: "the Flats weather, the western arrivals, or their timing — the Tide's records say nothing about either"
      flats_storm_pattern:
        source_thread: "dragonvein pulse"
        objectively_true: "the Flats' storms are early, harder and off-pattern, and energy-drinking species are agitated near vein-springs — the Reedfolk's pulse-year pattern, matching their oldest accounts"
        establishes: "the dragonvein is pulsing and the Flats' displacement is weather-and-vein driven"
        does_not_establish: "any beast's involvement, or anything about the Tide or the crossing"
      selins_survey_data:
        source_thread: "Basin Survey records"
        objectively_true: "the Survey's season data shows arrivals from three directions on three different schedules"
        establishes: "the displacements do not share one timetable, which no single-cause theory fits"
        does_not_establish: "by itself, what any of the three causes is — the data needs the shrine records and the Reedfolk's knowledge to read whole, and nobody holds all three"
    routes:
      - "hunt and track on each frontier of the basin and compare the sign: direction, species, schedule (Tracking, field observation)"
      - "work the records: the Survey's charts, the village's shrine Tide records, and the Lodge's posting history each hold a partial pattern (investigation, asking the right holders)"
      - "win the Reedfolk's confidence and be told the vein-lore — or observe a pulse year on the Flats firsthand (cooperation, weather craft)"
      - "fight through it: clear the displaced threats job by job without ever settling the cause — the season still ends, and the basin still stands or falls by the work (M8: combat never becomes an investigation afterwards)"
    trajectory: "the cycles peak and pass on their own schedules through the campaign; the Ashen Net's big load moves in Year 2; Bruno Keller lays his one-beast case before the Warden in Year 2 and acts on the answer; the truth remains available in pieces and is never assembled by the world on the PC's behalf"
    discovered_information: {}
```

```yaml
development_threads:
  second_weapon:
    direction: "mastering a second weapon type beyond the PC's main — from Lodge-yard practice, a master's tutelage (Old Tamon), and hunts where the main weapon is wrong for the monster"
    origin: "a working hunter's ordinary ambition; the basin's mixing species punish a one-weapon hunter"
    state: "not begun; the Lodge yard and Tamon are both available from Day 0"
    status: open
  basin_go_between:
    direction: "earning the basin's trust as a go-between — village, Lodge, Survey and Reedfolk each deciding the PC is someone who carries words straight"
    origin: "the standing quarrel (§11) and the PC's position: a hunter with a Lodge contract and no patron's history; a Sada has a village family behind them, a newcomer has nobody's"
    state: "not begun; every camp's first dealings with the PC feed it, in both directions"
    status: open
```

## E. Places and endings

```yaml
locations:
  kagari_village:
    name: "Kagari village"
    intro: {first_reason: "home: the hunter starts here, and the Lodge counter, the canteen and the smithy are the season's daily round", stage: "Year 1, opening stage — and every stage after; the hub all stages return to", return_reasons: ["the counter's board and its small caution jobs in every stage", "Mame's canteen, the dango kitchen, the lane and its people (a Sada's own family)", "the smithy, the Sorane stables, hunt reports owed after every posting"]}
    conditions: {terrain: "a walled village of tiled roofs at a river bend: the Lodge and its counter, the smithy, the canteen, the dango kitchen, the shrine steps, the Sorane stables, palisades on the hill side", threats: "none in ordinary times; the palisade side is the basin's Beast-Tide wall"}
    challenge_band: {min: 1, max: 3, basis: "a settled, guarded village: trouble here is errands, theft, Melynx and feelings, not monsters — anything worse has to come through the palisades first"}
    surface: {baseline: 2, current: 2, tension: 0}
    encounters:
      hostile: ["a Melynx thief gang working the market (a chase, not a fight)", "drunk hunters settling a counter argument"]
      ordinary: ["dango kitchen queues and festival talk", "the mill cart and the ferry schedule", "wall-crew practice on the palisade", "letters and parcels at the Lodge"]
  drowned_shrine:
    name: "The Drowned Shrine and the bamboo hills"
    intro: {first_reason: "the MAIN road job (Great Izuchi pack) and the counter's track-and-report caution jobs — the home hunting ground, half a day from the gate", stage: "Year 1, opening stage", return_reasons: ["Beast-Tide signs building at the shrine across the whole campaign", "the shrine records and the observers' sign-logs", "near, honest hunting work in every stage"]}
    conditions: {terrain: "bamboo hills above the village's east road; an old shrine half-drowned where the river was dammed by a landslide two generations ago; Great Izuchi packs, Arzuros, Tetranadon in the shrine water", threats: "driven monsters crowd downhill as the Tide builds; the shrine water hides what wades in it"}
    challenge_band: {min: 3, max: 7, basis: "the village's near hunting ground: standard large monsters in ordinary seasons, rising toward apex sign when the Tide drives things down"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: ["Great Izuchi pack on the road", "Arzuros at a bamboo grove", "Tetranadon in the shrine water", "driven monsters of the hills as the Tide track steps"]
      ordinary: ["shrine observers with their sign-logs", "bamboo cutters and charcoal burners", "offerings left at the shrine steps", "Palico gathering parties"]
  greenwall_forest:
    name: "The Greenwall Forest edge"
    intro: {first_reason: "gathering escorts and track-and-report at the EDGE only — a day west, walked carefully, nothing hunted deeper than the light reaches", stage: "Year 1 for the edge; the interior and its hunts belong to Year 2", return_reasons: ["Selin's river-and-forest survey work from Year 1's river/lake stage", "the poacher pattern on the old logging road (from late Year 1)", "standard large-monster hunts once the wide basin opens"]}
    conditions: {terrain: "ancient forest wall west of the village: huge trees, rot-dark undergrowth, flooded hollows; Great Jagras, Pukei-Pukei, Anjanath at the edge, Tobi-Kadachi in the canopy", threats: "the forest is deeper than any map; the edge is hunted, the interior is not"}
    challenge_band: {min: 4, max: 8, basis: "real forest hunting: standard-to-strong large monsters, bad footing, worse light; what lives deeper is above the band and stays deeper unless displaced"}
    surface: {baseline: 1, current: 1, tension: 0}
    undercurrent: {baseline: -1, current: -1, tension: 0, sites: ["poacher camps in the hollow ground", "stripped carcass dumps off the old logging road"], hours: "night and cart-change hours", nature: "the Ashen Net's basin-side working ground, hidden under an honestly peaceful forest edge"}
    encounters:
      hostile: ["Anjanath on a game trail", "Tobi-Kadachi dropping from the canopy", "Pukei-Pukei at a carcass", "a poacher crew at work, if they are surprised"]
      ordinary: ["logging and herb-gathering parties", "Survey marker teams", "honey and mushroom gatherers", "Kulu-Ya-Ku stealing eggs and tools"]
  storm_flats:
    name: "The Storm Flats"
    intro: {first_reason: "Rin's Flats-edge weather-check ride (quests.side_flats_weather_check) — ride to the edge, read the sky, ride home; nobody crosses", stage: "Year 1 for the edge only; crossings formalise in Year 2, when Rin's schedule goes out", return_reasons: ["Ines Halden's route and its due-back day (about Day 10) if the Flats hold her", "Reedfolk herd escorts and weather readings through Year 2", "open-ground hunts and the vein-springs as the campaign deepens"]}
    conditions: {terrain: "open grass-and-sand plains south and east: sandtide channels, vein-springs, Reedfolk camps, no shelter but what a party pitches; Chatacabra, Quematrice, Balahara packs, Doshaguma, Rey Dau over the nesting grounds", threats: "the weather is the first monster here: lightning grounds, sandtides and whiteouts that change a hunt mid-hour"}
    challenge_band: {min: 4, max: 9, basis: "open-ground hunting under violent weather: standard monsters made dangerous by exposure, up to Rey Dau and vein-agitated species in a pulse year"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: ["Balahara pack under the sand", "Doshaguma pack at a carcass", "Rey Dau over its grounds in storm season", "Quematrice burning the grass ahead of a storm"]
      ordinary: ["Reedfolk herd camps and their hospitality", "Sorane riders on the crossing routes", "Survey survey balloons grounded by weather", "field camps of other hunting parties"]
  smoke_basins:
    name: "The Smoke Basins"
    intro: {first_reason: "Kaito's caution survey (quests.side_smoke_survey, Year 2) — fittings on, observe and report, no hunt: the smith's scorched-gear reports are the reason anyone goes at all", stage: "Year 2 — the caution survey first, then hunts in earnest once the survey has been read", return_reasons: ["the basin road through the seeps and the fire species holding it", "tar and oil work and its escorts", "hard-country hunts once the survey has been read"]}
    conditions: {terrain: "tar seeps, hot mud and black water north of the Flats: Jyuratodus in the tar water, Uragaan-kind rock monsters on the rims (rare), fire species around the hot ground", threats: "fumes, burning ground, and water that is not water"}
    challenge_band: {min: 6, max: 10, basis: "hostile ground and strong species together: hunts here are expeditions, and the basin road through the seeps is the Lodge's worry every season"}
    surface: {baseline: -1, current: -1, tension: 0}
    encounters:
      hostile: ["Jyuratodus in the black water", "a fire species agitated by the vein pulse", "Rhenoplos charges on the rims", "poacher crews working the fringe at night"]
      ordinary: ["tar and oil collectors with their carts", "Reedfolk guides who know the safe rims", "Survey vein-sampling teams"]
  hailmere_isles:
    name: "The Hailmere Isles"
    intro: {first_reason: "the watch-post delivery escort (quests.side_village_delivery) on the lake ferry — the lake country's introduction: an escort first, hunts later", stage: "Year 1, river/lake stage", return_reasons: ["the watch post's stores and letters on the ferry schedule", "Bruno Keller's 'one beast' tracks on the Hailmere side (his case comes in Year 2)", "cold-country hunts once the country is known"]}
    conditions: {terrain: "cold lake-isles north-west, reached by ferry: ice water, reed beds, pine islets; Lagombi, Barioth sign in hard winters, Somnacanth in the lake, the village's watch post on the largest isle", threats: "cold that kills slower and surer than monsters; ice that changes its mind"}
    challenge_band: {min: 5, max: 9, basis: "cold-country hunting with a ferry schedule for a lifeline: standard-to-strong cold species, and the lake itself above all of them"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: ["Lagombi on the ice", "Somnacanth at the reed beds", "Great Baggi packs in the pines", "whatever the crossing has displaced onto the ice this season"]
      ordinary: ["the watch post crew and their stores ledger", "ice fishers and ferry folk", "herb and reed gatherers in the shallows"]
  firepeak_white_scar:
    name: "Firepeak and the White Scar"
    intro: {first_reason: "no early errand goes here: the first reason is senior work in the hard-country stage — a Survey high-camp resupply or a place in a senior party, earned by years of reports", stage: "Year 3, hard country", return_reasons: ["apex hunts for hunters the years have made", "the mountain shrine offering parties in fair weather", "things the vein pulse drives uphill, late in the campaign"]}
    conditions: {terrain: "the basin's volcano and the glacier that fights it: lava caverns in the lower slopes, ice cliffs and frozen falls above; Zinogre where the storms gather on the shoulders, fire and ice species in their own storeys", threats: "heat below, cold above, and the mountain's own moods between them"}
    challenge_band: {min: 8, max: 13, basis: "high hunting ground: apex and near-elder species in extreme country; senior hunters' work, and a new posting's death if taken lightly"}
    surface: {baseline: -1, current: -1, tension: 0}
    encounters:
      hostile: ["Zinogre in a summit storm", "fire species in the lava caverns", "ice species on the Scar", "things the vein pulse has driven uphill"]
      ordinary: ["senior hunting parties with Reedfolk guides", "Survey high camps, rarely occupied", "offering parties to the mountain shrine, in fair weather only"]
  dragonfall_coast:
    name: "Dragonfall Coast — the far shore"
    intro: {first_reason: "the masters' crossing-watch (quests.side_dragonfall_look) — and only that: there is no earlier reason, errand or posting that takes a hunter here", stage: "late Year 3 ONLY, when the convergence clock reaches its late stage (10+ segments)", return_reasons: ["the crossing's landfall, witnessed once and reported", "nothing else — the coast is a destination the campaign earns, not a ground the campaign uses"]}
    conditions: {terrain: "the basin's far western shore, a week's hard travel: black beaches where the Long Crossing makes landfall, elder-dragon sign in the cliffs and the surf", threats: "elder dragons and what travels with them; no camp, no counter, no rescue"}
    challenge_band: {min: 13, max: 18, basis: "elder country: the crossing's own ground. A working hunter goes here to look, with masters, or not at all — the band is the land's, not a challenge issued to the PC"}
    surface: {baseline: -2, current: -2, tension: 0}
    encounters:
      hostile: ["an elder dragon on its own business", "crossing species at their strongest and strangest", "storms off the sea with no shelter"]
      ordinary: ["crossing-watch camps in season, manned by masters", "Reedfolk storm-readers at the shore shrines", "wreckage and offerings the sea gives back"]
```

No location carries a `realm`: no polity in the basin raises a host — the village fields wall crews, the Lodge fields hunting parties, and that is honestly all. Rampage-scale defence (the Beast-Tide) is wall work and hunts, played ordinarily.

```yaml
ending_conditions:
  core_conditions: []
  hidden_conditions: []
  closed: []
  # open-world play: no set ending; the season of collision ends when its pressures
  # resolve, and the basin goes on
```

## F. Player

```yaml
player:
  # written as the Sada role; for the player's own character apply role_variants.own_character below
  selected_role: "[UNASSIGNED: sada | own_character]"
  identity:
    name: "[UNASSIGNED; the Sada role keeps the family name Sada]"
    age: 24
    origin: "Kagari village, in the basin: a smithy apprentice who kept sneaking to the Lodge yard, licensed from Kagari and never posted anywhere else for long"
    history:
      - "grew up in Kagari; apprenticed at the village smithy, then to the Lodge yard under Old Tamon, who taught their main weapon and signed their first licence"
      - "two years of working hunts around the basin with Mochi: pest packs, a Tetranadon in the shrine water, supply-road escorts; one solo hunt that nearly went wrong in a flooded burrow, and the honest report they wrote about it is why the Lodge trusts them"
      - "this season: signed the Lodge contract as a working hunter and was given the basin's road work as their first standing duty"
  appearance: "[UNASSIGNED]"
  archetype: working hunter of the Kagari Lodge
  job: hunter
  belongs: [hunters_lodge, village_council]
  gender: "[UNASSIGNED]"
  character: "steady, observant, basin-bred: reads weather and ground the way village people do; writes honest reports; more comfortable in the field than in patrons' arguments"
  status: "contract hunter of the Kagari Lodge, in the campaign's opening year; the road work is theirs from Day 0"
  starting_activity: "the morning of Day 0 at the Lodge: breakfast at Mame's canteen, Mochi checking the packs, the counter's board going up — the Great Izuchi road posting at the top of it"

  skills:
    chosen_weapon: {class: ELITE, tier: T2, evidence: 0, class_source: "Old Tamon's tutelage at the Lodge yard", abilities: ["the player's chosen weapon type, at a working hunter's full competence, incl. its silkbind arts"], note: "this skill IS the PC's main weapon: set its name to the weapon type the player chooses at start (any of the 14); the starting weapon takes that type"}
    weapon_basics: {class: NORMAL, tier: T1, evidence: 0, class_source: "Lodge-yard training", abilities: ["safe, basic handling of the other 13 weapon types; no silkbind arts in them"]}
    tracking: {class: ELITE, tier: T2, evidence: 0, class_source: "Old Tamon and basin field seasons", abilities: ["footprints, sign, scent and scoutfly work; ageing tracks; reading a fight from its ground"]}
    fieldcraft: {class: NORMAL, tier: T2, evidence: 0, class_source: "basin-bred, Lodge-trained", abilities: ["field camps, weather judgement for a working hunter, swimming, climbing, Sorane riding at working standard, first aid of the field"]}
    carving_and_gathering: {class: NORMAL, tier: T2, evidence: 0, class_source: "smithy apprenticeship and two working seasons", abilities: ["clean carving that a smith will praise, parts grading, gathering routes and seasons"]}
    monster_knowledge: {class: NORMAL, tier: T1, evidence: 0, class_source: "Lodge schooling and the basin's common species", abilities: ["the basin's common species, their habits and weaknesses; rarer species must be learned"]}
    cooking: {class: NORMAL, tier: T1, evidence: 0, class_source: "home and camp cooking", abilities: ["field meals and canteen help; not a chef"]}
  traits: ["silkbug-trained: carries a silkbug pair and uses silkbind arts with the main weapon", "basin-bred: at home in this country and its weather in a way no newcomer is"]
  expertise:
    established: [hunting the basin's common species, tracking and field investigation, carving and parts, field camps and Sorane handling]
    limitations: [no elder-class experience, no standing in patrons' politics, no knowledge of the basin's deep places, no law beyond a hunter's working grasp]
  growth_period: {opened: 0, credited: []}
  progression:
    system: numeric_level_xp
    state: {level: 5, xp: 0}
  item_points: {rank: working_adult, basis: "a salaried Lodge contract hunter with lodging and keep"}

  condition:
    hp: full
    conditions: []
    nerve: {baseline: 1, current: 1, tension: 0}
    fatigue: rested
    last_rest: "the night before Day 0, Lodge lodging"
  equipment:
    - {item_id: main_weapon, name: "hunter's weapon of the chosen type [set at start]", type: weapon, capability_domain: "the chosen weapon type's work", condition: serviceable, special_properties: [], tier: T2, abilities: []}
    - {item_id: hunter_armour, name: "basic hunter armour set (leather-and-chain basin make)", type: armour, capability_domain: protection, condition: serviceable, special_properties: [], tier: T1, abilities: []}
    - {item_id: silkbug_pair, name: "silkbug pair in a woven Lodge cage", type: tool, capability_domain: "silkbind movement and weapon arts", condition: serviceable, special_properties: [], tier: T1, abilities: []}
    - {item_id: field_kit, name: "hunter's field kit", type: tools, capability_domain: "upkeep, travel, notes", condition: serviceable, special_properties: [whetstones, rope, flint, waterskin, field notebook and charcoal, carving knife], tier: T1, abilities: []}
    - {item_id: field_tent, name: "field tent and camp gear (Lodge loan, see sorane_loan)", type: camp gear, capability_domain: "pitching a field camp in the grounds", condition: serviceable, special_properties: [], tier: T1, abilities: []}
  money: 6500
  resources:
    potions: {name: potions, tracking: exact, count: 10}
    mega_potions: {name: mega potions, tracking: exact, count: 5}
    rations: {name: field rations, tracking: usage_die, usage_die: d8}
    whetstones: {name: whetstones, tracking: usage_die, usage_die: d6}
    shock_traps: {name: shock traps, tracking: exact, count: 2}
    pitfall_traps: {name: pitfall traps, tracking: exact, count: 1}
    tranq_bombs: {name: tranq bombs, tracking: exact, count: 4}
    flash_pods: {name: flash pods, tracking: usage_die, usage_die: d6}
  routines: {mornings: "weapon practice at the Lodge yard when in the village; the counter's board checked before breakfast orders are final", reports: "a written hunt report to the counter after every posted quest, honest even when it is embarrassing"}
  fighting_style: []
  knowledge:
    facts:
      contract: "Lodge contract: 9,000 z a month, first call on working days to the counter, honest reports, lawful hunting only; wage day is each month's end"
      basin_roads: "the village road east past the shrine hills (half a day to the Drowned Shrine), the Greenwall road west (a day to the forest edge), the Flats crossing south (two days, Sorane, weather permitting), the lake ferry north-west (half a day to the Hailmere landing)"
      tide_stories: "the village's Beast-Tide stories as every basin child hears them: the serpent elders, the waves, the walls — stories, not records; the records are at the shrine and the Survey's archive"
    channels: [the Lodge counter, canteen and kitchen talk, letters and riders, Survey bulletins at the counter, Reedfolk riders when they come in]
```

### Role variants

The file is written as the `sada` role. For `own_character` each path under `replace` takes the place of the same path in this file, whole; `null` removes it. Done once at Round 0, before the first ROUND; the player still sets name, gender, appearance and main weapon.

```yaml
role_variants:
  sada:
    when: "the PC's family name is Sada"
    replace: {}
  own_character:
    when: "any other name"
    replace:
      player.identity.origin: "a settled country beyond the river port (the player may name it); trained and licensed there, newly come to Kagari"
      player.identity.history:
        - "learned the trade in a Lodge yard far down the river, under a yard master who taught their main weapon and signed their first licence"
        - "two years of working hunts in settled country with Kinako: pest packs, road escorts, standard large monsters; one solo hunt that nearly went wrong, and the honest report they wrote about it is in the letter Hanae holds on them"
        - "this season: answered the Kagari Lodge's call for contract hunters, came up the supply road and signed on Day -3"
      player.belongs: [hunters_lodge]
      player.character: "steady, observant: reads weather and ground before trusting either; writes honest reports; more comfortable in the field than in patrons' arguments"
      player.status: "contract hunter of the Kagari Lodge, newly arrived, in the campaign's opening year; no standing duty, takes work off the counter's board"
      player.starting_activity: "the morning of Day 0 at the Lodge: breakfast at Mame's canteen, Kinako checking the packs, the counter's board going up — the Great Izuchi road posting at the top of it"
      player.skills.chosen_weapon.class_source: "their home Lodge's yard master"
      player.skills.tracking.class_source: "their home Lodge and two working seasons"
      player.skills.fieldcraft.class_source: "Lodge-trained; two years on the road"
      player.skills.carving_and_gathering.class_source: "two working seasons"
      player.skills.monster_knowledge.class_source: "Lodge schooling and the common species of settled country"
      player.skills.monster_knowledge.abilities: ["the common species, their habits and weaknesses; what is particular to the basin must be learned"]
      player.traits: ["silkbug-trained: carries a silkbug pair and uses silkbind arts with the main weapon", "road-hardened: used to arriving a stranger and working anyway"]
      player.expertise.established: [hunting common species, tracking and field investigation, carving and parts, field camps and Sorane handling]
      player.expertise.limitations: ["no elder-class experience, no standing in patrons' politics, no knowledge yet of the basin's grounds, weather, people or customs, no law beyond a hunter's working grasp"]
      player.knowledge.facts.basin_roads: "as Hanae set them out at signing: the village road east past the shrine hills (half a day to the Drowned Shrine), the Greenwall road west (a day to the forest edge), the Flats crossing south (two days, Sorane, weather permitting), the lake ferry north-west (half a day to the Hailmere landing)"
      player.knowledge.facts.tide_stories: "carters' talk only: some years, a generation apart, the monsters come down out of the hills and the village holds its walls"
      player.routines.mornings: "the counter's board checked before breakfast orders are final"
      rights_obligations.family_remittance:
        type: duty
        parties: [haru_sada, yuna]
        state: {terms: "by Haru's own standing promise, a third of each month's contract wage goes home for the Sada house roof, carried by hand; nobody at the Lodge enforces it", status: open, due: "Day 30, then each wage day"}
      active_commitments: [lodge_contract, hunters_licence, sorane_loan, wage_due]
      npcs.kinako:
        name: Kinako
        job: Palico partner — support Palico, trained in healing and gathering
        belongs: []
        gender: woman
        character: "dry, careful, counts everything twice; blunt about bad camps and worse plans; proud of never having lost a pack"
        in_disorder: neither
        state: {position: kagari_village, plan: "hunt at the PC's side; walk the basin's near gathering routes until she trusts them; find out which kitchen gives fair portions", due: "routine: daily, at the PC's side"}
        drives: {wants: "a posting that lasts long enough to unpack", fears: "a hunt gone wrong because she missed something small", loyalties: [the PC]}
        relationships:
          pc:
            tie: "registered Palico partner, two years together, since the PC's first solo work"
            attitude: "loyal, unimpressed on principle"
            credit: ["the PC went back into a bad burrow for her pack when they could have written it off"]
            grievance: ["the PC signed for the basin before asking her"]
            bond: {history: "paired at their home Lodge when nobody else would take a Palico who argued; two years of shared carts and camps", means: "the one hunter who listens to her count", habits: "reads out the pack list every morning whether asked or not; sleeps nearest the tent door", wants: "to be asked before the next move, not told", unsaid: "she likes the look of this village and will not say so in case they leave it"}
        knowledge: {facts: {}, channels: [palico_network, canteen_talk]}
        capability: {skills: {palico_support: T2, gathering: T2, cooking: T1}}
      npcs.haru_sada:
        name: Haru Sada
        job: contract hunter of the Kagari Lodge, hammer; holds the village-road duty this season
        belongs: [hunters_lodge, village_council]
        gender: man
        character: "24, steady, observant, basin-bred; a smithy apprentice who kept sneaking to the Lodge yard; writes honest reports; more comfortable in the field than in patrons' arguments"
        in_disorder: neither
        state: {position: kagari_village, plan: "keep the carts moving: meet the supply cart on the village road and walk it in; the pack itself is posted at the counter, because one hunter cannot guard the carts and clear the hills at once", due: "Day 2, on the road with the supply cart", if_blocked: "if the pack is on the road before him, he holds the cart at the shrine turning and sends Mochi back to the counter for hunters"}
        drives: {wants: "to be the hunter his own village calls first; the house roof fixed before the autumn rains", fears: "a cart lost on his road, and having to say so at home", loyalties: [his family, Kagari, the Lodge]}
        relationships:
          pc: {tie: "a contract hunter new to the same counter", attitude: neutral, credit: [], grievance: []}
          mochi: {tie: "his Palico partner, two years together", attitude: "fond, trusting", credit: ["Mochi has never once forgotten the whetstones"], grievance: []}
          yuna:
            tie: "his younger sister"
            attitude: "close, teased, a little guilty"
            credit: ["she packed his first hunt bag and has kept the house since"]
            grievance: []
            bond: {history: "grew up in the same Kagari house", means: "home, and the person whose opinion of a hunt he waits for", habits: "eats the end skewer she saves him and never mentions that he noticed", wants: "to bring the roof money in himself, on time, every time", unsaid: "he signed the long contract without asking the family and knows it was badly done"}
          old_tamon: {tie: "his uncle and teacher", attitude: "respectful, still trying to be praised", credit: ["taught him his weapon and signed his first licence"], grievance: []}
          kaito_ironhand: {tie: "his old forge master", attitude: "easy, slightly sheepish", credit: [], grievance: []}
        knowledge: {facts: {cart_road: "the village road and the shrine turning in every weather; where both carts were hit"}, channels: [the Lodge counter, village talk, Mochi]}
        capability: {level: 5, skills: {hammer: T2, tracking: T2, fieldcraft: T2, carving_and_gathering: T2}}
      npcs.mochi.state.plan: "hunt at Haru's side; learn the basin's gathering routes; save toward a new ladle for the canteen debt he imagines he owes"
      npcs.mochi.state.due: "routine: daily, at Haru's side"
      npcs.mochi.drives.loyalties: [Haru Sada]
      npcs.mochi.relationships.pc: null
      npcs.mochi.relationships.haru_sada:
        tie: "registered Palico partner, two years together, since Haru's first solo work"
        attitude: "devoted, cheeky"
        credit: ["Haru carried him out of a flooded burrow on their first posting and never mentioned the mud since"]
        grievance: ["Haru once traded away the good dried fish without asking"]
        bond: {history: "paired when Haru was a new hunter and Mochi a kitchen kitten who kept sneaking into the Lodge yard; two years of shared carts, camps and one flooded burrow", means: "his hunter — the centre of his working life and most of his pride", habits: "cooks breakfast when the canteen allows it; calls Haru 'boss' in company and by name when worried; keeps Haru's whetstones in his own pack", wants: "that Haru trusts him with the dangerous jobs too, not only the gathering", unsaid: "he is afraid the basin's senior hunters will make him look like a village Palico, and he means to out-work the fear"}
      npcs.old_tamon.relationships.pc: null
      npcs.old_tamon.relationships.haru_sada:
        tie: "his nephew and student: he taught Haru's weapon and signed his first licence"
        attitude: "proud, sparing with praise"
        credit: ["Haru writes honest hunt reports, which Tamon rates above style"]
        grievance: []
        bond: {history: "took Haru from a smithy's apprentice who kept sneaking to the Lodge yard to a licensed hunter; was there the day his first solo hunt nearly went wrong and said nothing about it afterward, which Haru understood", means: "proof that Kagari's own teaching still makes hunters", habits: "inspects Haru's weapon edge with two fingers and a grunt; leaves dried plums, never advice, on his kit", wants: "that Haru asks him about the old Tide signs before deciding what the new ones mean", unsaid: "his knees are worse than he admits and this is likely his last season walking to the shrine; he has not decided whether to tell Haru"}
      npcs.old_tamon.relationships.yuna: {tie: "his niece; Haru's younger sister", attitude: "fond", credit: [], grievance: []}
      npcs.yuna.job: "dango kitchen hand in Kagari; Haru Sada's younger sister"
      npcs.yuna.character: "quick, funny, practical; saving for the house roof and pretending not to count Haru's share"
      npcs.yuna.relationships.pc: null
      npcs.yuna.relationships.haru_sada:
        tie: "her older brother"
        attitude: "close, teasing, worried underneath"
        credit: ["Haru's share of his hunt pay for the house has never once been late"]
        grievance: ["Haru took the basin contract's long hours without asking the family first"]
        bond: {history: "grew up in the same Kagari house; she packed Haru's first hunt bag and put dango in it instead of rations, and the joke has never been allowed to die", means: "the family's hunter — pride and worry in one person", habits: "sends word through whoever is walking past the Lodge; saves Haru the end skewer at festival time", wants: "Haru home for the festival with stories, not scars", unsaid: "the roof money is also quietly covering their mother's medicine; she has decided Haru does not need to know yet"}
      npcs.kaito_ironhand.relationships.pc: {tie: "their village smith", attitude: "gruffly welcoming", credit: [], grievance: []}
      npcs.kaito_ironhand.relationships.haru_sada: {tie: "his former apprentice, before the Lodge yard took him", attitude: "gruffly fond", credit: [], grievance: []}
```

## G. Opening

```yaml
world_state:
  location: kagari_village
  time:
    season: "early summer, the season the basin calls the wrong season"
    day_index: 0
    date: "Day 0 of the posting season"
    clock_minutes: 420
    daypart: morning
    precision: exact
  environment: {weather: "clear and warm over the village; storm heads building over the Flats by afternoon, early for the season", season_effects: "supply carts running the village road on the summer schedule; herds on the Flats already moving on the bad-year pattern"}
  material_history:
    - "The basin's Long Crossings and Beast-Tides have happened before, separately, on different cycles, for as long as records run — the Survey's charts hold the crossings, the shrine records hold the Tides, the Reedfolk hold the vein's pattern, and nobody holds all three (NOT one linked history)"
    - "In the year before the campaign: the first Long Crossing elders of this cycle passed far off Dragonfall Coast; displaced western species began arriving in the following seasons (cause 1, independent)"
    - "About three seasons before Day 0: the serpent elders Nushiro and Kazehime left their deep river pools; shrine observers logged the first Beast-Tide signs and filed them as routine (cause 2, independent)"
    - "About two seasons before Day 0: the dragonvein's pulse began: Storm Flats storms turned early and the Reedfolk moved herds on the bad-year schedule (cause 3, independent)"
    - "The season before last: the white chainwyrm was first seen drinking at a Flats vein-spring; energy-drinking species began wandering"
    - "Last season: Ashen Net crews moved into the basin's edges, following the displaced species and the prices — after all three causes, causing none of them; the first stripped carcasses were logged as scavenger work"
    - "About Day -20: Bruno Keller recorded the first of his 'one beast' tracks on the Hailmere side"
    - "Day -10: Survey scholar Ines Halden left on her long Storm Flats movement route, provisioned and cached to about Day 18, due back about Day 10 (an ordinary absence at Round 0)"
    - "Day -6 and Day -2: a Great Izuchi pack, pushed off its hills by Tide-driven monsters, hit supply carts on the village road twice"
  pending:
    supply_cart: {what: "the summer supply cart is due in from the river port with the Lodge's stores and the post", cause: "the ordinary cart schedule, twice delayed by the road attacks", due: "Day 2"}
    council_review: {what: "the council's annual review of the Lodge, with the Survey's findings due", cause: "the standing quarrel and the season's work", due: "Day 360, the end of Year 1"}
  unowned_facts:
    visible: ["three kinds of large-monster sign on the village road in one week, and no two hunters agreeing on what made them", "the Reedfolk herds are already on the bad-year routes, a month early", "the counter's board is fuller than any summer in the Lodge's memory"]
    hidden: ["the three causes are independent (locked_case_truths.convergence)", "the Ashen Net's crews, broker and Year 2 load", "the serpent elders have left their pools", "the dragonvein is in a pulse year"]
```

The opening is the morning of Day 0 at the Lodge in Kagari: Mame's canteen, the PC's Palico and the packs, Hanae putting the board up with the road job at its top and the week's small caution jobs under it, Old Tamon in the yard, and storm heads building over the Flats by afternoon. No posting on the board is an emergency: Ines Halden is out on her long route and not due back until about Day 10, the season's countries will open in their stages (see season_timeline, §11), and the world is already moving at a campaign's pace — years, not a rush.

---

*End of Background — Monster Hunter: The Kagari Basin v7*

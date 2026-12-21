# BACKGROUND — The Witcher: Griffin Graduate (Toussaint) v7

For `NEW ENGINE v7`. **Round-0 truth**; once play begins this file is history and the Ledger changes instead. **Player: set the `[UNASSIGNED]` entries before starting.** The GM withholds `locked_case_truths`, actor plans not yet seen, undiscovered NPC knowledge, hidden faction information and the graduation review's weighing during play. **Blind background:** the person who asked for it plays it without knowing its hidden design; never show or explain the hidden parts, in or out of character.

**Undefined parts:** anything this background leaves undefined is the AI GM's to develop in play, consistent with its setting anchors, The Witcher 3 and Blood and Wine, and the real land it is laid on (engine I3) — never a gap to wait on, refuse over, or expect the engine to fill. Unsure what Witcher lore says on a monster, sign or custom → search if a tool exists, never guess.

Design: a young Griffin witcher, just out of training, has one year to finish ten real field missions and earn full recognition from a small southern chapter. Toussaint is laid over the real land south and east of Turin: every town, village, river and hill uses its real name, and the ducal city of Beauclair stands where Turin stands. Blood and Wine is over; the duchy is rich, wounded and pretending it is not. The chapter counts only what it can verify, and what it values is not always what the client valued.

### Before starting

- Player sets `[UNASSIGNED]` fields: the PC's name and appearance. Gender (male), age (18) and role (Southern Griffin graduate) are fixed by request.
- Freeze as Round-0 truth: no clock moves, reveals or belief changes during setup.

### For players (no spoilers)

Toussaint, early autumn. A year and more has passed since the Beast of Beauclair; the duchess's city has scrubbed its streets, and the vineyards are picking the best harvest in a decade.

You are one of the few new-generation Griffins — witchers made by the gentler Tempered Grasses — and your training at the chapter's old estate in the Cellarengo hills is done. What you are not yet is a full Griffin. The chapter's rule is old and simple: ten real missions worthy of a graduate, out in the world, for real clients, inside the compact's one year. The chapter's recorder writes down every one you bring back — if you bring back proof. Do more than ten, do them better, and the chapter will remember it when you stand for review.

The roads are busy with harvest carts. Every village has a notice board, every vintner a problem, and every problem a price.

### How this background runs (GM)

```text
SPINE    one big quest: the graduation (quests.main_graduation); every mission the PC
  takes is a thread on it; the PC chooses work, route, pace and how many
TIME     one year (Day 365) from Round 0; between jobs, routine continuation runs
  the days (engine §2); harvest, winter, spring roads and festivals change what
  work exists; nothing waits for the PC
MAP      the real land south and east of Turin, real names, real distances (below);
  Beauclair stands on Turin's site; the Sansretour is the Po
COUNT    a mission counts only once the chapter accepts it (rights_obligations.
  graduation_compact); acceptance needs the work done and proof the recorder can
  check; what the client thought of it is one input, never the whole
REVIEW   held at about Day 365, whatever the count: the first year out is the proving
  period, and 10 accepted missions is an eligibility floor, not a trigger — the
  review is not held materially before one year, however early the count is
  reached; when it falls due the council sits within ten days of the PC asking
  (Severac holds it then and never holds a ready graduate back for its own politics); the chapter council decides from the record and from its own interests
  (factions.griffin_chapter drives) — never from a GM verdict on the PC (engine §9
  GRADE); the weighing stays hidden until the review is played
WITCHER  monsters follow Witcher lore: kinds, weaknesses, habits; contracts are
  bargained; witchers are rare, needed and distrusted in equal measure
WORK     postings come from monsters and curses already in each zone, inside its band;
  the board is as full as the land's trouble, the season and rival hunters make it
  (engine §13.1 WORK SOURCE); a job never grows harder because time has passed
  · a monster above a graduate is the chapter's masters' work: reported to the
  chapter, refused, or taken with a master; some jobs need two or more witchers
  (cohort-mates, a master), and say so in the posting
LOOT     after a kill, looting and harvest are AUTOMATIC — no manual step, roll or
  per-corpse decision: the witcher routinely harvests what a witcher harvests,
  monster parts (to sell, §3 monster_parts_and_mutagens) and mutagens (to use)
REPORT   a contract closes by report in one of two modes, proof required either way:
  (a) SHIPPED BACK — report and proof sent back by courier or post to the
  chapter/issuer; (b) BROUGHT BACK — the witcher returns in person with the proof
SUPPLY   item points come back at the chapter estate (Abelard's stores, to max) or
  by buying supplies in a town (item_point_price); never by sleeping (engine §D)
TONE     Blood and Wine's light: sun, wine, courtesy, knights errant, and under it
  money, class, old curses and people who lie to their witcher
```

### The land (real map, Toussaint names where they differ)

```text
BEAUCLAIR  the ducal capital, on Turin's site, on the Sansretour (the Po); the Gran'place,
  the palace, the Contract Office, guilds, the port quays; quarters Lingotto,
  Mirafiori, Saint Rita are its southern suburbs
MONCALIERI  hill town over the river just south of Beauclair (8 km); the duchess's
  summer castle on the hill, a crowded lower town and old ossuary by the river
STUPINIGI  the ducal hunting reserve and lodge, woods and meadows south-west of the
  city (10 km); Nichelino, Candiolo, Vinovo, None on its edges
THE PLAIN  west and south-west: Carignano, Carmagnola (market town, 28 km), Vigone,
  Pancalieri, Osasio, Lombriasco, Scalenghe, Castagnole Piemonte, Piobesi, La Loggia;
  grain, hemp, mulberry, river meadows, the Sansretour's side-channels and gravel
  pits
THE CHIERI HILLS  east of the river: Chieri (15 km), Pessione, Andezeno, Riva presso
  Chieri, Castelnuovo Don Bosco, Buttigliera d'Asti; wine slopes (Freisa), old
  estates, chapels
POIRINO PLATEAU  south-east (25 km): Poirino, Santena, Trofarello, Villanova d'Asti,
  Valfenera; a flat upland of clay and hundreds of fish ponds (peschiere), mist,
  mosquitoes, frogs
THE ROERO EDGE  further south-east: Pralormo, Cellarengo, Ferrere, Cisterna d'Asti,
  Montà, Canale, San Damiano d'Asti, Ceresole Alba; sandy ridges, gullies (rocche),
  chestnut woods, wine; the chapter's estate sits in a shallow valley below
  Cellarengo (35 km from Beauclair)
THE WEST  the Susa valley: Avigliana and its lakes (25 km), the Sacra di San Michele, Susa
  (53 km) under Rocciamelone, Novalesa and the Moncenisio pass road; Giaveno in Val Sangone
THE NORTH  Venaria and the walled woods of La Mandria (10 km); Ciriè; Lanzo (30 km) and the
  three Lanzo valleys (Viù, Ala, Val Grande), iron mines and forges
THE SOUTH-WEST  Pinerolo (38 km) and the Val Chisone up to Fenestrelle; high pastures
THE LANGHE  south of the Roero: Bra, Alba (60 km) on the Tanaro, Diano d'Alba; truffle woods
ROADS     Beauclair–Moncalieri–Trofarello–Poirino–Villanova (the east road); Beauclair–
  Carignano–Carmagnola (the south road); Chieri–Poirino; Poirino–Pralormo–Cellarengo
  (a cart track to the chapter); river ferries at Moncalieri, La Loggia, Carignano
TRAVEL    on foot ~30 km a day on good roads, ~20 in the hills; horse ~50; cart ~25;
  chapter to Beauclair: a long day on foot, half a day riding
```

```yaml
background_id: witcher_griffin_graduate_toussaint
provenance: mixed
requested:
  - A new background from the idea of the person's Toussaint Griffin Graduate v2.1 background.
  - The spine is completing 10 missions as a witcher to graduate, within up to 3 years. [SUPERSEDED by the Dec 8 ruling below: the compact is one year (Day 365).]
  - Not limited to 10; the higher the quality of the missions, the better the reward as a graduate.
  - Designed blind; the person does not see the hidden design.
  - Set after Blood and Wine; its aftermath is part of the world.
  - If 3 years pass with fewer than 10 accepted missions, the chapter decides. [SUPERSEDED: at Day 365, whatever the count, the council decides — see the Dec 8 line below.]
  - A new cast generated from the idea, not the v2.1 people.
  - Places use the real names of the map south and east of Turin.
  - The PC is a male Southern Griffin graduate, 18.
  - "(Dec 8) The compact is one year (Day 365). Events are spread across the year by cause and season, not all in the first month; later trouble is given as cause and truth for the GM to develop."
  - "(Dec 7, after the first run) Three years is too long; the length is set once the posting, downtime and band rules are tried (Day 365 marks it). Only missions near the PC's level count. Shared work and work passed to an old witcher go on the record when both sides agree. Monsters above the graduates are the old witchers' work; some jobs need more than one witcher. Item points come back by gold or at a place that supplies the PC, never by resting. Zone bands raised; the duchy to 17. Jobs never grow harder over time."
design_logic:
  mystery: {rolled_n: 8, picked: [M1, M3, M4, M5, M6, M7, M8, M9], weighted: [M3, M4]}
  spine_topic: "rolled 1 of 4 generated topics — a rule: the chapter counts only what it can verify"
  lenses: [factions, combat]
```

## A. Frame

```yaml
setting:
  world: The Witcher (The Witcher 3 and Blood and Wine as anchors), laid over the real land south and east of Turin
  era: early autumn, about a year and a half after the Beast of Beauclair (Blood and Wine) was ended; exact year unstated
  starting_region: Toussaint — the Griffin chapter's estate below Cellarengo
  mode: alternate
  canon_scope: "history up to the end of Blood and Wine is fixed in outline: the Beast's killings, the vampire Dettlaff's attack on Beauclair, the duchess's household's losses; which ending the canon took is not stated and never matters to play; Geralt is not in Toussaint at the start"
  allowed_deviations: "a small southern Griffin chapter and House Vellori exist; Tempered Grasses exists; Toussaint is laid over real Piedmontese land and names; no outcome is protected"

setting_anchors:
  peoples_or_species:
    - Humans hold land and power; elves are a visible minority (some in old service families, some poor); dwarves in smithing, finance and haulage; halflings in farming, carting and cooking; gnomes rare (craft).
    - Witchers are mutants, rare enough to be stared at; the Griffins are respected in Toussaint more than most schools are elsewhere.
  powers_or_supernatural_rules:
    - Witcher Signs (Aard, Igni, Yrden, Quen, Axii), potions, oils, bombs and the medallion work as in The Witcher 3.
    - Mages, curses, wraiths, vampires, relicts, ogroids, necrophages, insectoids, beasts, specters and hybrids exist with their lore weaknesses.
    - Tempered Grasses — the chapter's gentler mutation with House Vellori: real witcher longevity, sterility, senses, toxin tolerance, Signs; less raw strength, speed and toughness than the old way.
  technology:
    - Witcher-world late medieval to early modern: crossbows, no firearms, river barges and ferries, mills, presses, printed broadsheets in Beauclair, the ducal post.
  institutions:
    - The duchess's court at Beauclair and the summer castle at Moncalieri; knights errant under the Chivalric Code; ducal guard and watch; village reeves.
    - The Beauclair Contract Office on the Gran'place (a ducal clerk who posts paid work and takes a fee).
    - Vintners' estates and their guild; the Cult of Lebioda; the Toussaint Griffin Chapter; House Vellori.
  religions_or_beliefs:
    - The Cult of Lebioda leads; shrines to the Lady of the Lake, saints, harvest rites; folk charms against vampires sell well since the Beast.
  economics_or_trade:
    - "Crowns. Prices (crowns): bread 1 · a meal at an inn 5 · a jug of local wine 4 (good 15–40) · a bed for a night 8–15 · stabling a horse 3 · ferry crossing 1 · a day's hire of a cart and driver 20 · a labourer's day 4 · a vineyard picker's day 3 + food · a smith's sharpening 5 · armour repair 30–150 · a new crossbow bolt case (20) 25 · alchemy ingredients 2–40 each (specific monster parts price off the anchors under monster_parts_and_mutagens below) · a common potion's ingredients 20–60 · a riding horse 400–700 · a saddle 120"
    - "Witcher work (crowns): a small job (a nest of nekkers, a drowner pond) 60–200 · a serious contract (a named monster, a curse) 250–700 · a dangerous one (a vampire, a relict, a big curse) 800–2,500 · a noble pays more, a village less; payment on proof, half up front only if bargained"
    - The harvest season is rich work and rich pay; winter is lean; spring brings floods and travellers.
  economy_model: "Toussaint as Blood and Wine prices it: wealthy duchy, crowns, witcher contracts in the hundreds; everyday prices as listed (engine §15 PRICES)"
  monster_parts_and_mutagens: "Monster parts sell at these anchors (the save's actual sales): drowner brains 4 crowns each · nekker eyes 36 crowns for 12 pairs (3 crowns a pair) · archespore spore sacs 48 crowns for 4 (12 crowns each) · drowner claws 10 crowns for the lot taken at Poirino · a fiend's third eye is no witcher ingredient: it goes into no formula, and sorcerers and collectors prize it — one sold in Novigrad for 200 crowns. Mutagens are for use, not sale by default: a decoction takes the mutagen from the monster's brain (the fiend decoction wants the mutagen from the brain, not the eye or the blood)."
  tool_prices: standard
  item_point_price: 10            # crowns per item point bought back in a town (engine §D)
  law_and_social_structure:
    - The duchess's law, held by the watch in towns and by reeves and estate lords outside; nobles and knights get the benefit of the doubt, nonhumans and witchers do not.
    - A witcher may not be paid for killing people; a witcher who kills a person answers to the law like anyone.
    - Contracts are verbal or written; a written one with a seal is worth more in a dispute.
  creatures_or_threats:
    - Necrophages in the marshes and gravel pits, drowners and water hags in the Poirino ponds, archespores and arachas in the Roero gullies, wolves and a rare fiend or chort in Stupinigi, wraiths at old estates, bandits on harvest roads, the occasional lesser vampire since the Beast.
  norms:
    law_and_outlaws:
      - A knight errant's word counts in court; a witcher's needs a witness or a seal.
      - Hospitality is a duty on estates; overstaying it is an insult.
      - A client who will not say what the monster is often knows why it came.
    morale:
      bandits: break when two fall or the leader runs
      estate_guards: hold for their lord's property, never die for it
      knights_errant: hold to the Code; a knight may withdraw, never flee
      ducal_guard: disciplined; hold until ordered
      beasts: flee when badly hurt unless cornered or guarding young
      necrophages_and_drowners: fight until the pack thins, then scatter into water or mud
  mp_powers:
    draws_mp: [Signs]
    recovery: fast
    notes: Signs draw on a witcher's own reserve (MP); full again after a short breather out of danger.
  horrors:
    - {what: a body drained by a vampire, base: 12, marks: 1/2}
    - {what: a wraith's full appearance, base: 14, marks: 1/2}
  unit_types:
    knights_errant: {as: heavy_horse, note: Toussaint's mounted knights; tier T3}
    ducal_guard: {as: heavy_foot, note: halberds and mail; T2}
    crossbow_militia: {as: missile, note: town crossbowmen; T1–T2}
    village_levy: {as: spear, note: farm spears; T1}
  undercurrent_pool:
    sign: [dogs that will not go down a lane, a cellar door left nailed, a charm-seller doing too well, a family that buries at night]
    brush: [a cold breath on the neck in the ossuary, a shape that does not cast a shadow in a doorway, a sweet smell of old blood]
    incident: [a drunk found pale and dazed with two neat marks, a bled goat in a locked shed, a girl who sleepwalks to the river]
    hostile: [a lesser vampire feeding, cornered; a wraith at a burned estate]

  calibration_notes:
    skill_tiers: {T1: a trained professional, T2: an able veteran, T3: a master of the school, T4: a legend of the Path}
    class_sources: {ELITE: a witcher school's training and its masters, LEGENDARY: a school founder's lost method or a mage's rare tutelage}
    equipment_tiers: {T1: standard Griffin field gear, T2: chapter-forged or superior relic-grade, T3: enhanced Griffin school set, T4: mastercrafted or legendary}
    weapon_and_armour_classes: {steel_sword: one-handed 1d8 vs men and beasts, silver_sword: one-handed 1d8 vs monsters (steel 1d4 vs monsters that need silver), crossbow: bow 1d8, light_griffin_armour: light 1}
    unit_tiers: {T1: levy and militia, T2: ducal guard and estate men-at-arms, T3: knights errant, T4: none here}
    realm_tiers: {population: {T1: empty hills, T2: rural, T3: rich farmed duchy, T4: great cities}, civil: {T1: kin, T2: lordship, T3: a duchy with officials and tax, T4: empire}, field: {T1: 200, T2: 1500, T3: 5000, T4: 20000}}

content_bounds:
  depicts: [monster hunting and its gore at Witcher 3 level, bargaining and class, violence and death, curses and their human causes, romance and loss among adults, wine and drink]
  excludes: [sexual content in detail]
  notes: "Blood and Wine's tone — beauty and courtesy on top, real cost underneath."

enabled_modules:
  numeric_level_xp: true
  flexible_item_entitlement: true
  mass_battle: true

narrative_theme:
  initial: {tone: "Blood and Wine: sunlit, courteous, wry, with real danger and real cost", style: "concrete, physical, a working witcher's eye; light, simple English"}
  current: {tone: "Blood and Wine: sunlit, courteous, wry, with real danger and real cost", style: "concrete, physical, a working witcher's eye; light, simple English"}
```

## B. The situation

```yaml
premise: "A newly trained Southern Griffin witcher, 18, leaves the chapter's estate below Cellarengo to find ten real missions in post-Beast Toussaint, laid over the real land south and east of Turin."
question: "What kind of witcher does he become before the review — and does the chapter that made him still stand for him when he is done?"
storylines:
  graduation:
    kind: main
    line: "The PC's own record: missions taken, how they ended, what proof he brought, and how the chapter reads it."
    refs: [quests.main_graduation, rights_obligations.graduation_compact, factions.griffin_chapter, npcs.brother_ansel]
  vellori_review:
    kind: side
    line: "House Vellori's new head is deciding whether the Tempered Grasses compact is worth its cost; the graduates' field records are part of her evidence, though no graduate is told so."
    refs: [active_world_pressures.vellori_review, npcs.lady_gisele, npcs.doctor_falque, factions.house_vellori]
  cohort:
    kind: ordinary_life
    line: "The PC's two cohort-mates are on the same road to review, each with their own way of walking it."
    refs: [npcs.leonie_arcand, npcs.tibault_vasse]
  poirino_ponds:
    kind: wrongdoer
    line: "Drownings on the Poirino plateau: some are drowners, one is not."
    refs: [locked_case_truths.poirino_drownings, quests.side_poirino_ponds, active_world_pressures.poirino_drowners, npcs.gaspard_ruffin, npcs.ottavio_brizio, npcs.nella_gai]
  moncalieri_fever:
    kind: wrongdoer
    line: "A 'sweating fever' in Moncalieri's lower town that is not a fever."
    refs: [locked_case_truths.moncalieri_fever, quests.side_moncalieri_fever, active_world_pressures.moncalieri_feeding, npcs.the_ekimmara, npcs.mastro_paride]
  stupinigi_reserve:
    kind: side
    line: "Something is killing the duchess's deer at Stupinigi, and three different parties want three different things from it."
    refs: [locked_case_truths.stupinigi_kills, quests.side_stupinigi, npcs.ser_aubert, npcs.huntsman_ermes, npcs.vinovo_poachers]
  chieri_vines:
    kind: side
    line: "Two Chieri-hill estates in a quarrel over a blighted slope; the blight is real, so is the quarrel, and neither is what the other side thinks."
    refs: [locked_case_truths.chieri_blight, quests.side_chieri_vines, active_world_pressures.chieri_feud, npcs.lord_cortazzone, npcs.dame_isaure, npcs.steward_fulvio]
  false_witcher:
    kind: wrongdoer
    line: "A man with a cat-eye trick and a borrowed medallion is taking witcher work on the plain, and a Carmagnola dealer sells proof to anyone who pays."
    refs: [active_world_pressures.false_witcher, npcs.bastien_roux, npcs.cesco_valfre]
  mandria_leshen:
    kind: wrongdoer
    line: "A leshen woke in the walled woods of La Mandria north of Beauclair after the wood's oldest heart-oaks were felled and sold; the palace steward who sold them keeps it quiet."
    refs: [locked_case_truths.mandria_wood, active_world_pressures.mandria_leshen, npcs.steward_ugolin, npcs.shipwright_barral]
```

### Quests

```yaml
quests:
  main_graduation:
    type: CHAIN
    role: MAIN
    spine:
      question: "Does the PC earn full Griffin recognition — and on what terms — before Day 365?"
      stake_hooks: {griffin_graduate: "his name on the chapter's wall, his own medallion by right, and whatever the chapter will give a graduate it is proud of; failing means the chapter decides what he is"}
      pressure: "the compact's calendar (Day 365); the season's work coming and going; other hunters (knights errant, a false witcher, his own cohort) taking the jobs he does not; House Vellori's review deciding what the chapter can afford to give"
      end: "the graduation review (ending_conditions core): the council's decision and the reward it grants"
    hook: "Ten real missions of a graduate's weight before Day 365, with proof the recorder accepts. More, and better, will be remembered at your review."
    status: active
    objective: "10 or more missions accepted by the chapter (an eligibility floor), then the review at about Day 365"
    children: "each mission the PC takes is its own SHORT or LONG child quest, created when he accepts the work (engine §14.2); a mission counts for the compact only once the chapter accepts it"
  side_poirino_ponds:
    type: SHORT
    role: SIDE
    spine:
      question: "What is drowning people on the Poirino plateau, and who pays for stopping it?"
      stake_hooks: {griffin_graduate: "a paid contract from the reeve and a mission for the record — if the proof holds"}
      pressure: "the drowners' nest grows while the miller's dam stands (poirino_drowners); the widow's grief turns to accusation; the murderer wants the matter closed as drowners"
      end: "the nest is cleared or abandoned, and the PC has a version of what happened that he gives the reeve"
    hook: "Poirino's reeve has posted a contract: drowners in the peschiere, two men lost since midsummer."
    status: blocked
    trigger: "the PC reads a notice board at Poirino, Villanova, Trofarello or Beauclair's Contract Office, or Rosalba Quaglia passes him the news"
    level: 6
  side_moncalieri_fever:
    type: LONG
    role: SIDE
    spine:
      question: "What is the 'sweating fever' in Moncalieri's lower town?"
      stake_hooks: {griffin_graduate: "a dangerous, high-value mission near the duchess's own summer castle — the kind a review remembers"}
      pressure: "the feeding goes on at its own pace (moncalieri_feeding); the watch, the charm-seller and the lower town each act on their own belief about it"
      end: "the feeding stops (killed, driven out, or bargained away) or the PC leaves it unsolved"
    hook: "Moncalieri's lower town is talking about a sweating fever; the watch has closed two houses."
    status: blocked
    trigger: "the PC is in Moncalieri or Beauclair and hears the talk, or Doctor Falque mentions it at the chapter"
    level: 9
  side_stupinigi:
    type: SHORT
    role: SIDE
    spine:
      question: "What is killing the duchess's deer at Stupinigi, and whose answer wins?"
      stake_hooks: {griffin_graduate: "a contract from the ducal huntsman, and a chance to be seen by the court — or by a knight who wants the same kill"}
      pressure: "the killer keeps hunting; Ser Aubert wants the trophy for his own name; the poachers want the reserve's attention anywhere but on them"
      end: "the killer is dealt with, by the PC or someone else, and the huntsman pays whoever he credits"
    hook: "The ducal huntsman at Stupinigi wants a witcher to look at some kills before the hunting season opens."
    status: blocked
    trigger: "the PC reads the Contract Office board, or passes through Nichelino, Candiolo, Vinovo or None"
    level: 7
  side_chieri_vines:
    type: SHORT
    role: SIDE
    spine:
      question: "What is killing the vines on the slope between Riva and Andezeno?"
      stake_hooks: {griffin_graduate: "a vintner's contract in the richest season, and two noble estates who will each remember which side he seemed to take"}
      pressure: "the archespore bed spreads by its own season; the feud between the estates escalates (chieri_feud) whatever the PC finds"
      end: "the bed is burned out, and the PC has told one or both estates what he believes"
    hook: "Lord Cortazzone of Riva presso Chieri offers good crowns to a witcher who can name what is rotting his best Freisa slope."
    status: blocked
    trigger: "the PC reads a board at Chieri or Beauclair's Contract Office, or passes through the Chieri hills"
    level: 5
```
```yaml

rights_obligations:
  graduation_compact:
    type: contract
    parties: [pc, griffin_chapter]
    state: {terms: "the PC holds provisional status, chapter lodging when at the estate, and library use; he owes 10 missions the chapter accepts within Day 365, each reported to Brother Ansel with proof (see REPORT: a contract closes by report in one of two modes — shipped back or brought back); the review falls due at about Day 365, the first year out being the proving period: 10 accepted missions is an eligibility floor, not a trigger, and the review is not held materially before one year however early the count is reached; when due, Severac holds it within ten days of the PC asking; the council decides", status: "active", due: "Day 365"}
  atlas_loan:
    type: loan
    parties: [pc, griffin_chapter]
    state: {terms: "Brother Ansel's field atlas, to be returned at the review", status: open, due: "at the review"}
  gear_issue:
    type: duty
    parties: [pc, griffin_chapter]
    state: {terms: "the provisional medallion stays chapter property until recognition; field gear is his own", status: open, due: "at the review"}
active_commitments: [graduation_compact, atlas_loan, gear_issue]
```

## C. People

```yaml
npcs:
  master_ysolde:
    name: Master Ysolde Ferrand
    job: Griffin witcher, Sign and theory master of the chapter
    belongs: [griffin_chapter]
    gender: woman
    character: "precise, dry, patient with questions, impatient with excuses; laughs rarely and properly; old-way mutation, 70s but looks 45"
    in_disorder: neither
    state: {position: the chapter estate below Cellarengo, plan: "teach the two younger trainee groups; write up the year's Sign records for Falque", due: "Day 30", routines: {teaching: "mornings in the yard"}}
    drives: {wants: "her Tempered Grasses students to prove a gentler mutation loses nothing in the Signs", fears: "Vellori turning the chapter into a laboratory", loyalties: [the chapter, her students]}
    relationships:
      pc:
        tie: "his Sign master for eight years"
        attitude: "fond, demanding"
        credit: ["his control of Signs is the best she has taught in twenty years"]
        grievance: []
        bond: {history: "taught him Aard on the pantry shelves he broke; sat up with him through the mutation fever", means: "proof her method works; a student she likes more than she shows", habits: "calls him 'boy' in the yard and by name at table; corrects his Signs with two fingers on his wrist", wants: "that he writes to her about every Sign problem he meets in the field", unsaid: "she worries his care makes him slow when speed would save him"}
    knowledge: {facts: {review: "how the council weighs; she will not tell him"}, channels: [chapter, letters, Falque]}
    capability: {level: 15, skills: {signs: T3, swordsmanship: T2, magical_theory: T3}}
  brother_ansel:
    name: Brother Ansel Morvan
    job: chapter recorder and librarian; lay scholar of the Cult of Lebioda
    belongs: [griffin_chapter, cult_of_lebioda]
    gender: man
    character: "careful, gentle, immovable on what counts as proof; keeps every receipt; likes the PC's drawings of tracks"
    in_disorder: suffers
    state: {position: the chapter estate, plan: "record each graduate's missions as they come in; check one plain-village attestation by letter each month", due: "Day 30"}
    drives: {wants: "a record no one can question", fears: "the chapter's word becoming cheap, as other schools' did", values: [truth, order]}
    relationships:
      pc: {tie: "his recorder and old library master", attitude: "kindly, strict", credit: ["returns books, draws good track sketches"], grievance: []}
    knowledge: {facts: {forged_proofs: "has heard that a Carmagnola dealer sells monster parts; does not yet know of forged attestations"}, channels: [chapter, letters, Cult of Lebioda clergy]}
    capability: {skills: {records: T2, monster_lore_books: T2}}
  master_severac:
    name: Master Orlan Severac
    job: head of the Toussaint Griffin Chapter
    belongs: [griffin_chapter]
    gender: man
    character: "slow-spoken, shrewd, a politician in a witcher's coat; old-way mutation; values the chapter's independence above any one witcher"
    in_disorder: neither
    state: {position: the chapter estate, plan: "keep House Vellori's funding without giving the House control; ride to Beauclair to meet Lady Gisèle; when the graduation review falls due at about Day 365, hold it within ten days of the graduate asking — the council does not hold a ready graduate back for its own politics", due: "Day 45 Beauclair"}
    drives: {wants: "the chapter to outlast Vellori's moods and be respected by the court", fears: "being owned", loyalties: [the chapter]}
    relationships:
      pc: {tie: "chapter head", attitude: "measuring", credit: [], grievance: []}
    knowledge: {facts: {vellori_review: "knows Lady Gisèle is reviewing the compact; does not know she means to use the graduates' records"}, channels: [chapter, court contacts, Vellori]}
    capability: {level: 17, skills: {swordsmanship: T3, signs: T2, diplomacy: T2}}
  corentin_abelard:
    name: Corentin Abelard
    job: quartermaster, retired Griffin
    belongs: [griffin_chapter]
    gender: man
    character: "difficult: tight-fisted, petty about gear, counts every bolt; knows gear better than anyone alive; thinks Tempered Grasses is soft"
    in_disorder: neither
    state: {position: the chapter estate, plan: "audit the stores for Vellori's clerks", due: "Day 20"}
    drives: {wants: "gear returned and paid for", fears: "the chapter paying for graduates' mistakes", values: [thrift]}
    relationships:
      pc: {tie: "quartermaster", attitude: "grudging", credit: [], grievance: ["broke a practice crossbow's stock two years ago"]}
    knowledge: {facts: {}, channels: [chapter]}
    capability: {level: 12, skills: {smithing_and_repair: T2, swordsmanship: T2}}
  margot_delisle:
    name: Margot Delisle
    job: chapter steward and cook
    belongs: [griffin_chapter]
    gender: woman
    character: "brisk, warm with food and sharp with boots; knows every carter and price on the plateau"
    in_disorder: suffers
    state: {position: the chapter estate, plan: "lay in winter stores; send a letter with Rosalba to her son in Carmagnola", due: "Day 7"}
    drives: {wants: "her son out of debt", fears: "winter prices", loyalties: [the chapter household]}
    relationships:
      pc: {tie: "steward who has fed him since he was ten", attitude: "warm", credit: ["he carries the flour sacks without being asked"], grievance: []}
    knowledge: {facts: {son: "her son Davide is a carter in Carmagnola and owes money to Ser Lapo"}, channels: [Rosalba, market days]}
    capability: {}
  leonie_arcand:
    name: Léonie Arcand
    job: Southern Griffin graduate, same cohort
    belongs: [griffin_chapter]
    gender: woman
    character: "quick, funny, reckless with her own skin, careful with others'; better sword than him, worse Signs; wants the road more than the record"
    in_disorder: neither
    state: {position: the chapter estate, plan: "leave on Day 3 with a vintner's convoy to San Damiano d'Asti; take whatever work comes along the Asti road", due: "Day 3", later: "the Silver Salamander at the midwinter fair (about Day 95); at midsummer (about Day 280) she means to take the road out of Toussaint unless something gives her a reason to stay"}
    drives: {wants: "to see more than Toussaint", fears: "dying unremembered", loyalties: [the PC, the cohort]}
    relationships:
      pc:
        tie: "cohort-mate and closest friend; they were together for a summer and parted friends"
        attitude: "close, teasing"
        credit: ["pulled her out of the nekker tunnel in their last training hunt"]
        grievance: []
        bond: {history: "eight years of the same yard, the same fevers, one summer as lovers", means: "the one person she does not have to perform for", habits: "races him to the well every morning; calls him by his worst training nickname", wants: "that they meet at the Silver Salamander in Beauclair at the midwinter fair each year", unsaid: "she half hopes he will ride with her and will not ask"}
    knowledge: {facts: {}, channels: [letters via Rosalba, chapter]}
    capability: {level: 7, skills: {swordsmanship: T2, signs: T1, monster_lore: T1, alchemy: T1}}
  tibault_vasse:
    name: Tibault Vasse
    job: Southern Griffin graduate, same cohort
    belongs: [griffin_chapter]
    gender: man
    character: "ambitious, methodical, polite, keeps a ledger of his own missions; wants the best review the chapter has ever given and says so"
    in_disorder: neither
    state: {position: the chapter estate, plan: "take only contracts posted at Beauclair's Contract Office, for the visibility; report each with sealed attestations", due: "Day 5 Beauclair", later: "from Day 270: if his record is not the cohort's best, takes the Canale forktail alone (about Day 280)"}
    drives: {wants: "to be the chapter's first 'exceptional' graduate", fears: "being outshone by the PC, whom he thinks more talented", loyalties: [himself, the chapter]}
    relationships:
      pc: {tie: "cohort rival", attitude: "friendly, competitive", credit: [], grievance: ["the PC beat him in the final theory examination"]}
    knowledge: {facts: {}, channels: [Contract Office, chapter]}
    capability: {level: 7, skills: {swordsmanship: T1, signs: T1, monster_lore: T2, alchemy: T2}}
  rosalba_quaglia:
    name: Rosalba Quaglia
    job: carter on the Carmagnola–Poirino–Chieri round
    belongs: []
    gender: woman
    character: "loud, cheerful, gossip-rich, honest about prices; halfling"
    in_disorder: suffers
    state: {position: "the Poirino plateau, on her round", plan: "Poirino market each Thursday, Chieri each Saturday, the chapter every second Monday with flour and letters", due: "Day 1", routines: {work_source: {pace: "every second Monday at the chapter and market days in towns: passes on posted jobs and talk", kinds: [notices she has seen, village talk, letters], carries_reports: "carries shipped-back reports and proof to the chapter/issuers on her round — one of the two closing modes (the other is the witcher bringing the report and proof back in person); proof required either way"}}}
    drives: {wants: "a second mule", fears: "the Poirino road at dusk", loyalties: [her customers]}
    relationships:
      pc: {tie: "the carter who brings the chapter's flour", attitude: "friendly", credit: [], grievance: []}
    knowledge: {facts: {poirino: "two lost at the ponds since midsummer; the reeve has a contract up"}, channels: [roads, markets]}
    capability: {}
  hugues_sarrazin:
    name: Hugues Sarrazin
    job: clerk of the Beauclair Contract Office on the Gran'place
    belongs: [ducal_court]
    gender: man
    character: "dry, precise, fair; takes a tenth of every posted fee from the client, never from the witcher"
    in_disorder: suffers
    state: {position: Beauclair, the Contract Office, plan: "post and file contracts; keep a list of who took what", due: "Day 1", routines: {work_source: {pace: "new postings weekly; more in harvest and spring, few in winter", kinds: [estate contracts, town contracts, ducal requests], closes_by: "a contract taken here closes by report in one of two modes — shipped back (report and proof sent back by courier/post to the issuer) or brought back (the witcher returns in person with the proof); proof required either way"}}}
    drives: {wants: "contracts closed, complaints few", fears: "the duchess's chamberlain asking why a posted job went bad"}
    relationships: {}
    knowledge: {facts: {roux: "has had a complaint from Vigone about 'a witcher' who took half and left"}, channels: [the office, the court]}
    capability: {}
  lady_gisele:
    name: Lady Gisèle de Vellori
    job: head of House Vellori
    belongs: [house_vellori]
    gender: woman
    character: "cool, exact, grieving in private; a merchant's mind in a noble's gown; fair if shown numbers"
    in_disorder: suffers
    state: {position: "the Vellori palazzo in Beauclair", plan: "review the Griffin compact; require Falque's report by Day 260", due: "Day 60"}
    drives: {wants: "the House solvent and respected after her uncle's death", fears: "paying for a dead man's hobby", values: [measurable returns]}
    relationships:
      master_severac: {tie: "partner by compact", attitude: "wary", credit: [], grievance: []}
    knowledge: {facts: {}, channels: [Falque, her clerks, the court]}
    capability: {}
  doctor_falque:
    name: Doctor Amaury Falque
    job: House Vellori's chief physician and alchemist; mutation follow-ups
    belongs: [house_vellori]
    gender: man
    character: "curious, kind to patients, cold to theories; collects samples like a magpie"
    in_disorder: neither
    state: {position: "Vellori laboratory in Beauclair; visits the chapter monthly", plan: "gather field samples and injury notes from the graduates for his report to Lady Gisèle; keep his Lingotto specimen cellar secret (locked_case_truths.lingotto_cellar)", due: "Day 25 at the chapter; Day 128 night the Lingotto breakout"}
    drives: {wants: "data that proves the program", fears: "losing his laboratory", loyalties: [the program, Lady Gisèle]}
    relationships:
      pc: {tie: "his physician since the mutation", attitude: "friendly", credit: [], grievance: []}
    knowledge: {facts: {moncalieri: "has heard of a 'fever' in Moncalieri and suspects it is no fever"}, channels: [Vellori, chapter visits]}
    capability: {skills: {medicine: T3, alchemy: T3}}
  gaspard_ruffin:
    name: Gaspard Ruffin
    job: miller south of Poirino
    belongs: []
    gender: man
    character: "proud of his new mill, deaf to complaints, not cruel"
    in_disorder: neither
    state: {position: "his mill on the Rio Stellone south of Poirino", plan: "grind the harvest; refuse to open the dam", due: "if asked to open the dam: refuses unless paid or ordered by the reeve"}
    drives: {wants: "his mill to pay off its cost", fears: "debt"}
    relationships: {}
    knowledge: {facts: {}, channels: [Poirino market]}
    capability: {}
  ottavio_brizio:
    name: Ottavio Brizio
    job: hemp farmer near Poirino
    belongs: []
    gender: man
    character: "affable, sweaty, helpful to strangers; desperate under it"
    in_disorder: thrives
    state: {position: "his farm on the Poirino–Villanova lane", plan: "help with the drowner hunt; comfort the widow; push for the contract to be paid and closed", due: "when a witcher arrives at Poirino: offers to guide him to the ponds"}
    drives: {wants: "the matter closed as drowners", fears: "the noose"}
    relationships:
      nella_gai: {tie: "brother-in-law (his late wife's brother was Matteo)", attitude: "solicitous", credit: [], grievance: []}
    knowledge: {facts: {killing: "killed Matteo"}, channels: [Poirino]}
    capability: {level: 2}
  nella_gai:
    name: Nella Gai
    job: widow of Matteo Gai; keeps hens and a stall at Poirino market
    belongs: []
    gender: woman
    character: "sharp, grieving, distrustful of officials and of witchers who take money for drowners"
    in_disorder: suffers
    state: {position: "Poirino", plan: "find out who Matteo went to see that night", due: "Day 20 asks the reeve again"}
    drives: {wants: "the truth about Matteo", fears: "losing the house"}
    relationships: {}
    knowledge: {facts: {matteo: "went out to 'collect what is owed'"}, channels: [Poirino market]}
    capability: {}
  the_ekimmara:
    name: unknown (a lesser vampire, ekimmara)
    job: none
    belongs: []
    gender: unknown
    character: "a starved animal's caution with a vampire's patience"
    in_disorder: thrives
    state: {position: "the old ossuary under Moncalieri's lower town", plan: "feed every few nights on sleepers in riverside houses; flee upriver if hunted hard", due: "Day 2 night; then every 3 nights"}
    drives: {wants: "blood, quiet", fears: "fire, silver, crowds awake"}
    relationships: {}
    knowledge: {facts: {}, channels: []}
    capability: {level: 9, notes: "ekimmara per The Witcher 3: vampire oil and Black Blood work; Igni effective; heals fast"}
  mastro_paride:
    name: Mastro Paride
    job: charm-seller in Moncalieri lower town
    belongs: []
    gender: man
    character: "sincere believer in his wares, kind, a little greedy"
    in_disorder: thrives
    state: {position: "Moncalieri lower town", plan: "sell fever wards; keep his ledger", due: "Day 2 market; then every 7 days"}
    drives: {wants: "to help and be paid for it"}
    relationships: {}
    knowledge: {facts: {ledger: "a house-by-house ledger of sales and later 'fever' cases; he thinks it proves his wards fail only where people buy late"}, channels: [the lower town]}
    capability: {}
  watch_sergeant_dora:
    name: Sergeant Dora Belcour
    job: sergeant of the Moncalieri watch
    belongs: [ducal_court]
    gender: woman
    character: "tired, decent, overruled; believes it is fever because the physician said so"
    in_disorder: suffers
    state: {position: "Moncalieri", plan: "close fever houses; ask Beauclair for help if a third dies", due: "on a third death"}
    drives: {wants: "her street safe", fears: "the knights burning her street"}
    relationships: {}
    knowledge: {facts: {}, channels: [watch, physician]}
    capability: {level: 4}
  ser_aubert:
    name: Ser Aubert de Montfaucon
    job: knight errant
    belongs: [knights_errant]
    gender: man
    character: "brave, vain, honourable in his own way; thinks witchers are useful servants"
    in_disorder: neither
    state: {position: "the hunting lodge at Stupinigi", plan: "hunt the Stupinigi beast alone for his name; keep witchers off it", due: "Day 18 rides into the northern woods (the wrong ones)"}
    drives: {wants: "a deed for the tourney rolls", fears: "ridicule"}
    relationships: {}
    knowledge: {facts: {}, channels: [the lodge, the court]}
    capability: {level: 8, skills: {swordsmanship: T2, riding: T2}}
  huntsman_ermes:
    name: Ermes Baudin
    job: ducal huntsman at Stupinigi
    belongs: [ducal_court]
    gender: man
    character: "practical, weathered, wants the problem gone before the court comes to hunt"
    in_disorder: suffers
    state: {position: "the lodge at Stupinigi", plan: "keep the deer losses from the court while the keepers try; post a witcher contract at the Contract Office when they fail; pay whoever brings proof", due: "Day 12 contract posted"}
    drives: {wants: "the reserve quiet before the duchess's hunt", fears: "the chamberlain"}
    relationships: {}
    knowledge: {facts: {}, channels: [lodge, Contract Office]}
    capability: {}
  vinovo_poachers:
    name: the Vinovo poachers (Gigi Sola and his two cousins)
    job: farm hands and poachers
    belongs: []
    gender: men
    character: "cheerful thieves, scared of the gallows, not killers"
    in_disorder: thrives
    state: {position: "Stupinigi reserve edge at Vinovo", plan: "take a deer a week under the beast's cover; sell venison at Vinovo's tavern", due: "Day 4; then every 7 days"}
    drives: {wants: "meat and coin for winter"}
    relationships: {}
    knowledge: {facts: {}, channels: [Vinovo tavern]}
    capability: {level: 1}
  lord_cortazzone:
    name: Lord Ilario Cortazzone
    job: lord of the Riva estate, vintner
    belongs: [vintners]
    gender: man
    character: "hot-tempered, generous, sure of his own reading of anything"
    in_disorder: suffers
    state: {position: "Riva presso Chieri", plan: "hire a witcher to name the blight; take Andezeno to court if it is salt", due: "Day 1 contract posted"}
    drives: {wants: "his best slope back; to win", fears: "losing face to a woman he thinks is laughing at him"}
    relationships:
      dame_isaure: {tie: "neighbour", attitude: "hostile", credit: [], grievance: ["believes she salted his slope"]}
    knowledge: {facts: {salt: "has seen the salt crust"}, channels: [Chieri, court]}
    capability: {}
  dame_isaure:
    name: Dame Isaure Pessione
    job: lady of the Andezeno estate, vintner
    belongs: [vintners]
    gender: woman
    character: "calm, proud, practical; slow to anger, slow to forgive"
    in_disorder: suffers
    state: {position: "the Chieri hills at Andezeno", plan: "keep Cortazzone's men off her side of the slope; find a lawyer", due: "Day 14"}
    drives: {wants: "her slope and her name", fears: "Cortazzone's friends at court"}
    relationships:
      lord_cortazzone: {tie: "neighbour", attitude: "contemptuous", credit: [], grievance: ["believes he means to seize her slope"]}
    knowledge: {facts: {}, channels: [Andezeno, Chieri]}
    capability: {}
  steward_fulvio:
    name: Fulvio Marchetti
    job: steward of Andezeno
    belongs: [vintners]
    gender: man
    character: "loyal to his lady, spiteful to Riva's steward, frightened now"
    in_disorder: thrives
    state: {position: "the Chieri hills at Andezeno", plan: "keep the salting hidden; urge his lady to fight", due: "if the labourers are questioned: pays them to leave for Asti"}
    drives: {wants: "his lady to win", fears: "being found out"}
    relationships: {}
    knowledge: {facts: {salting: "paid two labourers to salt one Riva row"}, channels: [Andezeno]}
    capability: {}
  bastien_roux:
    name: Bastien Roux
    job: false witcher; deserter
    belongs: []
    gender: man
    character: "charming, cowardly in a real fight, quick with a story; believes he is doing no harm"
    in_disorder: thrives
    state: {position: "the plain between Carignano and Vigone", plan: "take small jobs, half-finish them, show bought proof", due: "Day 14 a new village; then every 2 weeks"}
    drives: {wants: "easy money", fears: "real monsters, real witchers"}
    relationships: {}
    knowledge: {facts: {}, channels: [plain villages, Cesco]}
    capability: {level: 4, skills: {swordsmanship: T1, deception: T2}}
  cesco_valfre:
    name: Cesco Valfrè
    job: dealer in curiosities and monster parts, Carmagnola market
    belongs: []
    gender: man
    character: "genial, cynical; sells to anyone; keeps a box of blank 'attestations' with smudged seals"
    in_disorder: thrives
    state: {position: "Carmagnola, the market arcade (the river plain)", plan: "sell parts and paper; keep clear of the watch", due: "Day 2 market; then every 7 days"}
    drives: {wants: "profit"}
    relationships: {}
    knowledge: {facts: {roux: "sells to Roux"}, channels: [Carmagnola market]}
    capability: {}
  ser_lapo:
    name: Ser Lapo Ghisi
    job: moneylender, Carmagnola
    belongs: []
    gender: man
    character: "polite, exact, remembers every note he witnessed"
    in_disorder: neither
    state: {position: "Carmagnola (the river plain)", plan: "collect; lend", due: "Day 2 market; then every 7 days"}
    drives: {wants: "his notes honoured"}
    relationships: {}
    knowledge: {facts: {note: "witnessed Ottavio Brizio's note for 240 crowns to Matteo Gai"}, channels: [Carmagnola]}
    capability: {}

factions:
  griffin_chapter:
    name: The Toussaint Griffin Chapter
    role: a small southern Griffin school on an old vineyard estate below Cellarengo
    in_disorder: suffers
    state: {position: "the Griffin chapter estate below Cellarengo", members: "4 masters and staff, 3 new graduates, 9 trainees", plan: "keep Vellori funding; hold graduates' reviews as each is ready", due: "Day 45"}
    drives: {wants: "standing in Toussaint, independence from Vellori, graduates who make the Griffin name", fears: "becoming a noble house's laboratory, cheap word", values: [verified work, Sign craft, thrift]}
    relationships:
      house_vellori: {tie: "compact partner", attitude: "dependent, wary", credit: ["decades of funding"], grievance: []}
    knowledge: {facts: {mission_record: "empty at Round 0 for the three new graduates"}, channels: [letters, Rosalba, Falque, court contacts]}
    capability: {}
  house_vellori:
    name: House Vellori
    role: noble and magical patron of the chapter
    in_disorder: suffers
    state: {position: "Beauclair", plan: "review the compact (vellori_review)", due: "Day 60"}
    drives: {wants: "returns on its money and honour after its losses", fears: "ridicule at court"}
    relationships: {}
    knowledge: {facts: {}, channels: [court, Falque]}
    capability: {}
  ducal_court:
    name: The ducal court of Toussaint
    role: rules the duchy from Beauclair; summer castle at Moncalieri
    in_disorder: suffers
    state: {plan: "the duchess's autumn hunt at Stupinigi in the second month; the midwinter fair in Beauclair", due: "Day 50"}
    drives: {wants: "Toussaint seen as safe and gay again after the Beast", fears: "another scandal"}
    relationships: {}
    knowledge: {facts: {}, channels: [watch, knights, clerks]}
    capability: {}
    forces:
      ducal_guard: {commander: the guard's captain, units: {palace_guard: {role: heavy_foot, tier: T2, source: standing, count: 300, condition: steady, marks: 0}, knights: {role: heavy_horse, tier: T3, source: sworn, count: 60, condition: steady, marks: 0}}, supply: {tracking: usage_die, usage_die: d12}, position: Beauclair, orders: "hold the city"}
```

### Pressures

```yaml
active_world_pressures:
  vellori_review:
    name: House Vellori's review of the compact
    origin: "Lady Gisèle de Vellori became head of the house when her uncle died in the Beast's killings; she finds the compact's cost large and its returns unmeasured"
    state: {stage: gathering, note: "she has asked Doctor Falque for a report on the new graduates' field results by Day 260"}
    actors: [npcs.lady_gisele, npcs.doctor_falque, npcs.master_severac]
    trajectory: "a decision near Day 300: keep, cut or end the House's funding of the chapter"
    clock: {segments: 6, filled: 0, pace: "every 40 days while the House audit runs", due: "Day 60", on_fill: "Lady Gisèle decides the compact: kept in full if the graduates' recorded field results and Falque's data show the program works; cut by half if mixed; ended if poor or unmeasured — read from the record, settled, never rolled", stages: {early: 3, late: 3}, signs: {early: "Vellori clerks at the chapter counting stores; Falque asking graduates for field samples", late: "the chapter's council meeting behind closed doors; Severac riding to Beauclair often"}}
    discovered_information: {}
  poirino_drowners:
    name: The drowners' nest in the Poirino ponds
    origin: "Gaspard Ruffin's new mill dam (built last spring) backed the Rio Stellone into three old abandoned peschiere south of Poirino; standing, rotting water and a drowned body drew drowners and they bred"
    state: {nest: "about 8 drowners and a growing brood in the flooded peschiere south of Poirino", note: "they hunt at dusk along the banks"}
    actors: [npcs.gaspard_ruffin]
    trajectory: "the nest grows and spreads to the next ponds while the dam stands"
    track:
      poirino_plateau:
        layer: surface
        direction: destabilising
        pace: "every 2 weeks while the dam stands and the nest is uncleared"
        due: "Day 14"
        on_step: {"-1": "a third person is taken at dusk; the reeve doubles the contract and talks of draining the ponds", "-2": "the ponds near Villanova are taken over; carters stop using the Poirino road at dusk; a water hag joins the nest"}
    discovered_information: {}
  moncalieri_feeding:
    name: The feeding in Moncalieri's lower town
    origin: "an ekimmara that came to Beauclair in the chaos of Dettlaff's attack hid in Moncalieri's riverside ossuary when the city emptied of vampires; it feeds lightly, rarely kills, and is getting bolder"
    state: {victims: "eleven fed on since spring, two dead; the watch calls it a sweating fever"}
    actors: [npcs.the_ekimmara, npcs.mastro_paride, npcs.watch_sergeant_dora]
    trajectory: "it feeds more often as winter shortens the nights' cover less; a death in a known family makes the watch call for the duchess's knights"
    track:
      moncalieri_lower_town:
        layer: undercurrent
        direction: destabilising
        pace: "every 20 days while it feeds"
        due: "Day 20"
        on_step: {"-2": "a watchman's daughter dies; the duchess's knights are sent to burn the 'fever houses'; the ekimmara moves deeper into the ossuary", "-3": "it takes two in a night and is seen; panic in the lower town; it flees upriver toward La Loggia's gravel pits"}
    discovered_information: {}
  chieri_feud:
    name: The Riva–Andezeno feud
    origin: "the blighted slope sits on the boundary between Lord Cortazzone's Riva estate and Dame Isaure's Andezeno estate; each believes the other is to blame"
    state: {stage: "accusations", note: "Cortazzone believes Andezeno salted his slope; Isaure believes Cortazzone plans to claim her slope as 'cleansing'"}
    actors: [npcs.lord_cortazzone, npcs.dame_isaure, npcs.steward_fulvio]
    trajectory: "accusations → a cut road and seized carts → a duel between knights or a lawsuit at court"
    clock: {segments: 4, filled: 1, pace: "every 3 weeks while the slope stays blighted or blame stays unsettled", due: "Day 21", on_fill: "the estates take it to the duchess's court; whoever has a witcher's word on their side brings it, and the witcher is summoned to repeat it", stages: {early: 2, late: 2}, signs: {early: "carts turned back at the boundary; estate men drinking in separate taverns", late: "knights calling on both houses; a challenge read in Chieri's square"}}
    discovered_information: {}
  false_witcher:
    name: The false witcher on the plain
    origin: "Bastien Roux, a deserter with a dyed-eye trick, a stolen Cat medallion and some real sword skill, takes small witcher jobs from Carignano to Vigone, half-finishes them, and buys forged proof from Cesco Valfrè in Carmagnola"
    state: {jobs: "four taken since summer; two left half-done; villages there now pay witchers half up front and never more"}
    actors: [npcs.bastien_roux, npcs.cesco_valfre]
    trajectory: "a half-done job kills someone; witchers' word and prices fall on the whole plain; the chapter's recorder starts doubting attestations from there"
    clock: {segments: 6, filled: 2, pace: "every month while Roux works the plain", due: "Day 30", on_fill: "a village blames 'the witcher' for a death; the plain's reeves post that no witcher is paid without a reeve's own witness, and Brother Ansel stops accepting plain-village attestations without a second proof", stages: {early: 3, late: 3}, signs: {early: "a village that asks the PC to show his eyes up close; a reeve who mentions 'the other witcher'", late: "a broadsheet about a witcher cheat; children throwing stones at a medallion"}}
    discovered_information: {}
  mandria_leshen:
    name: The leshen of La Mandria
    origin: "the heart-oaks felled for the shipwright Odo Barral woke a leshen in La Mandria in late summer (locked_case_truths.mandria_wood)"
    state: {stage: held at the wall}
    actors: [npcs.steward_ugolin, npcs.shipwright_barral]
    trajectory: "its ground grows toward Venaria's edge; livestock, then people"
    clock: {segments: 6, filled: 1, pace: "every 15 days while the leshen is unhunted", due: "Day 114", on_fill: "a keeper or a Venaria child taken inside the town's edge; the court must post a contract for it (above a graduate alone: a master or two witchers)", stages: {early: 3, late: 3}, signs: {early: "livestock taken at Venaria's edge; antlered totems further from the wall", late: "wolves in the town street at dusk; ravens on the palace roofs"}}
    discovered_information: {}
```

### Hidden truth at Round 0

Each `cause` and `evidence` entry below is GM truth. What a person, place or object actually shows the PC is stated as `shows:`; it is never the cause itself.

```yaml
locked_case_truths:
  poirino_drownings:
    cause: "Two different things. (A) The drowners' nest in the flooded peschiere is real and took the first victim, a carter's boy, at midsummer. (B) The second 'victim', Matteo Gai, was killed by his brother-in-law Ottavio Brizio with a blow to the head over a debt Ottavio could not repay; Ottavio put the body in the ponds so it would be counted as drowners."
    prior_events:
      - "last spring: Gaspard Ruffin dams the Rio Stellone for a new mill; three old peschiere flood"
      - "midsummer: the carter's boy taken at dusk by the ponds (drowners)"
      - "late summer: Ottavio owes Matteo 240 crowns borrowed for a failed hemp deal at Carmagnola; Matteo demands it before the harvest"
      - "late summer: Ottavio kills Matteo in his barn with a mallet and carries him to the ponds at night"
      - "the reeve posts a drowner contract for 'two lost'"
    state: {open: true}
    evidence:
      matteo_body:
        shows: "a body recovered from the ponds, gnawed; the skull broken at the back"
        establishes: "a crushing blow from behind; drowner bites came after death (little bleeding at the bites)"
        not_established: "who struck him"
      the_dam:
        shows: "a new mill dam and three flooded ponds that were dry fishponds in living memory"
        establishes: "why the water rose and rotted"
        not_established: "anything about Matteo"
      nella_gai:
        shows: "Matteo's widow; says Matteo went out to 'collect what is owed' the night he vanished and never named the debtor"
        establishes: "Matteo left alive that evening on money business"
        not_established: "who owed him"
      ottavio_barn:
        shows: "a barn with fresh straw over one corner and a mallet washed too clean"
        establishes: "something was cleaned there"
        not_established: "on its own, a crime"
      carmagnola_moneylender:
        shows: "Ser Lapo, a Carmagnola moneylender, knows Matteo lent Ottavio 240 crowns: he witnessed the note"
        establishes: "Ottavio owed Matteo"
        not_established: "the killing"
      cart_track:
        shows: "a farm cart's narrow wheel ruts from Ottavio's lane to the ponds' far bank, made on a wet night"
        establishes: "a cart went to the ponds by the back way"
        not_established: "what it carried"
    routes: ["the body (any trained examiner: witcher, physician, Nadine-type healer)", "the widow, then the moneylender in Carmagnola", "Ottavio's barn and the cart track", "the drowners' nest itself shows only one set of remains near it — the boy's"]
    trajectory: "if no one looks past drowners, the contract is paid as drowners, Ottavio keeps the farm and marries Matteo's widow within the year; if accused without proof, Ottavio swears innocence and the reeve believes the man with land"
    discovered_information: {}
  moncalieri_fever:
    cause: "An ekimmara (lesser vampire) lives in the old riverside ossuary under Moncalieri's lower town since Dettlaff's night. It feeds by night on sleepers and drunks, usually leaving them weak and feverish with two small wounds it closes with its saliva; two died. The 'sweating fever' is its leavings."
    prior_events:
      - "Dettlaff's attack on Beauclair: lesser vampires fled the city in every direction; one went upriver to Moncalieri"
      - "spring: the first 'fever' cases in the lower town"
      - "summer: two deaths; the watch closes houses and burns bedding"
      - "Mastro Paride, a charm-seller, begins selling 'fever wards' (garlic, silver wire, a saint's print) at 5 crowns and believes in them"
    state: {open: true}
    evidence:
      the_victims:
        shows: "pale, feverish people with two small healed marks on the neck or inner arm; they remember nothing or 'a heavy dream'"
        establishes: "blood taken by a mouth, healed afterwards — a vampire's feeding"
        not_established: "which kind, or where it lives"
      ossuary_gate:
        shows: "the old ossuary gate by the river, locked, but its chain greased and its grille bent outward"
        establishes: "something goes in and out"
        not_established: "what"
      gravedigger_tonio:
        shows: "old Tonio, the gravedigger, has seen 'a man walking upside down on the ossuary wall' once and drinks so nobody believes him"
        establishes: "a sighting near the ossuary"
        not_established: "anything a court would accept"
      paride_ledger:
        shows: "Mastro Paride's ledger of ward sales by house; the houses that bought late are the houses hit"
        establishes: "the feeding moves house to house in the lower town, close to the river"
        not_established: "Paride's guilt — he is only selling"
      medallion:
        shows: "the Griffin medallion trembles faintly at the ossuary gate at night"
        establishes: "magic or a monster close"
        not_established: "kind"
    routes: ["the victims and their marks", "Mastro Paride's ledger", "old Tonio", "the ossuary gate and the medallion at night", "watching the river lanes by night"]
    trajectory: "see active_world_pressures.moncalieri_feeding"
    discovered_information: {}
  stupinigi_kills:
    cause: "Three independent things. (A) A young chort has moved into the reserve's southern woods from the hills, driven down by the Beast-era hunts; it kills deer, mostly at night, and has trampled a fence. (B) Poachers from Vinovo take deer too and leave carcasses dressed so they look like 'beast kills', hoping the beast takes the blame. (C) Ser Aubert de Montfaucon wants the beast's head for his name and has paid a huntsman's boy to send any witcher to the wrong woods."
    prior_events:
      - "late summer: chort comes down; the first trampled fence and torn deer"
      - "the Vinovo poachers notice and start taking deer under its cover"
      - "Ser Aubert hears of a 'monster' at Stupinigi and camps at the lodge"
    state: {open: true}
    evidence:
      torn_carcasses: {shows: "deer torn open, horns used, hooves the size of a man's spread hand", establishes: "a big horned beast (chort)", not_established: "that every kill is its"}
      dressed_carcasses: {shows: "deer with clean knife cuts under the 'claw' marks, offal taken", establishes: "people butchered these", not_established: "who"}
      the_boy_piero: {shows: "the huntsman's boy, eager to point the way north", establishes: "nothing on its own", not_established: "that he is paid"}
      tracks_south: {shows: "cloven tracks deep in the soft ground of the southern woods, toward the Sangone", establishes: "where the beast lairs", not_established: ""}
    routes: ["the carcasses (tracking)", "the southern woods' tracks", "Vinovo's tavern, where venison is cheap this autumn", "Ser Aubert's own talk at the lodge"]
    trajectory: "if no one kills it, Ser Aubert finds the chort within the month and is badly hurt or killed by it (he fights alone, by the Code); the poachers carry on until a gamekeeper catches one"
    discovered_information: {}
  chieri_blight:
    cause: "(A) An archespore bed has grown in a wet gully on the slope's lower edge; its spores and roots are what kill the vines, spreading uphill each wet week. (B) Separately, Steward Fulvio of Andezeno, without his lady's knowledge, paid two day-labourers to throw salt on Riva's side once in summer, out of a grudge against Cortazzone's steward; the salt marks are real but small. (C) Dame Isaure honestly knows nothing of the salt and fears Cortazzone will use 'the blight' to claim the slope."
    prior_events:
      - "spring: wet weather; the archespore bed takes root in the gully"
      - "summer: Fulvio's salting, one night"
      - "late summer: dead vines on both sides of the boundary; accusations"
    state: {open: true}
    evidence:
      dead_vines: {shows: "vines dead from the root on both estates, worst near the gully", establishes: "a root killer spreading from below", not_established: "salt"}
      salt_crust: {shows: "a white crust on one row on Riva's side", establishes: "someone salted that row", not_established: "who; that it caused the wider death"}
      the_gully: {shows: "a wet gully with pale pods and a sweet rot smell", establishes: "archespores (to a witcher)", not_established: ""}
      the_labourers: {shows: "two day-labourers in Pessione spending more than a picker earns", establishes: "money from somewhere", not_established: "on their own, the salting"}
    routes: ["the gully (witcher knowledge)", "the vines' roots", "the salt row, then the labourers in Pessione, then Fulvio", "Dame Isaure herself, if asked plainly"]
    trajectory: "see active_world_pressures.chieri_feud; the bed spreads to both estates' best slopes by next summer if not burned"
    discovered_information: {}
```
```yaml

development_threads:
  full_griffin: {direction: "become a full Griffin, recognised by the chapter", origin: "training completed; provisional status", state: "0 accepted missions", status: active}
```

## D. Places

```yaml
locations:
  toussaint:
    name: Toussaint (the duchy)
    conditions: {features: [the real land south and east of Turin, river plain, Chieri hills, Poirino plateau, Roero edge]}
    challenge_band: {min: 2, max: 17, basis: "a rich duchy with monsters in its marshes, hills and ruins, a few dangerous survivors of the Beast, and the rare old terror that is the chapter's masters' work"}
    surface: {baseline: 1, current: 1, tension: 0}
    realm: {population: T3, civil: T3, holder: ducal_court}
    encounters: {hostile: [bandits on harvest roads, wolves, drowners at dusk by water], ordinary: [harvest carts, knights errant, pilgrims, vintners' men]}
  beauclair:
    name: Beauclair
    zone: beauclair
    conditions: {features: ["the ducal city on Turin's site, on the Sansretour (the Po)", the Gran'place and Contract Office, the Vellori palazzo, the Silver Salamander inn, river quays, southern suburbs Lingotto, Mirafiori, Saint Rita]}
    challenge_band: {min: 2, max: 8, basis: "a guarded capital; thieves, cults of fashion, sewer necrophages, the odd curse in a rich house"}
    surface: {baseline: 2, current: 2, tension: 0}
    undercurrent: {baseline: -1, current: -1, tension: 0, sites: [the old sewers, the burned houses from Dettlaff's night], hours: night, nature: "leftovers of the vampires' night: a few hiding things, many nervous people"}
    cover: ducal_court
    encounters: {hostile: [cutpurses, a sewer ghoul pair], ordinary: [a knight's procession, a broadsheet seller, a client looking for a witcher]}
  moncalieri_lower_town:
    name: Moncalieri lower town
    zone: moncalieri_lower_town
    conditions: {features: [the duchess's summer castle on the hill above, riverside lanes, the old ossuary by the river, the ferry]}
    challenge_band: {min: 2, max: 10, basis: "a riverside lower town with a vampire under it"}
    surface: {baseline: 0, current: -1, tension: 0}
    undercurrent: {baseline: -2, current: -2, tension: 0, sites: [the old ossuary, riverside houses], hours: "night", nature: "the ekimmara's feeding"}
    cover: watch_sergeant_dora
    encounters: {hostile: [river drowners at the ferry stairs], ordinary: [the watch closing a house, Mastro Paride selling wards, a funeral]}
  stupinigi:
    name: Stupinigi reserve
    zone: stupinigi
    conditions: {features: [the ducal hunting lodge, woods and meadows to the Sangone, Nichelino, Candiolo, Vinovo, None on its edges]}
    challenge_band: {min: 3, max: 10, basis: "a hunting reserve with a chort, wolves and poachers"}
    surface: {baseline: 1, current: 0, tension: 0}
    encounters: {hostile: [wolves, the chort at night in the southern woods], ordinary: [gamekeepers, Ser Aubert on patrol, deer]}
  the_plain:
    name: the river plain (Carignano, Carmagnola, Vigone)
    zone: the_plain
    conditions: {features: [Carmagnola market (Tuesdays), Carignano ferry, gravel pits and side-channels of the Sansretour, hemp and grain farms]}
    challenge_band: {min: 2, max: 8, basis: "farmland with water monsters and bandits"}
    surface: {baseline: 1, current: 0, tension: 0}
    encounters: {hostile: [drowners in the side-channels, bandits on the Carmagnola road, a foglet in the gravel pits], ordinary: [market carts, Bastien Roux's tales, a reeve with a problem]}
  chieri_hills:
    name: the Chieri hills
    zone: chieri_hills
    conditions: {features: [Chieri town (market Saturdays), Riva presso Chieri and Andezeno estates, Pessione, Castelnuovo Don Bosco, Freisa slopes, hill chapels]}
    challenge_band: {min: 2, max: 8, basis: "vineyard hills; archespores, wraiths at old chapels, estate quarrels"}
    surface: {baseline: 1, current: 1, tension: 0}
    encounters: {hostile: [archespore pods in wet gullies, a nekker warren in an old cellar], ordinary: [harvest pickers, estate men, a vintner offering a tasting]}
  poirino_plateau:
    name: the Poirino plateau
    zone: poirino_plateau
    conditions: {features: [Poirino (market Thursdays), Santena, Trofarello, Villanova d'Asti, Valfenera, hundreds of fish ponds (peschiere), Gaspard Ruffin's mill on the Rio Stellone, mist at dusk]}
    challenge_band: {min: 2, max: 9, basis: "pond country with a growing drowner nest"}
    surface: {baseline: 1, current: 0, tension: 0}
    encounters: {hostile: [drowners at dusk by the ponds, a water hag (later)], ordinary: [fish carts, frog catchers, the reeve's men]}
  roero_edge:
    name: the Roero edge
    zone: roero_edge
    conditions: {features: [Pralormo, Cellarengo, Ferrere, Cisterna d'Asti, Montà, Canale, San Damiano d'Asti, Ceresole Alba, sandy ridges, gullies (rocche), chestnut woods]}
    challenge_band: {min: 2, max: 8, basis: "quiet hill country; arachas and endregas in the gullies, wolves in winter"}
    surface: {baseline: 2, current: 2, tension: 0}
    encounters: {hostile: [an endrega nest in a rocca, winter wolves], ordinary: [chestnut gatherers, Rosalba's cart, the chapter's trainees on a run]}
  chapter_estate:
    name: the Griffin chapter estate below Cellarengo
    zone: roero_edge
    conditions: {features: [an old vineyard estate in a shallow valley, whitewashed walls, a training yard, small infirmary, library, alchemy room, armoury, kitchen, common hall, stables, the chapter's wall of graduates' names], track: "a cart track to Pralormo and Poirino"}
    challenge_band: {min: 0, max: 1, basis: "the PC's home"}
    encounters: {hostile: [], ordinary: [trainees, Rosalba every second Monday, Falque's monthly visit]}
```


## H. Later in the year — causes and truths

Built by Part 0 (hidden reality first, actors on their own timelines): each entry is a cause
and its truth, the people in it and when they act. Hooks, words, evidence, routes and scenes
are the GM's to develop in play. Region entries reach the PC by real channels (a posting, a
letter, talk on the road) or when he goes there; nothing here waits for him.

```yaml
npcs:
  brother_grato:
    name: Brother Grato Bellone
    job: canon of the Moncenisio hospice, wintering at the abbey of Novalesa
    belongs:
    - cult_of_lebioda
    gender: man
    character: old, soft-spoken, stubborn; ashamed of nothing he does and of everything he cannot say
    in_disorder: neither
    state:
      position: the abbey of Novalesa, Susa valley
      plan: carry bread and wine up to the shepherds' huts every third evening; say nothing — the abbot forbade
        it
      due: Day 101 evening; then every 3 days
    drives:
      wants: the two trolls left alone till spring
      fears: the abbot, and men with spears
    knowledge:
      facts:
        trolls: two rock trolls, a mother and her grown son, live in the old huts above Novalesa; they guard the
          abbey's mule-sheds from wolves for his bread; they have killed no one
        bodies: he saw the Bertolo brothers' cart on the ravine track the night of Day 95 and has not put it together
    capability: {}
  bertolo_brothers:
    name: Gioan and Pinot Bertolo
    job: muleteers of Venaus, idle in winter
    belongs: []
    gender: men
    character: hard, careful, well liked in the taverns; Gioan plans, Pinot drinks
    in_disorder: thrives
    state:
      position: Venaus, their father's mule-yard
      plan: let the trolls carry the blame; rob one more rich traveller on the valley road before the thaw, then
        go over the pass in spring
      due: Day 135 dusk on the Novalesa road
    drives:
      wants: money to buy their own mule-train
      fears: the garrison's rope
    knowledge:
      facts:
        murder: robbed and killed the cloth merchant Ercole Fassi and his servant on the Novalesa road Day 95 at
          dusk; threw both down the ravine below the trolls' huts
    capability:
      level: 5
      combat: level 5 and 4, HP 18/16, long knives 1d8, mule-whips; break when one falls
  capitano_vaser:
    name: Capitano Ettore Vaser
    job: captain of the ducal garrison at Susa
    belongs:
    - ducal_court
    gender: man
    character: square, weathered, practical; counts mules and men
    in_disorder: suffers
    state:
      position: the castle, Susa
      plan: post 120 crowns on the Novalesa trolls at Susa castle Day 112, and send the posting down to the Beauclair
        Contract Office (on the board Day 116)
      due: Day 112
    drives:
      wants: the valley road open
      fears: a merchant's guild complaint to the court
    knowledge:
      facts: {}
    capability: {}
  ratcatcher_gros:
    name: Bertin Gros
    job: ratcatcher and dog-catcher, Saint Rita
    belongs: []
    gender: man
    character: cheerful, greedy, brave with rats and nothing else
    in_disorder: thrives
    state:
      position: his yard behind the Saint Rita tanneries
      plan: supply live necrophages to Doctor Falque's cellar at 40 crowns a head; sell the parts of any that die
        to apothecaries
      due: 'Day 128 night: told to recapture what broke out; fails, says nothing'
    drives:
      wants: Falque's money to keep coming
      fears: the watch, and the alghoul
    knowledge:
      facts:
        cellar: has carried six ghouls and an alghoul in nets to the Vellori laboratory annex in Lingotto since
          late summer
    capability:
      level: 3
  mine_master_castagneri:
    name: Bernardo Castagneri
    job: mine-master of the Viù iron mines
    belongs: []
    gender: man
    character: big, grey, proud; loves his son past reason
    in_disorder: neither
    state:
      position: Viù, the mine-master's house above the forges
      plan: chain his son in the old adit each full moon; blame wolves; pay the dead men's families quietly
      due: each full moon (next Day 114, then about every 29 days)
    drives:
      wants: his son alive and the mines his
      fears: the rope for his son
    knowledge:
      facts:
        son: knows Ugo is cursed and what he does at the full moon; does not know who cursed him
    capability: {}
  ugo_castagneri:
    name: Ugo Castagneri
    job: the mine-master's son, overseer of the new shaft
    belongs: []
    gender: man
    character: quick, vain, frightened sick of himself now
    in_disorder: suffers
    state:
      position: Viù
      plan: drink through the days before each full moon; let his father chain him
      due: each full moon
    drives:
      wants: the curse gone and no one to know
      fears: what he does, and the widow Re
    knowledge:
      facts:
        shaft: cut the timbering in the new shaft to pocket the money; it fell Day 68 and killed the forge-hand
          Andrea Re
    capability:
      level: 10
      notes: a werewolf at the full moon per Witcher lore (level 10, HP 32, claws 2d6, heals fast unless silver,
        flees when badly hurt); a man otherwise
  widow_re:
    name: Margherita Re
    job: forge-hand's widow, Viù
    belongs: []
    gender: woman
    character: small, hard, unforgiving; knows her grandmother's words
    in_disorder: suffers
    state:
      position: Viù, a cottage by the forges
      plan: watch the Castagneri house; say nothing
      due: none (incidental)
    drives:
      wants: the man who killed her husband to pay
      fears: nothing she will admit
    knowledge:
      facts:
        curse: cursed Ugo Castagneri at her husband's grave Day 75 with her grandmother's words; did not believe
          it would take; now she does
    capability: {}
  ponte_godling:
    name: Bricco
    job: a godling living under the Ponte del Diavolo at Lanzo
    belongs: []
    gender: unknown
    character: shy, mischievous, older than the bridge's tale; harms no one
    in_disorder: neither
    state:
      position: under the Ponte del Diavolo, Lanzo
      plan: play tricks on night travellers; hide when men come with torches
      due: 'Day 120 night: Lanzo men come to burn out ''the devil under the bridge'''
    drives:
      wants: to be left alone and fed now and then
      fears: fire, dogs
    knowledge:
      facts:
        beast: has seen a great wolf-man run the Stura bank at the full moon, going back up toward Viù
    capability:
      level: 2
  bastian_sobrero:
    name: Bastian Sobrero
    job: truffle hunter of Diano d'Alba
    belongs: []
    gender: man
    character: affable, sweating, generous at the tavern since autumn
    in_disorder: thrives
    state:
      position: Diano d'Alba
      plan: work his dead partner's oaks in the Sinio wood by day only; sell to the Alba merchants
      due: none (incidental)
    drives:
      wants: the best oaks for himself
      fears: the wood at night, and the dead man's wife
    knowledge:
      facts:
        killing: killed his partner Lorenzo Cauda with a truffle spade in the Sinio wood Day 70 over the best oaks;
          buried him under the great oak there
    capability:
      level: 2
  rosina_cauda:
    name: Rosina Cauda
    job: Lorenzo Cauda's wife, Diano d'Alba
    belongs: []
    gender: woman
    character: proud, angry, sure she was left
    in_disorder: suffers
    state:
      position: Diano d'Alba
      plan: tell anyone who asks that Lorenzo ran off to Genoa with a woman
      due: none (incidental)
    drives:
      wants: her husband back to shout at
      fears: being pitied
    knowledge:
      facts:
        dogs: Lorenzo's two truffle dogs never came home either
    capability: {}
  don_pietro_diano:
    name: Don Pietro Ferrero
    job: parish priest of Diano d'Alba
    belongs:
    - cult_of_lebioda
    gender: man
    character: plain, brave, short of money
    in_disorder: suffers
    state:
      position: Diano d'Alba
      plan: write to the Beauclair Contract Office for a witcher for the black dogs of the Sinio wood; the parish
        can find 150
      due: Day 150 (the letter is posted at the office)
    drives:
      wants: his people safe at night
    knowledge:
      facts: {}
    capability: {}
  falconer_bertea:
    name: Ugo Bertea
    job: falconer to the Count of Luserna, Pinerolo
    belongs: []
    gender: man
    character: lean, patient, a climber; despises shepherds
    in_disorder: thrives
    state:
      position: Pinerolo
      plan: climb to the Fenestrelle nest with two men and take the eggs Day 192 at dawn while the pair hunts
      due: Day 192
    drives:
      wants: the Nilfgaardian's 2,000 crowns
      fears: the count learning of it
    knowledge:
      facts:
        buyer: Jonker Aart Vermeulen of Pinerolo pays 2,000 for a live griffin egg
    capability:
      level: 4
  jonker_vermeulen:
    name: Aart Vermeulen
    job: Nilfgaardian collector's agent, lodging at Pinerolo
    belongs: []
    gender: man
    character: polite, exact, indifferent to who gets hurt
    in_disorder: thrives
    state:
      position: Pinerolo, the Corona Grossa
      plan: buy a griffin egg and ride for the south pass before the count hears
      due: Day 192 (the egg in hand)
    drives:
      wants: the egg
    knowledge:
      facts: {}
    capability: {}
  ser_ottorino_valle:
    name: Ser Ottorino Valle
    job: grain merchant, Carmagnola
    belongs: []
    gender: man
    character: smooth, pious in public, buys low
    in_disorder: thrives
    state:
      position: Carmagnola
      plan: after the spring flood, buy the drowned river meadows below Carignano cheap, telling owners the land
        is cursed by the plague dead
      due: Day 190
    drives:
      wants: the river meadows
    knowledge:
      facts: {}
    capability: {}
  steward_ugolin:
    name: Ser Ugolin de Brest
    job: steward of the old ducal palace at Venaria and keeper of La Mandria
    belongs:
    - ducal_court
    gender: man
    character: unknown — not yet met (Round 0)
    in_disorder: suffers
    state:
      position: the palace, Venaria
      plan: keep the oak sale and the dead from the court; hold the wall; take the rest of Barral's money in spring
      due: Day 170 (Barral's crew)
    drives:
      wants: the palace kept up and his place kept
      fears: the court learning of the sale
    knowledge:
      facts:
        sale: sold the oldest oaks of La Mandria's heart to the Beauclair shipwright Odo Barral in late summer to
          keep the half-shut palace; hides the sale from the court as well as the dead
    capability: {}
  shipwright_barral:
    name: Odo Barral
    job: shipwright on the Beauclair river quays
    belongs: []
    gender: man
    character: loud, honest by his own lights, owed his timber
    in_disorder: neither
    state:
      position: his yard on the Beauclair river quays
      plan: send a crew with oxen into La Mandria to drag his three paid-for oaks to the Ceronda landing when the
        Stura rises
      due: Day 170
    drives:
      wants: the oak he paid half for
      fears: losing the barge order
    knowledge:
      facts:
        sale: bought the old heart-oaks of La Mandria from Ser Ugolin in late summer; paid half; the rest on delivery
    capability: {}
```

```yaml
locked_case_truths:
  susa_road:
    cause: (A) Two rock trolls, an old female and her grown son, came down off Rocciamelone after the early snow
      (about Day 90) and took over the abandoned stone shepherds' huts above Novalesa; they take sheep and goats,
      and Brother Grato feeds them for keeping wolves off the abbey's mules; they have killed no one. (B) Separately,
      the Bertolo brothers of Venaus robbed and killed the cloth merchant Ercole Fassi and his servant on the Novalesa
      road at dusk Day 95 and threw them into the ravine under the huts, so the trolls would be blamed.
    prior_events:
    - 'about Day 90: early snow on Rocciamelone; the trolls come down'
    - 'Day 95 dusk: the Bertolos kill Fassi and his servant on the Novalesa road'
    - 'Day 98: shepherds find the bodies in the ravine below the trolls'' huts; troll tracks all round'
    state:
      open: true
    evidence: {}
    trajectory: if no one looks past the trolls, they are hunted and killed and the robberies go on until the Bertolos
      go over the pass in spring; Brother Grato loses his guards and the abbey's mules are taken by wolves
    notes: rock trolls per Witcher lore (level 9 each, large, HP 40, stone hide soak 2, fists 2d6; they talk, badly,
      and bargain for food and drink); the GM develops evidence and routes
    discovered_information: {}
  lingotto_cellar:
    cause: Doctor Falque, short of field data for Lady Gisèle's review and without enough samples from the graduates,
      keeps live necrophages in an old cellar under the Vellori laboratory annex in Lingotto, bought through the
      ratcatcher Bertin Gros, to draw mutagen sources from living tissue. Neither Lady Gisèle nor Master Severac
      knows. On the night of Day 128 the alghoul and two ghouls break the rotten drain grate and get into the old
      Lingotto sewers.
    prior_events:
    - 'late summer: Falque''s first live specimens carried in by Gros'
    - 'Day 128 night: the alghoul and two ghouls break out through the drain'
    - 'Day 129: Falque sends Gros after them; Gros fails and lies that he found them dead'
    state:
      open: true
    evidence: {}
    trajectory: from Day 130 night attacks in Lingotto (a drunk, then a night-soil man, then a family's dog); the
      watch blames leftovers of Dettlaff's night; the Lingotto ward posts a contract at the Contract Office Day
      140 (level 8); whoever traces the drain to the annex holds a fact that could end the compact if it reached
      Lady Gisèle or the court; Falque will plead, then deny, then quietly close the cellar
    notes: 'factions lens: Falque serves the program in a way that could destroy it; the GM develops evidence and
      routes'
    discovered_information: {}
  viu_wolf:
    cause: '(A) Ugo Castagneri, the Viù mine-master''s son, skimped the timbering of the new shaft to pocket the
      money; it fell Day 68 and killed the forge-hand Andrea Re. His widow Margherita cursed Ugo at the grave Day
      75 with her grandmother''s words, and the curse took: at each full moon he becomes a werewolf. His father
      knows and chains him in the old adit, but the chain does not always hold; the dead are blamed on wolves. (B)
      Separately, the godling under Lanzo''s Ponte del Diavolo has played tricks on travellers for decades and harms
      no one; after the killings Lanzo blames ''the devil under the bridge''.'
    prior_events:
    - 'Day 68: the new shaft falls; Andrea Re killed'
    - 'Day 75: Margherita Re curses Ugo at the grave'
    - 'Day 85 full moon: Ugo breaks the chain; sheep killed on the Viù pastures'
    - 'Day 114 full moon: he will break it again (a charcoal-burner on the Viù track) unless something changes'
    state:
      open: true
    evidence: {}
    trajectory: each full moon the chain may fail; a death at Day 114 makes Viù's consul write to Ciriè and the
      Contract Office about 'wolves larger than any' (posting about Day 120); Lanzo men try to burn the godling
      Day 120; if Ugo is killed as a beast, the shaft and the curse stay hidden and the father turns on whoever
      did it; Witcher-lore ways of lifting such a curse exist and are the GM's to develop
    notes: 'M4: two true stories, one wrong link; the GM develops evidence and routes'
    discovered_information: {}
  sinio_dogs:
    cause: '(A) Bastian Sobrero killed his truffle partner Lorenzo Cauda in the Sinio wood above Diano d''Alba Day
      70 over the best truffle oaks and buried him under the great oak; Lorenzo''s two dogs lay down on the grave
      and died there. Lorenzo''s rage holds the place: since about Day 80 a barghest pack (his dogs and what has
      gathered to them) runs the wood at night, and his specter walks under the oak. (B) Separately, the Alba truffle
      merchants know of the ''black dogs'' and post nothing: night fear keeps hunters out and prices high.'
    prior_events:
    - 'Day 70: Sobrero kills Cauda in the Sinio wood'
    - 'about Day 80: the first black dogs at night; a hunter mauled'
    - 'Day 150: Don Pietro''s letter reaches the Contract Office'
    state:
      open: true
    evidence: {}
    trajectory: the pack runs further each month; Sobrero gets bolder by day; if the body is found and given rites
      the pack fades; if only the dogs are killed the specter stays; Rosina learns the truth only if someone finds
      the grave
    notes: barghests per Blood and Wine lore (level 6–8 pack, bound to a cursed or wronged dead); the GM develops
      evidence and routes
    discovered_information: {}
  chisone_griffins:
    cause: (A) The young male griffin Titus drove off the Besso (scarred; it knows the Griffin witcher) roosts
      above the upper Chisone; about Day 165 it pairs with a female from the high peaks and they nest on a cliff
      above Fenestrelle in the upper Chisone valley; eggs about Day 185. (B) Separately, Ugo Bertea, the Count of
      Luserna's falconer, has a Nilfgaardian buyer's offer of 2,000 crowns for a griffin egg and will climb for
      the eggs at dawn Day 192.
    prior_events:
    - 'Day 78: Titus drives the young male griffin off the Besso'
    - 'about Day 165: the Besso male pairs with a female from the high peaks; they nest above Fenestrelle'
    - 'about Day 185: eggs in the Fenestrelle nest'
    - 'Day 192: the egg theft (unless stopped)'
    state:
      open: true
    evidence: {}
    trajectory: 'if the eggs are taken the female hunts the valley in fury: flocks, herders, a Fenestrelle patrol;
      the consuls of Pinerolo and the Fenestrelle garrison post a contract (level 13–14 each: two witchers or a
      master); if the eggs are left, the pair takes only sheep till the young fly'
    notes: griffins per Witcher lore; a Griffin school's own sign; above a graduate alone
    discovered_information: {}
  carignano_flood:
    cause: (A) The spring flood of the Sansretour (Day 185) cuts away the bank below Carignano's walls where the
      plague dead of a century ago were buried; drowners come up into the flooded meadows and a drowned dead rises
      from the old burial ground. (B) Separately, Ser Ottorino Valle of Carmagnola uses the fear to buy the flooded
      meadows cheap; there is no curse on the land beyond the monsters, which can be cleared.
    prior_events:
    - 'Day 185: the flood; the old burial bank cut away'
    - 'Day 188: the first drowned farm-hand; drowners in the meadows at dusk'
    state:
      open: true
    evidence: {}
    trajectory: the meadow owners sell to Valle by Day 200 unless the meadows are cleared; the Carignano commune
      posts a drowner contract Day 190; Sergeant Ghiglione would care about Valle's dealing if shown it
    notes: drowners level 4, drowned dead level 8; the GM develops evidence and routes
    discovered_information: {}
  roero_forktail:
    cause: A forktail (a young male) nests from late spring in the sand cliffs above Canale on the Roero edge, taking
      goats and once a herd-boy's dog; Canale's commune posts it at the Contract Office about Day 270 (level 8,
      at the top of the Roero edge band; above a lone graduate to take safely — two witchers or a master).
    prior_events:
    - 'late spring: the forktail takes the old raven ledge above Canale'
    state:
      open: true
    evidence: {}
    trajectory: Tibault Vasse, if his record is not the best of the cohort by midsummer, takes it alone about Day
      280 and is badly hurt or killed unless someone goes with him; otherwise it takes a child by autumn
    notes: forktail per Witcher lore; the GM develops evidence and routes
    discovered_information: {}
  mandria_wood:
    cause: The leshen woke because Ser Ugolin, short of money to keep the half-shut palace at Venaria, sold the
      oldest oaks of the wood's heart to the Beauclair shipwright Odo Barral in late summer; Michele Gili's crew
      felled three before it woke and took them (Gili and the young man Tonio Bert were the first taken, reported
      at Venaria on Day 61); Ugolin hides the sale from the court as well as the dead; the three trunks still lie
      at the Ceronda landing waiting for the spring water.
    prior_events:
    - 'late summer: Ugolin sells the heart-oaks to Barral; Gili''s crew fells three'
    - 'Day 61: the leshen reported at Venaria — two woodcutters gone in La Mandria since harvest month began,
      wolves seen by day at the keeper''s gate, an antlered totem nailed to an oak at the wood''s edge; Ugolin
      forbids talk of it and has posted nothing'
    - 'Day 170: Barral''s crew goes in for the trunks and is taken — four dead, two ran out at noon'
    state:
      open: true
    evidence: {}
    trajectory: the leshen's ground spreads from the wall toward Venaria's edge through the winter; if Barral's
      crew goes in for the trunks Day 170 it takes them; once a child or a keeper is taken the court can no longer
      call it wolves and must post a contract (above a graduate alone — a master or two witchers); the felling, if
      it comes out, ruins Ugolin
    notes: leshen per Witcher lore; the GM develops evidence and routes
    discovered_information: {}
```

```yaml
locations:
  novalesa:
    name: Novalesa
    zone: toussaint
    conditions:
      features:
      - a village and old abbey at the foot of the Moncenisio road above Susa
      - abandoned stone shepherds' huts on the slope above, a ravine below them
    challenge_band: {min: 2, max: 10, basis: "a mountain village on the pass road; rock trolls (level 9) in the huts above it"}
    surface: {baseline: 1, current: 1, tension: 0}
    encounters: {hostile: [wolves, the rock trolls above the village], ordinary: [mule trains, abbey servants, shepherds]}
  lingotto:
    name: Lingotto
    zone: beauclair
    conditions:
      features:
      - Beauclair's southern suburb of workshops and warehouses
      - the Vellori laboratory annex by the old drain
      - the old Lingotto sewers
    challenge_band: {min: 2, max: 9, basis: "a working suburb over old sewers; escaped necrophages and an alghoul (level 8) in the drains"}
    surface: {baseline: 1, current: 1, tension: 0}
    undercurrent: {baseline: -1, current: -1, tension: 0, sites: [the old Lingotto sewers, the laboratory annex drain], hours: night, nature: "what broke out of Falque's cellar"}
    encounters: {hostile: [ghouls and the alghoul in the sewers at night], ordinary: [workshop hands, carters, the night-soil men]}
  viu:
    name: Viù
    zone: toussaint
    conditions:
      features:
      - iron mines and forges in the southern Lanzo valley
      - the mine-master's house above the forges
      - the old adit
    challenge_band: {min: 2, max: 11, basis: "a mining valley in the Lanzo hills; a cursed werewolf (level 10) at the full moon"}
    surface: {baseline: 1, current: 1, tension: 0}
    encounters: {hostile: [wolves, the werewolf at the full moon], ordinary: [miners, forge hands, mule trains]}
  langhe:
    name: the Langhe and Alba
    zone: langhe
    conditions:
      features:
      - Alba on the Tanaro, its truffle market
      - Diano d'Alba and the Sinio wood of old oaks
      - vine hills south of the Roero
    challenge_band:
      min: 2
      max: 9
      basis: rich vine and truffle hills; old woods, old grudges
    surface:
      baseline: 1
      current: 1
      tension: 0
    encounters:
      hostile:
      - wolves in winter
      - black dogs in the Sinio wood at night
      ordinary:
      - truffle hunters with dogs
      - wine carts
      - the Alba market
  val_chisone:
    name: Pinerolo and the Val Chisone
    zone: val_chisone
    conditions:
      features:
      - Pinerolo at the valley mouth, the Count of Luserna's town
      - Fenestrelle and its garrison up the valley
      - high cliffs and pastures under the peaks
    challenge_band:
      min: 2
      max: 14
      basis: a mountain valley with griffins on the high cliffs
    surface:
      baseline: 1
      current: 1
      tension: 0
    encounters:
      hostile:
      - wolves
      - a griffin over the high pastures
      ordinary:
      - shepherds
      - garrison patrols
      - mule trains to the passes
  la_mandria:
    name: Venaria and La Mandria
    zone: toussaint
    conditions:
      features:
      - Venaria and its old ducal palace north of Beauclair (10 km)
      - the walled woods of La Mandria, the duchess's old hunting park
      - the Ceronda landing on the Stura, where the three felled heart-oaks lie
    challenge_band: {min: 2, max: 14, basis: "a walled royal wood with an ancient leshen in its heart — above a graduate alone (a master or two witchers)"}
    surface: {baseline: 1, current: 0, tension: 0}
    undercurrent: {baseline: -2, current: -2, tension: 0, sites: [the wood's heart, the broken wall], hours: "dusk and night", nature: "the leshen's ground, spreading toward Venaria's edge"}
    encounters: {hostile: [wolves by day at the keeper's gate, the leshen in the wood's heart], ordinary: [palace keepers, woodcutters, ducal riders]}
```

### Ending conditions

```yaml
ending_conditions:
  core_conditions:
    - "graduation review: held at about Day 365 whatever the count (the first year out is the proving period; 10 accepted missions is an eligibility floor, not a trigger, and the review is not held materially before one year); when due, the council sits within ten days of the PC asking; the chapter council (Severac, Ferrand, Ansel, Abelard) decides from the record (see GRADUATION below); then continue | extend (engine §14.3, §16.8)"
  hidden_conditions:
    - "the chapter loses House Vellori's funding (vellori_review on_fill: ended) — the chapter still holds the review, but what it can give shrinks, and Severac may close the estate's research wing"
  closed: []
```

```text
GRADUATION  hidden GM procedure; never shown as numbers or a score in play
RECORD      Brother Ansel keeps factions.griffin_chapter.knowledge.facts.mission_record:
  one line per mission the PC reports: what, where, client, outcome, proof brought,
  accepted or not and why
ACCEPT      the recorder accepts a mission when: it was real paid or properly requested
  witcher work · of a graduate's weight: its level no more than 2 below the PC's
  level when he took it (smaller work still pays and is worth doing, and goes in
  the record as such, but is not counted) · it reached an end (done, failed
  honestly, or abandoned for a real reason) · the PC did it himself in the main, or
  shared it with another witcher (a cohort-mate, a master) and both sides agree it
  goes on his record; the same for work he passed to a master or did under one ·
  proof he can check: a trophy or
  sample he can identify, a sealed or witnessed client attestation, a written
  report with track sketches, or a witness he
  can reach; a forged or unverifiable proof → not accepted (rumour of it reaches the
  council); a failure done properly is accepted
REPORT      a mission is reported to Brother Ansel (and, for Contract Office work, to
  the issuer) in one of two closing modes, proof required either way: SHIPPED
  BACK — the report and proof are sent back by courier or post to the chapter/
  issuer; or BROUGHT BACK — the witcher returns in person with the proof. Level
  qualification is as in ACCEPT above either way.
WEIGH       at the review each council member weighs the record from their own drives
  (factions.griffin_chapter, npcs.*): Severac — the chapter's standing and
  independence; Ferrand — skill, judgement, Sign craft; Ansel — honest records and
  proof; Abelard — cost, gear, risk to the chapter; read, never rolled; each mission
  counts by: real danger against the PC's level then · how it ended · what it left
  (people alive, a curse lifted, a nest cleared, a harm made) · what it did for the
  chapter's name in Toussaint · what Vellori gained (samples, field data to Falque)
  · more missions widen the record, never replace quality
DECIDE      the council's view → one band:
  not yet (under 10, or a record the council will not sign) → the council decides
    from its interests: a fourth provisional year, a reduced recognition (journeyman
    of the chapter, no school rights), or release from the chapter
  recognised → full Griffin: medallion by right, chapter lodging and library, the
    right to take students later
  commended → as recognised + a chapter-forged Griffin armour set (T2) + Vellori
    laboratory access for alchemy
  distinguished → as commended + a chapter-forged silver sword (T2) + a standing
    Vellori retainer (paid field work, about 300 crowns a season) + the title
    Fellow of the Chapter
  exceptional → as distinguished + one piece of the old enhanced Griffin set (T3)
    from the chapter's vault + Severac's letter to the duchess (an audience; a
    knight errant may ask the PC to ride with him)
  Vellori's funding (vellori_review) caps the gear and the retainer: cut → T2 gear only,
    no retainer; ended → recognition and title only
```

## E. Player

```yaml
player:
  identity:
    name: "[UNASSIGNED]"
    age: 18
    origin: "born somewhere he barely remembers; at the chapter since he was ten"
    history:
      - "taken to the chapter at ten; Tempered Grasses mutation at thirteen; eight years of training"
      - "graduated this summer with the best Sign control and theory marks of his cohort"
      - "supervised hunts only: a nekker tunnel (where he pulled Léonie out), a shrine wraith, two drowner ponds"
  appearance: "[UNASSIGNED]"
  archetype: Southern Griffin witcher (Tempered Grasses), provisional graduate
  job: witcher
  belongs: [griffin_chapter]
  gender: man
  character: "careful, curious, draws what he sees; prefers controlled Signs to force; practical rather than courtly"
  status: "provisional graduate; 0 accepted missions; day 0 of the compact"
  starting_activity: "the morning after graduation week at the chapter estate; Léonie leaves on Day 3, Tibault on Day 5; Rosalba's cart comes on Day 1 with flour, letters and news; the PC is free to go where he likes"

  skills:
    signs: {class: ELITE, tier: T2, evidence: 0, class_source: "Griffin school under Master Ferrand", abilities: ["Aard, Igni, Yrden, Quen, Axii at a full Griffin's strength"]}
    swordsmanship: {class: ELITE, tier: T1, evidence: 0, class_source: "Griffin school", abilities: []}
    monster_lore: {class: ELITE, tier: T2, evidence: 0, class_source: "Griffin school and library", abilities: []}
    tracking: {class: ELITE, tier: T1, evidence: 0, class_source: "Griffin school", abilities: []}
    alchemy: {class: ELITE, tier: T1, evidence: 0, class_source: "Griffin school", abilities: []}
    field_medicine: {class: NORMAL, tier: T1, evidence: 0, class_source: , abilities: []}
    crossbow: {class: NORMAL, tier: T1, evidence: 0, class_source: , abilities: []}
    magical_theory: {class: ELITE, tier: T2, evidence: 0, class_source: "Master Ferrand", abilities: []}
  traits: ["witcher mutations (Tempered Grasses): long life, sterility, cat's eyes in the dark, toxin and disease resistance, potion tolerance, fast recovery", "less raw strength, speed and toughness than an old-way witcher of the same level"]
  expertise:
    established: [witcher monster lore, Signs and wards, tracking and field investigation, witcher alchemy, field medicine]
    limitations: [no veteran judgement yet, no court manners beyond the basics, no law, no expertise outside the witcher's trade]
  growth_period: {opened: 0, credited: []}
  progression:
    system: numeric_level_xp
    state: {level: 7, xp: 0}
  item_points: {rank: commoner, basis: "a new graduate with no steady income yet"}

  condition:
    hp: full
    mp: full
    conditions: []
    nerve: {baseline: 1, current: 1, tension: 0}
    fatigue: rested
    last_rest: "the night before Day 0, chapter lodging"
  equipment:
    - {item_id: steel_sword, name: steel sword, type: weapon, capability_domain: "men and beasts", condition: serviceable, special_properties: [], tier: T1, abilities: []}
    - {item_id: silver_sword, name: silver sword, type: weapon, capability_domain: "monsters", condition: serviceable, special_properties: [], tier: T1, abilities: []}
    - {item_id: crossbow, name: compact crossbow, type: ranged weapon, capability_domain: "short-range shots, water and flying targets", condition: serviceable, special_properties: [], tier: T1, abilities: []}
    - {item_id: griffin_armour, name: light Griffin field armour, type: light armour, capability_domain: protection, condition: serviceable, special_properties: [], tier: T1, abilities: []}
    - {item_id: medallion, name: Griffin medallion (provisional), type: witcher medallion, capability_domain: "senses magic and monsters near", condition: serviceable, special_properties: ["the chapter's provisional mark on the back"], tier: T1, abilities: []}
    - {item_id: field_kit, name: field kit, type: tools, capability_domain: "upkeep, travel, notes", condition: serviceable, special_properties: [whetstone, oil cloths, rope, flint, waterskin, sketchbook and charcoal, alchemy set], tier: T1, abilities: []}
    - {item_id: atlas, name: "Brother Ansel's field atlas of Toussaint (borrowed)", type: book, capability_domain: "maps and monster notes by district", condition: serviceable, special_properties: ["owned by the chapter library"], tier: T1, abilities: []}
  money: 120
  resources:
    potions: {name: "basic potions (Swallow, Cat, Thunderbolt)", tracking: usage_die, usage_die: d6}
    oils: {name: "blade oils (necrophage, beast)", tracking: usage_die, usage_die: d6}
    bombs: {name: "bombs (Grapeshot, Dancing Star)", tracking: exact, count: 3}
    bolts: {name: crossbow bolts, tracking: exact, count: 20}
    rations: {name: travel rations, tracking: usage_die, usage_die: d8}
  routines: {}
  fighting_style: []
  knowledge:
    facts:
      compact: "10 accepted missions within Day 365, with proof Brother Ansel can check; only work of a graduate's weight counts, alone or shared with the other side's agreement; the review falls due at about Day 365 — the first year is the proving period and 10 is a floor, not a trigger; more and better count at the review"
      cohort: "Léonie leaves Day 3 for the Asti road; Tibault heads to Beauclair's Contract Office Day 5"
      roads: "the land and distances in the atlas: Beauclair a half-day's ride, Poirino half a day on foot, Chieri a day"
    channels: [Rosalba's cart, notice boards, the Contract Office, letters, the chapter, inns]
```

## F. Opening

```yaml
world_state:
  location: chapter_estate
  time:
    season: early autumn (harvest)
    day_index: 0
    date: "Day 0 of the compact; harvest month"
    clock_minutes: 420
    daypart: morning
    precision: exact
  environment: {weather: "clear, warm days, cool nights, first autumn rain due within the week", season_effects: "harvest roads busy; carts and pickers everywhere; inns full"}
  material_history:
    - "Blood and Wine is over: the Beast of Beauclair's killings and the vampire Dettlaff's attack on Beauclair happened about a year and a half ago; the city has rebuilt"
    - "House Vellori's old head died in the Beast's killings; his niece Lady Gisèle leads the house"
    - "the chapter's three new graduates (the PC, Léonie Arcand, Tibault Vasse) finished training this summer"
  pending: {}
  unowned_facts:
    visible: ["notice boards stand at Beauclair's Gran'place (the Contract Office), Chieri, Carmagnola, Poirino and Villanova d'Asti", "the chapter's wall of graduates' names has room for three more"]
    hidden: []
```

The opening is the morning after graduation week at the estate below Cellarengo. Rosalba's cart arrives on Day 1 with flour, letters and news (the Poirino contract among them); Léonie leaves on Day 3, Tibault on Day 5; the Contract Office posts the Chieri contract on Day 1 and the Stupinigi one on Day 12. Every actor above has a first due: play starts with the world already moving.

---

*End of Background — The Witcher: Griffin Graduate (Toussaint) v7*

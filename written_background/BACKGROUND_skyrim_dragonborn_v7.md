# BACKGROUND — Skyrim: The Dragonborn v7

For `NEW ENGINE v7`. **Round-0 truth**; once play begins this file is history and the Ledger changes instead. The PC is fixed by request (Torvald); the player sets nothing before starting. The GM withholds `locked_case_truths`, private NPC aims and knowledge, and hidden faction information during play.

**Undefined parts:** anything this background leaves undefined is the AI GM's to develop in play, consistent with its setting anchors, canon and established facts (engine I3, §16.6) — never a gap to wait on, refuse over, or expect the engine to fill.

Design: Skyrim as the game has it, 4E 201 — the game's main quest bones are the world's default course, with the GM's own side work around them. Dragons stay rare early and grow over months. A young noble with no real battle behind him wakes in a prisoner cart.

---

# PART A — FRAME

## 1. Identity and provenance

```yaml
background_id: BACKGROUND_skyrim_dragonborn
provenance: mixed
requested:
  - Skyrim as the setting
  - Player character is a young Nord man, tall and handsome, from a local noble family in one of Skyrim's cities
  - Every optional module that fits the setting is enabled; only those that cannot fit are off
  - The player starts with the same abilities as the game's starting player — Nord Battle Cry, Flames and Healing spells, Nord skill strengths; no starting injuries
  - Follow the game's main quest as the game does — most of its bones; the GM's own side quests are fine around them
  - Dragons stay rare early and grow over months; Skyrim is never overrun within days
  - Bandits are robbers with low morale; they break, run, or beg once a fight turns
  - Torvald starts at level 5 with a few fitting T2 skills
design_logic:
  mystery: {rolled_n: null, picked: [M2, M5, M8], weighted: [M2, M5]}
  spine_topic: "A sheltered young noble, taken by mistake with rebels, turns out to be Dragonborn as the dragons return — the copied main quest spine of Skyrim, weighted toward objective truth held apart from belief (M2) and independently motivated actors (M5), with combat, negotiation, withdrawal and faction choice all valid routes through it (M8)"
  lenses: [combat, factions]
design_notes:
  v7_lift: "This file is the v6.5 Skyrim Dragonborn background reworked to the v7 template — renumbered to template sections 1-17 in template order, quest spines and player-facing hooks written, canon course rebuilt as beats."
  m18_helgen_motive: "Alduin destroying Helgen to announce his return is this background's own locked truth and design choice, recorded in locked_case_truths.helgen_attack. The game states no motive for Alduin's attack on Helgen. It is this campaign's choice, not canon."
  m19_vanto_invention: "Captain Aurelia Vanto is an invention of this background. The Helgen captain is unnamed in the game. House Iron-Ring and its family members are covered by requested; the Vanto name is not — it is a background invention for a canon unnamed officer."
  canon_order_note: "The main chain in sections 2 and 8 follows the game's own order, checked against the game: Unbound, Before the Storm, Bleak Falls Barrow (the Dragonstone), Dragon Rising, The Way of the Voice, The Horn of Jurgen Windcaller, A Blade in the Dark, Diplomatic Immunity, A Cornered Rat, Alduin's Wall, The Throat of the World, Elder Knowledge, Alduin's Bane, Season Unending (only while the civil war is unsettled), The Fallen, The World-Eater's Eyrie, Sovngarde, Dragonslayer. The v6.5 file recorded only the first two quests; the rest of the chain lived only as prose in its canon course, and its Esbern step skipped the Embassy and the Ratway search."
  power_calibration_basis: "Section 3's power scale is stated in this background's own engine terms. Its game-side anchors: in the game a giant is a level 32 foe and a mammoth level 38, ordinary dragons begin near level 10 and rise steeply by kind, and Mirmulnir at the Western Watchtower is fought by Irileth and a guard detachment together, not by one starting fighter. The background's rule follows from those anchors: no dragon and no giant is a fair solo fight for the starting Torvald."
  s2_skill_tier_mapping: "The skill-tier mapping and the training-price rule in section 3 are this background's own mapping and rule, stated as such there. They are not presented as the game's internal numbers."
  s8_omitted_pools: "Omit decision — this background carries no undercurrent_pool, no horrors list, and no unit_sources. Skyrim's hidden things act openly through locations, pressures and actors in this design; the setting's troops are fully covered by unit_types, and no troop source needs renaming or adding. The omission is deliberate, not an unfinished section."
  m11_hold_coverage_limit: "Windhelm and Darkwater Crossing carry full location records because the source and the family thread use them. Falkreath, Markarth, Winterhold, Dawnstar and Morthal are anchored for travel in section 3 and carry, in section 14's closing note, the one introduction reason each hold's own place in this campaign supports (Riften has its full record there, as the Esbern road uses it). Where the source carries no location, work source or actor content beyond that, none is invented here, and that hold's full content is first established if play reaches it."
chapter: {campaign: skyrim_dragonborn, n: 1, previous: none, end: "Alduin driven off the Throat of the World with Dragonrend, or killed in Sovngarde, whichever first"}
replaces: {}
```

Chapter end note: the chapter runs the main quest through to Alduin's defeat; §15 holds the same end.

## 2. Setting

```yaml
setting:
  world: The Elder Scrolls — Tamriel
  era: Fourth Era, year 201
  starting_region: Skyrim, Falkreath Hold, the road to Helgen
  mode: canon
  canon_scope: Skyrim as of 4E 201. Canon history before this date is fixed; after it, the game's main quest and major questlines are the world's default course (Canon course, below; engine §13.1).
  allowed_deviations: Anything play causes. A default course may be delayed, diverted, prevented, or changed by an actor's death, lost means, new knowledge, or interference by the player or the world. No canon outcome is protected.
```

### Canon course

The actors' default plans (engine §13.1, Canon mode). Each beat names the event that opens it, the MAIN chain child quest that records it, and what each side does. None is protected.

```yaml
canon_course:
  beat_1_helgen:
    opens: The prisoners are gathered in Helgen square for execution on Day 0
    quest: m1_unbound
    alduin: Returns from beyond time, flies in from the south, attacks Helgen and burns it, then departs; he does not pursue individuals
    imperial_legion: Tullius and the Captain carry out the execution by the list until the attack breaks it; survivors regroup under their officers
    stormcloaks: Ulfric and his captured men take any opening the attack gives them and run for Windhelm if they get clear
  beat_2_dragonstone:
    opens: beat_1 closed and a Helgen survivor carries credible news of the dragon to Jarl Balgruuf (m2_before_the_storm)
    quest: [m2_before_the_storm, m3_bleak_falls_dragonstone]
    survivor: Whoever walked out of Helgen carries the warning from Riverwood to Dragonsreach — the errand that opens the court's door to him (m2)
    whiterun_court: Balgruuf sends guards to Riverwood on the news; Farengar, his court wizard, seeks the Dragonstone from Bleak Falls Barrow — an ancient stone tablet that maps dragon burial sites
    farengar: Works from Dragonsreach; he needs a delver to fetch the stone because the barrow's draugr make it work for soldiers with other duties. He pays nothing himself — on delivery he directs the delver to Jarl Balgruuf for the reward
    reward: "For the Dragonstone delivered, Balgruuf gives the delver a piece of enchanted leveled armor and permission to buy Breezehome in Whiterun — the game's stated reward for the Bleak Falls Barrow quest (UESP), granted when the stone is reported in. It is separate from the thane reward for the watchtower fight (beat_3)"
  beat_3_first_dragon:
    opens: Mirmulnir attacks the Western Watchtower on his own due (section 10, npcs.mirmulnir), whether or not anyone has fetched the Dragonstone
    quest: m4_dragon_rising
    mirmulnir: A dragon who survived from the ancient era in hiding — he was never killed and buried, and Alduin does not raise him. He comes out of hiding within days of Helgen, hunts the farms west of Whiterun, then attacks the Western Watchtower
    whiterun_court: Balgruuf sends Irileth with guards and any capable help at hand to the watchtower
    dragonborn: If Torvald is present when Mirmulnir dies, he absorbs the dragon's soul — the first manifestation of locked_case_truths.torvald_dragonborn
    reward: "On the report back at Dragonsreach, Balgruuf names the dragon-slayer Thane of Whiterun, grants him the Axe of Whiterun as the title's token, and assigns the housecarl Lydia to his service (section 10, npcs.lydia). The title, the axe and the housecarl are the court's payment for the watchtower fight. The Breezehome purchase right is NOT part of this reward: it is Balgruuf's reward for the Dragonstone errand, granted with a piece of enchanted leveled armor when the stone is reported in (canon_course beat_2, reward)"
  beat_4_greybeards_summons:
    opens: A dragon's soul is absorbed by the Dragonborn anywhere in Skyrim
    quest: m5_way_of_the_voice
    greybeards: They feel the absorption, Shout the summons "Dovahkiin" across Skyrim, and wait at High Hrothgar; there they test the Dragonborn, teach him the Voice, and name him
    whiterun_court: Balgruuf acknowledges the summons and lets the Dragonborn go with his blessing and a gift from the hold
  beat_5_horn_and_blades:
    opens: The Greybeards set the Dragonborn his final trial
    quest: m6_horn_of_jurgen_windcaller
    greybeards: They send the Dragonborn to retrieve the Horn of Jurgen Windcaller from Ustengrav, the tomb of Jurgen Windcaller in Hjaalmarch
    delphine: Tracking the dragon burial sites as one of the last Blades, she reaches Ustengrav first, takes the Horn, and leaves a note in its place directing the Dragonborn to rent the attic room at the Sleeping Giant Inn in Riverwood, where she gives him the Horn and asks for proof
  beat_6_kynesgrove_proof:
    opens: Delphine has the Dragonstone's burial map read and names Kynesgrove as the next mound to open
    quest: m7_a_blade_in_the_dark
    alduin: Flies to the burial mound at Kynesgrove and raises the dragon Sahloknir from his bones with a Shout — the first raising at a mound in this course; earlier dragons in this background were never buried
    delphine: Travels to Kynesgrove to watch a raising with her own eyes and to see the Dragonborn kill a dragon and take its soul; on that proof she commits the Blades' search to him
  beat_7_embassy_and_rat:
    opens: beat_6 closed with Delphine's proof accepted; the Thalmor are her first suspect for the dragons' return
    quest: [m8_diplomatic_immunity, m9_a_cornered_rat]
    delphine: Sends the Dragonborn into the Thalmor Embassy near Solitude, through her contact Malborn, to search the ambassador's files for what the Thalmor know about the dragons and about a fugitive Blade
    thalmor: "Ambassador Elenwen holds the embassy and its files. The chest in her solar holds the Thalmor's dragon investigation (Dragon Investigation: Current Status) and their dossiers on Delphine and on Ulfric Stormcloak — the Ulfric dossier records that the Thalmor count him a useful asset — plus the Interrogation Chamber Key; the files name no Thalmor hand behind the dragons. The dossier on Esbern sits in a chest in the embassy prison, near the prisoner Etienne Rarnis's cell, and it is Etienne who gives the search its Riften and Ratway lead"
    esbern: Hidden in the Ratway Warrens in Riften, warded and half-expecting Thalmor knives; Brynjolf in the market (or Keerava at the Bee and Barb, or the Ragged Flagon's people) can place him there, for a favour, persuasion, a bribe or a brawl. He comes out only for Delphine's recognition test — "ask him where he was on the 30th of Frostfall; he'll know what it means" — and his lore turns the search to Alduin's Wall
  beat_8_alduins_wall:
    opens: Esbern is found and brought out of the Ratway
    quest: m10_alduins_wall
    delphine: With Esbern, she takes the party west to Sky Haven Temple, the old Blades stronghold in the Reach, and reads Alduin's Wall there, which shows the ancient Nords used a Shout — Dragonrend — against Alduin
    esbern: Reads the Wall; his lore names Dragonrend and points the search to Paarthurnax and an Elder Scroll
    thalmor: Hunt Esbern as a fugitive Blade; their agents work Riften and the roads while the search runs
  beat_9_paarthurnax_and_scroll:
    opens: Alduin's Wall has been read at Sky Haven Temple
    quest: [m11_throat_of_the_world, m12_elder_knowledge]
    paarthurnax: Leader of the Greybeards, a dragon living in meditation at the Throat of the World; he teaches what he can, names the Elder Scroll as the means to learn Dragonrend, and holds to the Way of the Voice
    greybeards: Admit the Dragonborn to their master at the summit; some among them fear what Paarthurnax's counsel will cost
    delphine_and_esbern: On learning who Paarthurnax is, they demand the Dragonborn kill him as the Blades' price for continued help; the demand stands until it is met or refused for good
  beat_10_dragonsreach_trap:
    opens: Dragonrend is learned and Alduin still flies
    quest: [m13_alduins_bane, m14_season_unending, m15_the_fallen]
    dragonborn_and_allies: Dragonrend forces Alduin down at the Throat of the World; beaten there, he flees to feed in Sovngarde, and the way to him runs through one of his own dragons
    whiterun_court: "Balgruuf permits Dragonsreach — built to hold a dragon — to be used as a trap only when the war cannot fall on Whiterun while it is sprung: if the civil war is still unsettled, he first requires the truce the Greybeards host at High Hrothgar (m14_season_unending); a dragon is then called by name (Odahviing), held, and questioned for the way to Skuldafn"
  beat_11_sovngarde:
    opens: The way to Skuldafn is known and Odahviing has agreed to carry the Dragonborn there
    quest: [m16_world_eaters_eyrie, m17_sovngarde, m18_dragonslayer]
    dragonborn: Fights through Skuldafn to Alduin's portal, enters Sovngarde, drives back the mist with the heroes of old, and joins them in the field
    alduin: Feeds on the souls of the dead in Sovngarde's mist to recover his strength — this feeding is his refuge after a defeat in Skyrim, a stage of his own course, separate from the dragon_return clock's fill effect in section 11
    sovngarde_heroes: The heroes of old wait in the Hall of Valor; when the mist is driven back they take the field beside the Dragonborn for the final fight
  later_steps: "As in the game — the steps inside each beat above (the Ustengrav note, the Ratway search, the Elder Scroll's recovery, the negotiation the Dragonsreach trap may require) run with their actors, means and time as the beats record them; none is protected"
  civil_war: The front stays stalled while both sides recruit, supply, scout, and manoeuvre; a city siege is a major campaign measured in weeks, never a few nights
```

---

## 3. Setting anchors

```yaml
setting_anchors:
  peoples_or_species: [Nords, Imperials, Bretons, Redguards, Altmer, Bosmer, Dunmer, Orsimer, Khajiit, Argonians, Falmer (degenerate, underground), Forsworn (Reachmen), Giants, Dragons]
  powers_or_supernatural_rules:
    - Magicka-based magic in five schools; known, but distrusted by many Nords
    - "The Thu'um (the Voice): words of power learned from word walls and teachers; normally years of study"
    - "Dragonborn: a mortal with a dragon's soul. He learns a Word of Power at once from a word wall, or from a teacher; the soul of a dragon slain near him passes into him, and each soul unlocks one learned Word for use; the Greybeards can also give a Word's understanding directly. Legendary and extremely rare."
    - "Dragons: immortal unless their soul is absorbed; can be raised from their bones by Alduin"
    - Daedric Princes act through artifacts, shrines, and cults
    - Vampirism and lycanthropy exist as diseases/curses
    - Enchanting binds soul-gem power into items; Black Books and Daedric sources grant rare knowledge
  technology: [Iron and steel arms and armour, Dwemer ruins with automata and machinery, Alchemy, Enchanting, Smithing; no gunpowder]
  institutions:
    - Imperial Legion (General Tullius, Solitude)
    - Stormcloaks (Ulfric Stormcloak, Windhelm)
    - Thalmor (enforce the Talos ban under the White-Gold Concordat)
    - The nine Holds, each ruled by a Jarl with a court of thanes, stewards, and housecarls; the High King's seat is vacant since Torygg's death
    - Skill trainers across Skyrim who teach for coin at the game's own tiers: Common/Adept (training to skill 50), Expert (to 75), and Master (to 90) — there is no "journeyman" tier in Skyrim (UESP, Skyrim:Trainers)
    - The Companions, College of Winterhold, Thieves Guild, Dark Brotherhood; Bards College
    - The Greybeards (High Hrothgar, masters of the Voice)
    - The Blades (all but destroyed by the Thalmor)
  religions_or_beliefs: [The Eight Divines (Talos worship banned but widespread among Nords), Daedric cults, Nordic ancestor tradition, Dragon Cult (ancient, extinct)]
  economics_or_trade: [Septims, hold-based trade, mining (Reach silver, Eastmarch ebony), Black-Briar mead in the Rift, East Empire Company in Solitude, Khajiit caravans barred from cities]
  economy_model: "the game's own prices (septims); off-list goods priced like the game's merchants"
  tool_prices: standard
  law_and_social_structure: [Each hold's guards enforce the Jarl's law, bounties per hold, jails and fines, thanes hold land and standing under a Jarl, Nord hostility toward elves and outsiders varies by hold, Dunmer ghettoised in Windhelm]
  creatures_or_threats: [Wolves, bears, sabre cats, trolls, frostbite spiders, draugr, bandits, necromancers, Forsworn, falmer, giants, dragons (newly returned)]
  norms:
    law_and_outlaws:
      - Bandits and declared outlaws have no protection in law while they prey on roads, settlements, or travellers. Killing them, even after they yield, is ordinary and often paid for (Jarls post bounties); few people care what happens to a bandit.
      - Mercy toward a beaten outlaw is a personal choice, not an expectation, unless a specific authority, oath, custody, or bounty says otherwise.
    morale:
      bandits: robbers in it for easy money, not soldiers. They withdraw, flee, or beg as soon as a fight turns — hurt, a friend or their leader down, plainly outmatched, the loot not worth it. They do not charge into missile fire for nothing. They fight to the death only when cornered with no way out, or for an established personal reason.
      draugr: never break or yield.
      beasts: flee when badly hurt if they can, unless cornered or guarding young or a lair.
      soldiers_and_guards: disciplined; they hold longer than bandits, then withdraw, rout, or surrender by orders, cohesion, and whether surrender is survivable.
      fanatics_and_bound: Forsworn, cultists, and the magically bound fight past self-preservation, as their record establishes.
  unit_types:
    legionaries: {as: heavy_foot, note: "Imperial Legion line soldiers, shield and sword; standing T2"}
    stormcloak_soldiers: {as: heavy_foot, note: "Ulfric's soldiers, Nord volunteers; standing T2, fresh recruits T1"}
    hold_guards: {as: heavy_foot, note: "a Jarl's guard; standing T1-T2"}
    archers: {as: missile, note: "Legion and Stormcloak archers, hunters; T1-T2"}
    battlemages: {as: missile, note: "a court wizard or Legion battlemage; few; their spells count as ranged power, T2-T3"}
    housecarls: {as: heavy_foot, note: "a Jarl's or thane's sworn guard; sworn T3"}
  mp_powers:
    draws_mp: [Magicka-based spells of the five schools]
    recovery: fast
    notes: The Thu'um draws no MP; Daedric artifacts, scrolls, and potions follow their own nature
  prices:
    currency: septims (gold coins); the game's base list prices below, merchants haggle by Speech and standing
    living:
      bread_or_sweetroll: 2
      ale_or_mead: 5
      hot_meal_at_an_inn: 5-10
      inn_room_a_night: 10
      carriage_between_holds: 20-50
      horse: 1000
      small_city_house: "5000 (Breezehome in Whiterun; a Jarl's leave to buy is required first)"
    work:
      jarls_bounty_on_bandits_or_beasts: 100-300
      hired_sword_contract: 500 (a follower's fee)
      firewood_bundle_sold_at_a_mill: 5
      courier_errand: 10-50
      ordinary_day_labour: "5-15 (mill work, forge help, hauling, stable and inn work; paid by the task or the day, no standing or reputation required)"
      skill_training_a_session: "this background's rule: about 10 x the skill's current level (see section 1, design_notes s2)"
    gear:
      iron_dagger: 10
      iron_sword: 25
      steel_sword: 45
      hunting_bow: 50
      arrows: 1 each (iron)
      hide_or_leather_armour: 50-125
      iron_armour: 125
      steel_plate: 600+
      minor_healing_potion: 15-20
      healing_potion: 35-45
      spell_tome_novice: 50
    services:
      healer_or_temple_cure: 50-100 (disease)
      jail_bounty_paid_off: the hold's bounty in full
  travel_times:
    note: "times, not fares — on foot on the road at a traveller's pace in ordinary weather; a horse cuts about a third, a carriage runs between its listed stops in about two thirds of the foot time and waits for no one; snow, a storm, a blocked pass or a war patrol can stretch any of these by half again or more. These anchors are this background's stated scale for Skyrim's distances: the holds are days apart, not hours, and no errand crosses the province in a day."
    helgen_to_riverwood: about 3-4 hours on foot, north past the Guardian Stones
    riverwood_to_whiterun: about 3 hours on foot, north down the White River road
    helgen_to_falkreath: about half a day on foot west
    whiterun_to_western_watchtower: about 1 hour on foot west
    whiterun_to_bleak_falls_barrow: most of a day there and back on foot — south to Riverwood, then up the mountain path; the barrow itself is delved in hours, not minutes
    whiterun_to_ivarstead_and_high_hrothgar: a full day on foot east and south to Ivarstead, then half a day up the Seven Thousand Steps; snow can close the steps for days
    whiterun_to_solitude: 2 days on foot north-west; a full long day by carriage
    whiterun_to_windhelm: 2 days on foot east; a day and a half by carriage
    whiterun_to_riften: 2 days on foot south-east by Ivarstead
    whiterun_to_markarth: 2 days on foot west through the Reach
    solitude_to_windhelm: 3-4 days on foot; 2-3 days by carriage or on horseback
    solitude_to_thalmor_embassy: about 2 hours on foot north-west from Solitude
    windhelm_to_darkwater_crossing: about half a day on foot south
    windhelm_to_kynesgrove: about 2 hours on foot south
    riften_to_sky_haven_temple: 3 days on foot west by Riften, Ivarstead and Karthspire; the temple is reached through the Karthspire camp and caves
    riverwood_to_ustengrav: 2 days on foot — north past Whiterun, then west into Hjaalmarch's marshes
```

### Calibration notes

```yaml
calibration_notes:
  skill_tiers:
    T1: "apprentice to adept (this background's mapping: roughly the game's skill 15-50)"
    T2: "expert (roughly 50-75)"
    T3: "master (roughly 75-100)"
    T4: beyond any ordinary master — legendary
  class_sources:
    ELITE: the game's trainer tiers (Common/Adept, Expert, Master), the Companions, the College, the Bards College, a skilled mentor
    LEGENDARY: rare only — the Greybeards (Voice), Black Books, Daedric patrons, dragon souls, a lost Dwemer or Dragon Cult method
  equipment_tiers:
    T1: iron, steel, hide, leather, fur, common clothing
    T2: fine or superior steel, orcish, dwarven, elven, scaled, minor enchantments
    T3: glass, ebony, masterwork smithing, strong enchantments
    T4: daedric, dragonbone, dragonscale, Daedric artifacts
  weapon_and_armour_classes:
    light_weapon: daggers
    one_handed: swords, war axes, maces
    two_handed: greatswords, battleaxes, warhammers
    bow: bows and crossbows
    light_armour: hide, fur, leather, elven, scaled, glass, dragonscale
    heavy_armour: iron, steel, orcish, dwarven, ebony, daedric, dragonplate, ancient Nord
  unit_tiers:
    T1: raw recruits, militia, most hold guards
    T2: Legion and Stormcloak regulars
    T3: veterans, housecarls, the Companions in a fight
    T4: none as a unit
  realm_tiers:
    field: {T1: 50, T2: 200, T3: 600, T4: 2000}
    note: "rough host per population tier, at the game's scale (a city battle is tens to hundreds); not lore-exact"
  power_scale:
    note: "stated plainly, in engine terms, so no fight is priced by implication. The starting Torvald (level 5; T2 one-handed, archery and speech, the rest T1; section 16) is a trained young noble, not a battle veteran."
    ordinary_folk: "level 1-3, T1 at best in one trade skill; a mill hand, a farmer, a servant. Torvald outclasses them in arms and knows it."
    bandits: "level 2-6 in small bands; robbers, not soldiers (see norms.morale). A fair fight for the starting Torvald, one or two at a time."
    hold_guards_and_regulars: "level 3-8, T1-T2; disciplined. Three or four together are more than the starting Torvald should take on."
    housecarls_and_veterans: "T3 sworn fighters, level 8-14 — Irileth, Lydia once sworn, the Companions' circle. Clearly above the starting Torvald one to one."
    giants: "a single giant is a level 30-class threat (the game prices a giant at level 32, a mammoth at 38): far above the starting Torvald and above most guards. Giants are terrain that walks — avoided, bargained around, or fought only with a warband, high ground and missile fire, and even then at real risk. A giant camp is never an early errand."
    dragons: "a dragon is a level 10-class threat at the weakest kind and rises steeply from there (Mirmulnir fights as a dragon of the first kind and still takes Irileth and a guard detachment together). No dragon is a fair solo fight for the starting Torvald: a dragon fight is a group fight — guards, a housecarl, walls and missile fire — until the Dragonborn has Shouts, souls and levels behind him. Alduin stands at level 28 in this background's own calibration (section 10), beyond any mortal warband acting without Dragonrend."
    dragonborn: "the Dragonborn's edge is not starting strength: it is growth — dragon souls, Words learned whole, and the Greybeards' teaching. At Round 0 that edge has not manifested at all."
```

## 4. What this campaign depicts

```yaml
content_bounds:
  depicts: [Combat and violent death, executions, war and its aftermath, political and ethnic prejudice, crime and its punishment, poverty, disease and curses, Daedric horror, romance and attraction between adults]
  excludes: []
  notes: Adjust before play if there is anything you do not want shown.
```

## 5. Modules

```yaml
enabled_modules:
  numeric_level_xp: true
  flexible_item_entitlement: true
  mass_battle: true
```

## 6. Presentation

```yaml
narrative_theme:
  initial: {tone: "cold; grounded Nordic frontier with rising dread", style: "plain and weathered prose; sparse description"}
  current: {tone: "cold; grounded Nordic frontier with rising dread", style: "plain and weathered prose; sparse description"}
```

---

# PART B — THE SITUATION

## 7. Campaign premise

```yaml
premise: Torvald, a thane's younger son taken by mistake with Ulfric's rebels, rides a prisoner cart into Helgen on the morning the World-Eater returns.
question: What does a sheltered young noble become when the dragons come back and he turns out to be the one born to face them — and whose side does he end up on?
storylines:
  dragons:
    kind: main
    line: Alduin is back and raising dragons; Torvald is Dragonborn and nobody knows it yet; the game's main quest is the world's default course.
    refs: [locked_case_truths.torvald_dragonborn, locked_case_truths.helgen_attack, locked_case_truths.dragonstone_and_burial_map, active_world_pressures.dragon_return, npcs.alduin, npcs.mirmulnir, factions.greybeards, quests.m1_unbound, quests.m2_before_the_storm, quests.m3_bleak_falls_dragonstone, quests.m4_dragon_rising]
  blades_return:
    kind: side
    line: Two surviving Blades, hunted by the Thalmor, are working the dragon mystery from hiding; their proof, their archivist and their old temple pull the Dragonborn west and east across Skyrim.
    refs: [locked_case_truths.blades_in_hiding, npcs.delphine, npcs.esbern, npcs.elenwen, factions.blades, factions.thalmor, quests.m7_a_blade_in_the_dark, quests.m8_diplomatic_immunity, quests.m9_a_cornered_rat, quests.m10_alduins_wall]
  civil_war:
    kind: side
    line: The Legion and the Stormcloaks both want the man who walked out of Helgen; his family is Empire-loyal, the soldier who saves him may not be.
    refs: [active_world_pressures.civil_war, factions.imperial_legion, factions.stormcloaks, npcs.ralof, npcs.hadvar, npcs.ulfric, npcs.tullius, quests.m14_season_unending]
  iron_ring:
    kind: ordinary_life
    line: Torvald's house in Solitude believes him safe on the road to Windhelm until Bjorn gets home with the truth; a father, a brother and a retainer each want something different from his return.
    refs: [npcs.hall_iron_ring, npcs.sten_iron_ring, npcs.bjorn, factions.house_iron_ring, rights_obligations.torvald_house_standing]
  ordinary_work:
    kind: ordinary_life
    line: Mills, forges, inns and stewards always need hands; a stranger with no name in a hold can eat and lodge on ordinary work from the day he arrives, before any bounty knows him.
    refs: [npcs.gerdur, npcs.alvor, npcs.lucan_valerius, npcs.hulda, npcs.proventus_avenicci, quests.s1_the_golden_claw]
```

## 8. Quests

```yaml
quests:
  m1_unbound:
    role: MAIN
    type: SHORT
    source_ref: event
    objective: Get out of Helgen alive.
    spine:
      question: Does Torvald get out of Helgen alive?
      stake_hooks:
        prisoner: His name is not on the list and he is on the block anyway; living is the whole stake.
        noble_son: His house will hear he died a rebel unless he walks out and says otherwise.
      pressure: The execution runs on the Legion's timetable, minutes not hours; Alduin's attack (locked_case_truths.helgen_attack) breaks it open once, briefly.
      end: Torvald is clear of Helgen, captured again, or dead.
    hook: "A prisoner cart, a list with no name for you on it, and a captain who sends you to the block anyway. Then a roar on the mountain wind."
    quest_level: 3
    status: blocked
    trigger: Alduin's attack on Helgen begins (locked_case_truths.helgen_attack)
    routes: [follow Ralof into the keep and out through the caves, follow Hadvar the same way, run for the main gate through the fire, hide until the dragon leaves, take his confiscated gear from the Legion baggage on the way out]
  m2_before_the_storm:
    role: MAIN
    type: SHORT
    source_ref: event
    objective: Carry word of the Helgen dragon from Riverwood to Jarl Balgruuf in Whiterun.
    spine:
      question: Does word of the Helgen dragon reach Jarl Balgruuf, and who carries it?
      stake_hooks:
        survivor: Riverwood is the first safe roof; its people ask the survivor to carry the warning to Whiterun.
        noble_son: A thane's son carrying word to a Jarl is received as a witness, not a vagrant — his name opens Dragonsreach.
      pressure: Riverwood lies open under the mountain with no garrison; every day without word from Whiterun is a day its mill and forge wait unguarded.
      end: The Jarl told, or the errand dropped.
    hook: "Someone in Riverwood asks the survivor of Helgen to carry word of the dragon to Jarl Balgruuf in Whiterun."
    quest_level: 2
    status: blocked
    trigger: Torvald reaches Riverwood after Helgen (Gerdur if he came with Ralof, Alvor if with Hadvar, anyone who hears his story otherwise)
    routes: [the road north to Whiterun on foot, a ride with a guard patrol already heading there, word sent by a Riverwood courier while Torvald stays to help the village]
  m3_bleak_falls_dragonstone:
    role: MAIN
    type: SHORT
    source_ref: farengar
    objective: Bring the Dragonstone from Bleak Falls Barrow to Farengar in Dragonsreach.
    spine:
      question: Can the Dragonstone be brought out of Bleak Falls Barrow to Farengar in Dragonsreach?
      stake_hooks:
        witness: Balgruuf will not act on a prisoner's tale alone; fetching the stone is how the witness becomes the man the court trusts.
        delver: The Jarl pays the reward on delivery (Farengar pays nothing himself), and the barrow's word wall waits in its sanctum whether the delver knows it or not.
      pressure: Farengar's research is stalled without the stone; Delphine is working the same burial-site trail from hiding and will move on it with or without the court (locked_case_truths.dragonstone_and_burial_map).
      end: The Dragonstone is delivered to Farengar, lost, or the errand is refused for good.
    hook: "The Jarl's court wizard wants an ancient stone tablet from a draugr barrow above Riverwood — the Dragonstone; the Jarl's reward waits on its delivery."
    quest_level: 5
    status: blocked
    trigger: Torvald reports the Helgen dragon to Jarl Balgruuf (m2_before_the_storm closed) and Farengar makes his request at Dragonsreach
    routes: [delve the barrow alone by the mountain path from Riverwood, delve it with hired or sworn help, take Lucan's Golden Claw errand into the same barrow and do both in one delve (quests.s1_the_golden_claw), refuse the delve and let Farengar find another delver while the court's trust cools]
    on_close: "When the Dragonstone is reported in at Dragonsreach, Balgruuf rewards the delver with a piece of enchanted leveled armor and grants him permission to buy Breezehome in Whiterun (the game's stated reward for this quest, UESP: Bleak Falls Barrow (quest))"
  m4_dragon_rising:
    role: MAIN
    type: SHORT
    source_ref: balgruuf
    objective: Go with Irileth to the Western Watchtower and stop the dragon there.
    spine:
      question: Does Mirmulnir fall at the Western Watchtower, and what wakes in the man standing nearest when he dies?
      stake_hooks:
        witness: The court sends its Helgen witness with Irileth's detachment; what he does at the tower settles what Whiterun thinks he is.
        dragonborn_unaware: A dragon's death near Torvald is the one event that can show what he is (locked_case_truths.torvald_dragonborn) — he goes to the tower not knowing it.
      pressure: Mirmulnir has already hit the tower once and will return to finish it; the detachment cannot wait on reinforcements (canon_course beat_3).
      end: Mirmulnir dead, driven off, or the tower lost with its detachment.
    hook: "A dragon is at the Western Watchtower. Irileth takes a detachment out, and the Jarl sends the Helgen survivor with her."
    quest_level: 8
    status: blocked
    trigger: Mirmulnir attacks the Western Watchtower (npcs.mirmulnir due, Day 6) and a guard brings word of it to Dragonsreach
    routes: [fight with Irileth's detachment from the tower's cover, draw the dragon down with missile fire and spells while the guards hold the yard, climb the tower and shoot from its top, hold back and let the detachment bleed while the dragon works — the world counts that too]
    on_close: "If Mirmulnir falls and Torvald reports back at Dragonsreach, Balgruuf names him Thane of Whiterun, grants the Axe of Whiterun, and assigns Lydia as his housecarl (canon_course beat_3, reward). The Breezehome purchase right is not part of this: it was already Balgruuf's reward for the Dragonstone errand (m3, on_close)"
  m5_way_of_the_voice:
    role: MAIN
    type: SHORT
    source_ref: arngeir
    objective: Answer the Greybeards' summons at High Hrothgar.
    spine:
      question: Does the summoned man climb to High Hrothgar, and do the Greybeards name him Dragonborn?
      stake_hooks:
        summoned: A voice that shakes the hold has called his name; refusing it is also an answer the whole hold will hear about.
        noble_son: The Greybeards' naming gives a thane's younger son a standing no court in Skyrim can give or take away.
      pressure: The summons is public knowledge within days; both war factions start reckoning with a named Dragonborn whether he climbs or not.
      end: The Greybeards test and name him, or he turns away from the mountain for good.
    hook: "A Shout rolls down from the Throat of the World: Dovahkiin. The Greybeards summon the dragon-slayer to High Hrothgar."
    quest_level: 4
    status: blocked
    trigger: A dragon's soul is absorbed by Torvald (m4 closed in a dragon's death near him)
    routes: [the pilgrim road — Whiterun, Ivarstead, the Seven Thousand Steps, the monastery's test of his Voice, Balgruuf's blessing and gift before he goes]
  m6_horn_of_jurgen_windcaller:
    role: MAIN
    type: SHORT
    source_ref: arngeir
    objective: Bring the Horn of Jurgen Windcaller back to the Greybeards.
    spine:
      question: Can the Horn of Jurgen Windcaller be brought out of Ustengrav — and why is its resting place empty?
      stake_hooks:
        named_dragonborn: The Greybeards' final trial is the price of their full teaching; failing it ends the tutelage, not the summons.
        blade_watcher: Someone reached the Horn first and left a note instead (canon_course beat_5); following the note is walking into a stranger's test of him.
      pressure: Delphine holds the Horn and waits at Riverwood; she will not wait forever, and the Thalmor watch the roads she must use.
      end: The Horn is returned to the Greybeards, with or without its thief's terms met.
    hook: "The Greybeards' final trial: retrieve the Horn of Jurgen Windcaller from his tomb at Ustengrav, in the Hjaalmarch marshes."
    quest_level: 6
    status: blocked
    trigger: The Greybeards set the final trial at High Hrothgar (m5 closed)
    routes: [delve Ustengrav by the marsh road from Morthal, follow the note left in the Horn's place to the attic room at the Sleeping Giant Inn, refuse the note and report the empty resting place to Arngeir]
  m7_a_blade_in_the_dark:
    role: MAIN
    type: SHORT
    source_ref: delphine
    objective: Go to Kynesgrove and give Delphine her proof by killing the dragon there and taking its soul.
    spine:
      question: At Kynesgrove, does the Dragonborn prove himself to the Blade who is watching — and what does Alduin do at a burial mound, seen with mortal eyes?
      stake_hooks:
        tested_man: Delphine's help, knowledge and the Horn itself ride on proof she can see; talk has already failed to move her.
        witness: Nobody living has watched Alduin raise a dragon and carried the tale out; being that witness changes every court's hearing of him.
      pressure: Alduin works the mounds on his own order (dragon_return pressure); Kynesgrove is the mound the burial map names next, and Delphine's reading of that map does not wait on Torvald's convenience.
      end: Sahloknir raised and dealt with, or the mound's working missed and Delphine's proof unmade.
    hook: "Delphine — innkeeper, and secretly one of the last Blades — asks for proof: come to Kynesgrove, where a dragon burial mound is about to open."
    quest_level: 7
    status: blocked
    trigger: Delphine gives Torvald the Horn and her terms at Riverwood (m6 closed by the attic-room meeting)
    routes: [travel with Delphine to Kynesgrove and fight Sahloknir with her and the village's help, go ahead of her and meet the raising alone, refuse her proof and keep the Horn — the Blades' road closes and the Greybeards' road stays open]
  m8_diplomatic_immunity:
    role: MAIN
    type: SHORT
    source_ref: delphine
    objective: Get into the Thalmor Embassy and find what the Thalmor know about the dragons.
    spine:
      question: What do the Thalmor actually know about the dragons' return — and what are they hunting in Riften?
      stake_hooks:
        blades_agent: Delphine stakes her one embassy contact, Malborn, on this entry; burning him is a cost she will remember.
        noble_son: A thane's son can walk into an ambassador's reception on manners alone in a way a hired sneak cannot — his upbringing is the disguise.
      pressure: Elenwen's reception runs on her date, not the Dragonborn's; the embassy's dossiers are moved and culled as the Thalmor hunt for Esbern continues.
      end: The embassy's dragon dossier is read, or the search fails and the Thalmor learn a Dragonborn came looking.
    hook: "Delphine's first suspect is the Thalmor. The Dragonborn goes into Ambassador Elenwen's reception openly, as a guest — invitation and party clothes from Delphine at Katla's Farm stables — while her wood-elf contact inside, Malborn, smuggles his gear in for him."
    quest_level: 6
    status: blocked
    trigger: Delphine's proof is accepted at Kynesgrove (m7 closed)
    routes: [enter openly as a reception guest on Delphine's invitation and party clothes while Malborn smuggles the gear in, then slip away from the party and search the solar, enter by stealth over the embassy walls, refuse the embassy and press Delphine for another road to Esbern's name]
  m9_a_cornered_rat:
    role: MAIN
    type: SHORT
    source_ref: delphine
    objective: Find Esbern in Riften's Ratway and bring him out alive.
    spine:
      question: Can Esbern be brought out of the Ratway alive, ahead of the Thalmor knives sent for him?
      stake_hooks:
        rescuer: The one living man who can read Alduin's Wall is hiding in a sewer warren, half-mad with being hunted; he is the whole stake.
        blades_agent: Delphine's recognition phrase is the only key Esbern trusts; losing him loses the Blades' lore entire.
      pressure: The Thalmor have Esbern's city and his warren narrowed down; their agents are already in Riften while the Dragonborn travels (canon_course beat_7).
      end: Esbern reached and brought out, or the Thalmor reach him first.
    hook: "The embassy files name a fugitive Blade archivist hiding in Riften's Ratway — Esbern — and the Thalmor are already hunting him there."
    quest_level: 6
    status: blocked
    trigger: The embassy dossier is read (m8 closed), or Delphine names Esbern by another road
    routes: [place him through Brynjolf in Riften's market — a favour, persuasion, a bribe or a brawl buys the Warrens' location (Keerava at the Bee and Barb, or Dirge and Vekel in the Ragged Flagon, also know), then work down through the Ratway and give him Delphine's test — where he was on the 30th of Frostfall, buy the Thieves Guild's geography of the warren from Riften's underworld, race the Thalmor agents through the warren by force]
  m10_alduins_wall:
    role: MAIN
    type: SHORT
    source_ref: esbern
    objective: Reach Sky Haven Temple and have Alduin's Wall read.
    spine:
      question: What does Alduin's Wall say the ancient Nords did — and can the party reach it through the Forsworn-held Karthspire?
      stake_hooks:
        blades_escort: Sky Haven Temple opens only to a Dragonborn's blood seal; without him the Wall stays shut to the Blades who found it.
        seeker: "The Wall is the first hard answer in the whole dragon mystery: a weapon existed, and its name is Dragonrend."
      pressure: The Forsworn hold the Karthspire camp over the temple's door and are not moving; the Thalmor hunt for Esbern widens while the party travels west.
      end: The Wall is read at Sky Haven Temple, or the temple is left unreached and the answer stays in the stone.
    hook: "Esbern leads the way to Sky Haven Temple, the lost Blades stronghold in the Reach, where Alduin's Wall was carved."
    quest_level: 7
    status: blocked
    trigger: Esbern is brought out of the Ratway (m9 closed)
    routes: [fight through the Karthspire camp with Delphine and Esbern, slip the camp by night and work the temple's blood seal, treat with the Forsworn band holding the camp — they have their own quarrels and prices]
  m11_throat_of_the_world:
    role: MAIN
    type: SHORT
    source_ref: arngeir
    objective: Climb to the Greybeards' master and learn how Dragonrend can be found.
    spine:
      question: Who waits at the top of the world, and what will he teach the Dragonborn about the Voice and about Alduin?
      stake_hooks:
        student: Paarthurnax's counsel is the only road to Dragonrend anyone has named; the Greybeards' master is himself the mystery at the summit.
        blades_ward: What Paarthurnax is will set the Dragonborn against his Blades patrons the moment they learn it; the teaching and the quarrel arrive together.
      pressure: Alduin feeds and raises dragons while the Dragonborn climbs and studies (dragon_return pressure); no teacher up the mountain hurries for all that.
      end: Paarthurnax's counsel taken — the Elder Scroll named as the road to Dragonrend — or refused.
    hook: "The Greybeards admit the Dragonborn to their master at the summit of the Throat of the World."
    quest_level: 8
    status: blocked
    trigger: Alduin's Wall has been read (m10 closed)
    routes: [climb past High Hrothgar to the summit with Arngeir's leave, learn what the master teaches of the Voice before the Scroll is named, refuse the summit and seek Dragonrend in the College's or the Blades' lore instead — a longer, thinner road]
  m12_elder_knowledge:
    role: MAIN
    type: SHORT
    source_ref: paarthurnax
    objective: Find the Elder Scroll and learn Dragonrend from it at the Throat of the World.
    spine:
      question: Can an Elder Scroll be brought out of the Dwemer dark — and what does reading it at the Throat of the World show?
      stake_hooks:
        seeker: The Scroll is the one witness that stood at Alduin's first fall; its reading is the only way to learn Dragonrend as the ancients spoke it.
        delver: Blackreach and its ruins are the deepest delve in Skyrim; men go down for less and do not come back.
      pressure: The Falmer and the Dwemer machines do not wait or negotiate; the Scroll's keepers and the road down are dangers on their own clocks, not the Dragonborn's.
      end: Dragonrend learned from the Scroll's vision, or the Scroll left in the dark and Dragonrend unlearned.
    hook: "An Elder Scroll lies in the Dwemer ruin of Alftand and the cavern of Blackreach beneath it. Read at the Throat of the World, it can show the day Alduin first fell."
    quest_level: 9
    status: blocked
    trigger: Paarthurnax names the Elder Scroll (m11 closed)
    routes: [the game's own road — the College of Winterhold's librarian Urag gro-Shub in the Arcanaeum, whose books point to Septimus Signus's Outpost north of the College; Septimus gives the Attunement Sphere (the only key that opens the way down) and the Blank Lexicon, and sends the delver to Alftand; delve Alftand down into Blackreach and work the Tower of Mzark's Oculory, where the Elder Scroll is kept; read the Scroll at the summit's time-wound as Paarthurnax directs]
  m13_alduins_bane:
    role: MAIN
    type: SHORT
    source_ref: paarthurnax
    objective: Beat Alduin at the Throat of the World with Dragonrend.
    spine:
      question: With Dragonrend spoken, can Alduin be forced down and beaten at the Throat of the World?
      stake_hooks:
        dragonborn: This is the fight the whole summons was for; nobody else living can hold Alduin to the ground.
        student: Paarthurnax fights at the Dragonborn's side against Alduin, his own elder brother; what that costs him is part of the stake.
      pressure: Alduin comes to the summit on his own challenge; beaten, he does not die — he flees to feed where no mortal road follows (canon_course beat_10).
      end: Alduin driven off the Throat of the World, or the Dragonborn broken in the attempt.
    hook: "Read the Elder Scroll at the time-wound, learn Dragonrend from the heroes who first spoke it, and meet Alduin at the summit."
    quest_level: 12
    status: blocked
    trigger: Dragonrend is learned (m12 closed)
    routes: [fight Alduin grounded by Dragonrend, with Paarthurnax in the air, wear him by missile fire and Shouts between his landings, break off and let him keep the summit — the war of the dragons goes on without its answer]
  m14_season_unending:
    role: MAIN
    type: SHORT
    source_ref: arngeir
    objective: Bring Tullius and Ulfric to a truce at High Hrothgar.
    spine:
      question: Will Tullius and Ulfric sit at one table at High Hrothgar and swear a truce while the dragon war runs?
      stake_hooks:
        thane_and_son: The Dragonborn asking is the only asker both sides will hear — a Legion thane's son who walked out of Helgen beside Ulfric's men.
        neutral_ground: Whiterun's trap cannot be sprung under a war; the truce is the price of the trap, not a favour to either side.
      pressure: Both armies are in the field (civil_war pressure); every week without a truce is a week the trap stays unsprung and Alduin feeds.
      end: A truce sworn at High Hrothgar, or the council fails and Whiterun's jarl holds his refusal.
    hook: "The Jarl of Whiterun — Balgruuf, or Vignar Gray-Mane if the Stormcloaks have taken the city — will not spring the Dragonsreach trap while the war can fall on his city. The Greybeards will host a peace council — if the Dragonborn can bring both sides to it."
    quest_level: 5
    status: blocked
    trigger: The Dragonsreach trap is proposed (m15 opened) while the civil war is still unsettled
    routes: [carry the summons to Solitude and Windhelm and argue both leaders to the table, let Arngeir's word and the Greybeards' standing do the persuading, settle the war outright for one side first — the long road, after which no council is needed]
  m15_the_fallen:
    role: MAIN
    type: SHORT
    source_ref: balgruuf
    objective: Call and trap Odahviing in Dragonsreach and learn the way to Skuldafn.
    spine:
      question: Can a named dragon be called, trapped in Dragonsreach, and made to tell the way to Skuldafn?
      stake_hooks:
        trapper: Dragonsreach was built for exactly this and has held no dragon in living memory; its jarl stakes his palace and his city on the yoke holding.
        dragonborn: Only the Dragonborn can call Odahviing by name and ground him with Dragonrend inside the porch; there is no second trapper. The name and the Call Dragon shout itself are taught first — by Esbern, who uncovered Odahviing's name from a Blades scroll of slain dragons checked against Delphine's dragon burial map, or, if no truce was needed, by Paarthurnax.
      pressure: Odahviing comes to test the voice that calls him, once; a failed trap teaches every dragon in Skyrim what Dragonsreach is for.
      end: Odahviing trapped and questioned — the way to Skuldafn told — or the trap failed and its secret spent.
    hook: "Dragonsreach was built to hold a dragon. Call Odahviing by name from its great porch, ground him, and lure him under the yoke."
    quest_level: 11
    status: blocked
    trigger: Alduin is driven off the Throat of the World (m13 closed) and Whiterun's jarl consents — at once if the war is settled, after m14 if it is not
    routes: [spring the trap with the Jarl of Whiterun's guards on the porch (Balgruuf's, or Vignar Gray-Mane's if the Stormcloaks hold the city, with Brill as steward in Proventus's place), ground Odahviing with Dragonrend and walk him back under the yoke, free him on his bargain — his wings for the way to Skuldafn]
  m16_world_eaters_eyrie:
    role: MAIN
    type: SHORT
    source_ref: odahviing
    objective: Fight through Skuldafn and enter the portal to Sovngarde.
    spine:
      question: Can the Dragonborn fight through Skuldafn to Alduin's portal before the World-Eater recovers his strength?
      stake_hooks:
        rider: Odahviing's bargain ends at Skuldafn's terrace; there is no road back and no second flight.
        dragonborn: The portal is the only door to Sovngarde, and a dragon priest holds its staff.
      pressure: Alduin feeds on Sovngarde's dead the whole while (canon_course beat_11); every day of delay is strength returned to him.
      end: The portal taken and entered, or the Dragonborn dead in the eyrie.
    hook: "Odahviing carries the Dragonborn to Skuldafn, Alduin's temple in the eastern mountains — draugr, dragons, and a portal to Sovngarde."
    quest_level: 14
    status: blocked
    trigger: Odahviing tells the way and is freed (m15 closed)
    routes: [fight up the temple's terraces through its draugr, draw the portal's guardian priest out and take his staff, use the dragons circling Skuldafn against each other by Shout and ground]
  m17_sovngarde:
    role: MAIN
    type: SHORT
    source_ref: event
    objective: Cross the mist and reach the Hall of Valor.
    spine:
      question: Can the mist be driven back and the Hall of Valor reached, where Sovngarde's heroes wait?
      stake_hooks:
        mortal_guest: No living man walks Sovngarde; the heroes' judgement of him is itself a trial before Alduin is ever faced.
        dragonborn: The mist is Alduin's snare and his larder both; clearing it is striking his strength, not just finding the road.
      pressure: Alduin hunts in the mist while the Dragonborn walks it; souls taken in the mist do not reach the Hall.
      end: The Hall of Valor reached and its heroes mustered, or the Dragonborn lost in the mist.
    hook: "Sovngarde, under a soul-mist. Shor's Hall stands across a whalebone bridge, and something hunts between here and there."
    quest_level: 16
    status: blocked
    trigger: The portal at Skuldafn is entered (m16 closed)
    routes: [clear the mist by Shout, stretch by stretch, answer the bridge-warden's challenge as Sovngarde's law requires, follow the heroes' voices through the mist to the Hall]
  m18_dragonslayer:
    role: MAIN
    type: SHORT
    source_ref: event
    objective: Kill Alduin in Sovngarde with the heroes of old.
    spine:
      question: Does Alduin fall in Sovngarde, with the heroes of old in the field beside the Dragonborn?
      stake_hooks:
        dragonborn: The World-Eater's soul, taken by a Dragonborn, is taken for good; no other ending finishes him.
        heroes_kin: Gormlaith, Hakon and Felldir, who first faced Alduin at the dawn of the world, finish their own story in this fight.
      pressure: Alduin fights at his fed strength in his own refuge; there is no retreat from Sovngarde's field and no second muster of its heroes.
      end: Alduin slain and his soul absorbed, or the Dragonborn and the heroes broken in the attempt.
    hook: "The mist is down. The heroes of old take the field. Alduin waits."
    quest_level: 18
    status: blocked
    trigger: The heroes of Sovngarde are mustered (m17 closed)
    routes: [ground Alduin with Dragonrend and fight him with the three heroes, hold him by Shout while the heroes strike, spend everything on one landing — Sovngarde's field forgives no half-measures]
  s1_the_golden_claw:
    role: SIDE
    type: SHORT
    source_ref: lucan_valerius
    objective: Bring the golden claw back to Lucan at the Riverwood Trader.
    spine:
      question: Can the golden claw stolen from the Riverwood Trader be brought back out of Bleak Falls Barrow?
      stake_hooks:
        shopkeeper: Lucan's whole stock-in-trade pride sits on his counter's empty place; his sister Camilla's gratitude comes with it.
        delver: The claw is itself a barrow key; the errand pays a stranger's way into the same delve the court wants (m3).
      pressure: The thief is already inside the barrow and in trouble of his own making — caught in a frostbite spider's web in its halls; what else wakes down there does not distinguish thieves from owners.
      end: The claw returned to Lucan, kept, or lost in the barrow.
    hook: "A thief — Arvel the Swift — robbed the Riverwood Trader and fled to Bleak Falls Barrow with its golden claw. Its owner, Lucan Valerius, pays for its return — no name, no standing, no questions beyond the work. His sister Camilla will walk the delver to the bridge and point out the barrow."
    quest_level: 4
    status: blocked
    trigger: Torvald enters the Riverwood Trader after Helgen and hears Lucan's account (or Camilla's)
    routes: [delve the barrow for the claw alone — Arvel is found trapped in a frostbite spider's web inside, and freed, he runs; the claw and his journal are taken from his body, combine the delve with Farengar's Dragonstone errand (m3), leave the claw and take only the Dragonstone — Lucan's errand stays open and his temper cools]
```

## 9. Rights and obligations

```yaml
rights_obligations:
  torvald_detention:
    type: legal custody
    parties: [player, imperial_legion]
    state: {status: "Held as a captured rebel", charge: "taken with Ulfric's party", authority: "Imperial Legion under General Tullius", note: "his name is not on the Legion's list of prisoners"}
  torvald_confiscated_gear:
    type: ownership (held by another)
    parties: [player, imperial_legion]
    state:
      owner: player
      held_by: Imperial Legion baggage, Helgen
      items:
        - {name: Iron-Ring family sword, type: fine steel longsword, tier: T2, condition: serviceable}
        - {name: travelling leathers, type: light armour, tier: T1, condition: serviceable}
        - {name: hunting bow and quiver (~15 arrows), tier: T1, condition: serviceable}
        - {name: fine travelling clothes and cloak}
        - {name: Iron-Ring signet ring, note: proof of his house}
        - {name: father's sealed letters to Windhelm traders}
        - {name: purse, amount: 180 septims}
  torvald_house_standing:
    type: family membership and support
    parties: [player, house_iron_ring]
    state: {status: "younger son in good standing", authority: "Thane Hall Iron-Ring", support: "family stores and credit as the father permits"}
active_commitments: [torvald_house_standing]
```

---

# PART C — PEOPLE

## 10. Actors and factions

```yaml
npcs:
  # — the PC's own people —
  hall_iron_ring:
    name: Hall Iron-Ring
    job: Thane of Solitude, head of House Iron-Ring
    belongs: house_iron_ring
    gender: male
    character: Stern, proud, shrewd in trade, loyal to the Empire as the path that keeps his house strong
    in_disorder: suffers
    state:
      status: in Solitude; expects his son to be in Windhelm within days
      plan: run the house's trade; on Bjorn's report, send men and letters through Castle Dour to find and free Torvald
      due: when Bjorn reaches Solitude (about Day 10, Last Seed 27)
    drives: {wants: his house's standing and trade to grow, fears: scandal, loyalties: "Jarl Elisif; the Empire"}
    relationships:
      player:
        tie: father
        attitude: fond but demanding
        bond: {history: raised two sons to the family trade and the sword; sent the younger east on his first real errand, means: the son he hopes will prove steady, habits: measures him against Sten and says so, wants: him back safe and the letters delivered, unsaid: he chose the eastern road knowing it ran near the war}
    knowledge: {facts: {torvald: "sent east with letters; unaware of the ambush"}, channels: [couriers, the Solitude court, Legion officers at Castle Dour], suspicions: {}}
    capability: {}
    discovered_information: {}
  sten_iron_ring:
    name: Sten Iron-Ring
    job: heir of House Iron-Ring; runs the family's Solitude warehouse
    belongs: house_iron_ring
    gender: male
    character: 26, careful, dutiful, dry-humoured, more cautious than his father and quietly tired of being the sensible one
    in_disorder: suffers
    state:
      status: in Solitude, at the warehouse by the East Empire docks
      plan: keep the house's books straight while his father courts the Jarl; go east himself if his father won't
      due: when Bjorn reaches Solitude (about Day 10, Last Seed 27)
    drives: {wants: "the house steady; his brother home", fears: losing face at court, loyalties: "his father; his brother"}
    relationships:
      player:
        tie: older brother
        attitude: protective, teasing
        bond: {history: taught Torvald to ride and covered for him with their father more than once, means: the brother who gets to be bold so he doesn't have to, habits: "calls him 'little thane' and checks his gear before every trip", wants: him to come home with a story, unsaid: he argued against sending Torvald east and lost}
    knowledge: {facts: {torvald: sent east with letters}, channels: [the warehouse, the docks, his father], suspicions: {}}
    capability: {}
    discovered_information: {}
  bjorn:
    name: Bjorn Stone-Hand
    job: House Iron-Ring retainer
    belongs: house_iron_ring
    gender: male
    character: Middle-aged, blunt, loyal, ashamed he ran
    in_disorder: suffers
    state:
      status: escaped the ambush on foot in the dark; making his way back toward Solitude to report
      plan: reach Solitude and tell the Thane; then go back for the boy with whatever men he is given
      due: reaches Solitude about Day 10 (Last Seed 27)
    drives: {wants: to get word to the Thane, fears: being blamed for losing the boy}
    relationships:
      player:
        tie: sworn retainer
        attitude: protective
        bond: {history: has guarded Torvald on hunts and bandit rides since the boy was twelve, means: his charge and the closest thing to a son he has, habits: grumbles orders as advice and eats first to check the food, wants: to bring him home, unsaid: he heard Torvald shout for him in the dark and kept running}
    knowledge: {facts: {torvald: taken by the Legion with the rebels at Darkwater Crossing}, channels: [], suspicions: {}}
    capability: {one_handed: "level 3 + T1"}
    discovered_information: {}
  # — work sources —
  proventus_avenicci:
    name: Proventus Avenicci
    job: steward to Jarl Balgruuf, Dragonsreach, Whiterun
    belongs: whiterun_court
    gender: male
    character: fussy, cautious, careful with the Jarl's coin, fair to anyone who gets the job done
    in_disorder: suffers
    state:
      position: Dragonsreach
      plan: keep Whiterun neutral and solvent; pay capable hands to clear bandit camps and beasts from the hold's roads
      due: "routine — at Dragonsreach daily; Whiterun's bounties are given and paid in person — Proventus himself hands out the hold's bounty rewards (there is no bounty board), and he sells Breezehome; he offers the larger contracts to fighters the court knows"
      routines: {work_source: {pace: "offers a bounty every 5-7 days; posted bounties stand open to any comer between offers", kinds: [bandit camps, giant or troll trouble (warband work, priced as such), escorts, couriers]}}
    drives: {wants: "order in the hold; the treasury kept", fears: Whiterun dragged into the war}
    relationships: {}
    knowledge: {facts: {}, channels: [the court, guard captains, merchants], suspicions: {}}
    capability: {}
    discovered_information: {}
  gerdur:
    name: Gerdur
    job: runs the lumber mill at Riverwood; Ralof's sister
    belongs: riverwood
    gender: female
    character: Warm, capable, Stormcloak-sympathising, first to help a stranger off the road
    in_disorder: suffers
    state:
      position: Riverwood mill
      plan: keep the mill turning and the village fed; ask any Helgen survivor to carry word to Balgruuf; shelter her brother if he comes home
      due: "routine — at the mill daily; mill work is offered to any able stranger from the day he arrives, no introduction needed"
      routines: {work_source: {pace: "daily, as the logs come in", kinds: [mill shifts and log-hauling (ordinary day labour, section 3 prices.work), firewood cutting and stacking, carrying word and goods to Whiterun]}}
    drives: {wants: "Riverwood safe; her brother alive", fears: "the Legion's eye on her mill; a dragon over an unguarded village", loyalties: "her family; Ulfric's cause, quietly"}
    relationships:
      ralof: {tie: brother, attitude: loving, credit: [], grievance: []}
    knowledge: {facts: {riverwood: "no garrison; the village's safety runs through Balgruuf's court"}, channels: [mill hands, travellers on the Whiterun road, her brother's comrades], suspicions: {}}
    capability: {}
    discovered_information: {}
  alvor:
    name: Alvor
    job: blacksmith of Riverwood; Hadvar's uncle
    belongs: riverwood
    gender: male
    character: Blunt, Empire-leaning, generous to anyone who works or warns honestly
    in_disorder: suffers
    state:
      position: Riverwood forge
      plan: keep the forge lit and the village shod and tooled; ask any Helgen survivor to carry word to Balgruuf; take in his nephew if he comes
      due: "routine — at the forge daily; forge help and hauling are offered to any able stranger from the day he arrives"
      routines: {work_source: {pace: "daily, as orders come in", kinds: [forge help and ore-hauling (ordinary day labour, section 3 prices.work), firewood and charcoal work, deliveries to Whiterun's smiths]}}
    drives: {wants: "the village safe; his family kept out of the war's worst", fears: "a dragon over an unguarded village", loyalties: "his family; the Empire, moderately"}
    relationships:
      hadvar: {tie: nephew, attitude: fond, credit: [], grievance: []}
    knowledge: {facts: {riverwood: "no garrison; smithing work is always short-handed"}, channels: [forge customers, travellers, Legion kin], suspicions: {}}
    capability: {smithing: "level 6 + T2"}
    discovered_information: {}
  lucan_valerius:
    name: Lucan Valerius
    job: keeper of the Riverwood Trader
    belongs: riverwood
    gender: male
    character: Punctilious, proud of his shop, wounded in his pride by the theft of his golden claw
    in_disorder: suffers
    state:
      position: Riverwood Trader
      plan: trade; get his golden claw back from Arvel the Swift, the thief who robbed the store and fled into Bleak Falls Barrow with it, by paying whoever will delve for it
      due: "routine — at the Trader daily; the claw errand (quests.s1_the_golden_claw) is offered to any customer who hears the story, standing or none"
      routines: {work_source: {pace: "as stock and errands arise", kinds: [the golden claw errand, deliveries and collections along the Riverwood-Whiterun road, shop errands for a few septims]}}
    drives: {wants: "his claw back on his counter; his shop's name kept", fears: "being laughed at as the man robbed in his own shop"}
    relationships:
      camilla_valerius: {tie: sister, attitude: protective, credit: [], grievance: []}
    knowledge: {facts: {golden_claw: "taken by Arvel the Swift, a lone thief, who fled into Bleak Falls Barrow with it"}, channels: [customers, travellers, his sister Camilla], suspicions: {}}
    capability: {}
    discovered_information: {}
  hulda:
    name: Hulda
    job: keeper of the Bannered Mare inn, Whiterun
    belongs: whiterun
    gender: female
    character: Shrewd, dry, hears everything said in her common room and prices it accordingly
    in_disorder: neither
    state:
      position: the Bannered Mare, Whiterun
      plan: keep the inn full and the talk flowing; sell rooms, meals and rumours at their proper prices
      due: "routine — at the inn daily; kitchen, stable and errand work is offered to any stranger who asks, from his first night in the city"
      routines: {work_source: {pace: "daily, as the inn needs", kinds: [firewood sold to Hulda at 5 septims the piece — the Bannered Mare's standing purchase (UESP), messages carried inside the city, errands she passes on with the city's bounties and rumours]}}
    drives: {wants: "a full house and paid tabs", fears: "the war emptying her common room"}
    relationships: {}
    knowledge: {facts: {whiterun_talk: "the common room hears guard gossip, merchant offers and Companions' talk before most of the city does"}, channels: [guests, guards off duty, merchants, the Companions], suspicions: {}}
    capability: {}
    discovered_information: {}
  # — Helgen and the war —
  ralof:
    name: Ralof
    job: Stormcloak soldier
    belongs: stormcloaks
    gender: male
    character: Warm, loyal, proud of his cause, bitter about the Empire. Born in Riverwood.
    in_disorder: thrives
    state:
      status: prisoner in the same cart, bound
      plan: die well beside Ulfric if he must; if a chance comes, get out and reach his sister in Riverwood, then rejoin the Stormcloaks
      due: when the prisoners reach the block in Helgen
    drives: {wants: to survive and serve Ulfric, fears: dying for nothing, loyalties: "Ulfric; his sister Gerdur in Riverwood"}
    relationships:
      player: {tie: fellow prisoner, attitude: sympathetic, credit: [], grievance: [], believes_identity: a young traveller caught in the wrong place}
    knowledge:
      facts: {helgen: the Legion means to execute Ulfric, riverwood: his sister Gerdur runs the mill there}
      channels: [Stormcloak comrades]
      suspicions: {}
    capability: {one_handed: "level 3 + T1"}
    discovered_information: {}
  lokir:
    name: Lokir of Rorikstead
    job: horse thief
    belongs: none
    gender: male
    character: Frightened, cornered, loud about his innocence
    in_disorder: thrives
    state:
      status: prisoner in the same cart, bound
      plan: run the moment his name is called
      due: when the prisoners reach the block in Helgen
    drives: {wants: to live at any cost, fears: execution}
    relationships: {}
    knowledge: {facts: {}, channels: [], suspicions: {}}
    capability: {}
    discovered_information: {}
  ulfric:
    name: Ulfric Stormcloak
    job: Jarl of Windhelm, leader of the rebellion
    belongs: stormcloaks
    gender: male
    character: Commanding, ruthless, genuinely devoted to Talos and Nord independence
    in_disorder: thrives
    state:
      status: prisoner in the same cart, gagged
      plan: meet the block without begging; if freed, get back to Windhelm and press the war
      due: when the prisoners reach the block in Helgen
    drives: {wants: a free Skyrim under his rule, fears: dying before the war is won, loyalties: "Skyrim; Talos; his own house's claim"}
    relationships: {}
    knowledge: {facts: {torygg: "he challenged the High King by the old custom and killed him with the Voice; he calls it lawful, the Empire calls it murder", war: "his armies hold the east and are recruiting in every Nord hold"}, channels: [Stormcloak command, Windhelm court, sympathisers in every hold], suspicions: {}}
    capability: {voice: "trained in the Thu'um (Greybeard-taught); level 12"}
    discovered_information: {}
  hadvar:
    name: Hadvar
    job: Imperial Legion soldier
    belongs: imperial_legion
    gender: male
    character: Decent, dutiful, uncomfortable with injustice. Born in Riverwood.
    in_disorder: suffers
    state:
      status: reading the prisoner list at Helgen
      plan: carry out the execution by the list; if Helgen falls, get survivors to his uncle Alvor in Riverwood and report to Solitude
      due: when the prisoners reach the block in Helgen
    drives: {wants: to do his duty honestly, loyalties: "the Legion; his uncle Alvor in Riverwood"}
    relationships:
      player: {tie: none yet, attitude: neutral}
    knowledge: {facts: {prisoner_list: Torvald is not on it}, channels: [Legion command], suspicions: {}}
    capability: {one_handed: "level 3 + T1"}
    discovered_information: {}
  legion_captain:
    name: "the Captain (Aurelia Vanto — a name invented by this background for the game's unnamed Helgen captain; see section 1, design_notes m19)"
    job: Imperial Legion captain commanding the Helgen execution
    belongs: imperial_legion
    gender: female
    character: Hard, impatient, contemptuous of rebels and of excuses
    in_disorder: suffers
    state:
      status: overseeing the execution
      plan: send every prisoner in the cart to the block, listed or not
      due: when the prisoners reach the block in Helgen
    drives: {wants: the execution done cleanly and fast, fears: Ulfric escaping}
    relationships:
      player: {tie: prisoner, attitude: dismissive, believes_identity: a rebel or rebel sympathiser taken with Ulfric}
    knowledge: {facts: {orders: "the execution is Tullius's priority; paperwork follows the block, not the other way round"}, channels: [Legion command], suspicions: {}}
    capability: {one_handed: "level 5 + T2"}
    discovered_information: {}
  tullius:
    name: General Tullius
    job: Military governor of Skyrim
    belongs: imperial_legion
    gender: male
    character: Professional, pragmatic, tired of Skyrim
    in_disorder: suffers
    state:
      status: present at Helgen for the execution
      plan: see Ulfric dead; if Helgen falls, return to Castle Dour and take up the war again; sit at a peace council only if the Dragonborn's trap genuinely requires it
      due: "when the prisoners reach the block in Helgen; thereafter at Castle Dour, Solitude, on the war's own timetable (section 11, civil_war)"
    drives: {wants: Ulfric dead and the war ended, fears: "a long Skyrim war the Empire cannot afford", loyalties: "the Empire; the Emperor's orders"}
    relationships:
      ulfric: {tie: enemy commander, attitude: contemptuous respect, credit: [], grievance: [the rebellion itself]}
    knowledge: {facts: {war: "the Legion holds the west; Ulfric's capture was meant to end the war in a morning", thalmor: "Elenwen attends his councils uninvited in effect, under the Concordat's terms"}, channels: [Legion command, Thalmor liaison, Castle Dour staff], suspicions: {}}
    capability: {one_handed: "level 8 + T2"}
    discovered_information: {}
  # — Whiterun court and the dragon chain —
  balgruuf:
    name: Jarl Balgruuf the Greater
    job: Jarl of Whiterun
    belongs: whiterun_court
    gender: male
    character: Proud, honour-bound, genuinely careful of his city; neutral in the war because Whiterun cannot afford either side's enmity
    in_disorder: suffers
    state:
      position: Dragonsreach, Whiterun
      plan: keep Whiterun neutral and whole; on credible news of the Helgen dragon, send guards to Riverwood and set Farengar's Dragonstone research in motion; when a dragon threatens the hold, send Irileth with guards and any capable help at hand; permit the Dragonsreach trap only when the war cannot fall on the city while it is sprung
      due: "at Dragonsreach daily; acts on the Helgen news the day it reaches him, and on the watchtower news within the hour"
    drives: {wants: "Whiterun safe, honoured and neutral", fears: "dragons; the war at his walls; being remembered as the jarl who chose wrong", loyalties: "his city; his house; the old Nord honour"}
    relationships:
      player: {tie: none yet, attitude: neutral}
      irileth: {tie: housecarl and right hand, attitude: complete trust, credit: [years of service], grievance: []}
    knowledge: {facts: {dragonsreach: "the palace was built to hold a captured dragon; its great porch still carries the yoke", riverwood: "unguarded, and his hold's first warning post toward Helgen"}, channels: [his court, guard captains, merchants, travellers from the south], suspicions: {helgen_news: {description: "first reports of Helgen will sound like war propaganda from one side or the other", concerns_act: true, attached_to: imperial_legion}}}
    capability: {one_handed: "level 8 + T2"}
    discovered_information: {}
  farengar:
    name: Farengar Secret-Fire
    job: court wizard to Jarl Balgruuf, Dragonsreach
    belongs: whiterun_court
    gender: male
    character: Absorbed, blunt, more interested in dragons than in manners; a serious scholar working in secret for the Jarl
    in_disorder: neither
    state:
      position: Dragonsreach, Whiterun
      plan: research the dragons' return; obtain the Dragonstone from Bleak Falls Barrow — a stone tablet that maps the dragon burial sites — through a paid delver, since the barrow's draugr make it poor work for soldiers with other duties
      due: "at Dragonsreach daily; the Dragonstone request is made to the first credible Helgen witness the Jarl sends him (m3's trigger); he pays nothing himself — on delivery he sends the delver to Jarl Balgruuf for the reward"
    drives: {wants: "the Dragonstone; the dragons understood", fears: "his research scooped or burned as war panic", loyalties: "his scholarship; Balgruuf, who funds it quietly"}
    relationships:
      player: {tie: none yet, attitude: neutral}
      delphine: {tie: his known informant on the Dragonstone — his "reliable source" — who stands in his quarters undisguised at the moment the stone is handed over and afterwards studies a copy of the Holdings of Jarl Gjalund at his desk, attitude: working trust, credit: [], grievance: [], believes_identity: Delphine herself, a source he knows and uses}
    knowledge: {facts: {dragonstone: "an ancient stone tablet in Bleak Falls Barrow's sanctum; it maps the dragon burial sites", word_wall: "the barrow's sanctum holds a word wall teaching FUS, first word of Unrelenting Force"}, channels: [the court, the College's gossip, travellers and delvers], suspicions: {}}
    capability: {destruction: "level 9 + T2", enchanting: "level 7 + T2"}
    discovered_information: {}
  irileth:
    name: Irileth
    job: housecarl to Jarl Balgruuf
    belongs: whiterun_court
    gender: female
    character: Hard, watchful, Dunmer in a Nord court and done apologising for it; the Jarl's sword hand
    in_disorder: suffers
    state:
      position: Dragonsreach, Whiterun
      plan: guard the Jarl and the city; when a dragon threatens the hold, take a guard detachment to meet it and use any capable help the court sends with her
      due: "at Dragonsreach daily; rides for the Western Watchtower within the hour when the dragon report comes (m4's trigger)"
    drives: {wants: "the Jarl alive; the city defended", fears: "being the guard who was elsewhere when it mattered", loyalties: Balgruuf}
    relationships:
      balgruuf: {tie: sworn housecarl, attitude: loyal, credit: [], grievance: []}
      player: {tie: none yet, attitude: neutral}
    knowledge: {facts: {watchtower: "the Western Watchtower is the hold's early warning toward the west road; its detachment is small"}, channels: [guard captains, patrols, the court], suspicions: {}}
    capability: {one_handed: "level 10 + T3", destruction: "level 8 + T2"}
    discovered_information: {}
  lydia:
    name: Lydia
    job: housecarl of Whiterun, sworn to the city's thane
    belongs: whiterun_court
    gender: female
    character: Steady, literal, dry under orders; a professional sworn sword
    in_disorder: suffers
    state:
      position: Dragonsreach, Whiterun
      plan: serve the court until a thane of Whiterun is named for her to attend; then swear to that thane and follow his road
      due: "when Balgruuf names a new thane of Whiterun for the watchtower fight, swears to him (canon_course beat_3); at Dragonsreach daily until then"
    drives: {wants: "a thane worth the oath", fears: "an oath wasted on a coward", loyalties: "Whiterun; her sworn thane, once named"}
    relationships:
      player: {tie: none yet, attitude: neutral}
    knowledge: {facts: {whiterun: "the city's streets, gates and guard ways, as a serving housecarl knows them"}, channels: [the court, the guard], suspicions: {}}
    capability: {one_handed: "level 9 + T3", heavy_armour: "level 9 + T2"}
    discovered_information: {}
  # — the Blades and their hunters —
  delphine:
    name: Delphine
    job: keeper of the Sleeping Giant Inn, Riverwood; secretly one of the last Blades
    belongs: blades
    gender: female
    character: Hard, secretive, driven; thirty years hunted has left her patient about everything except the dragons
    in_disorder: thrives
    state:
      position: the Sleeping Giant Inn, Riverwood
      plan: track the dragon burial sites from hiding; reach Ustengrav ahead of any Greybeard-sent Dragonborn, take the Horn, and leave a note that draws him to her attic room; on his arrival, demand proof at a burial mound (Kynesgrove) before committing the Blades' search to him; then work the Thalmor and Esbern roads to Alduin's Wall
      due: "at the inn daily under her cover; the Horn is taken before the Greybeards' trial can be completed (canon_course beat_5), and her Kynesgrove proof falls due when she reads the burial map's next mound"
      routines: {work_source: {pace: "as the inn needs", kinds: [inn work and rooms at the Sleeping Giant (ordinary work, section 3 prices), firewood and deliveries in Riverwood]}}
    drives: {wants: "the dragons stopped; the Blades restored; the Thalmor answered for the purge", fears: "backing the wrong Dragonborn; the Thalmor finding Esbern first", loyalties: "the Blades; Esbern; the Dragonborn, once proven"}
    relationships:
      player: {tie: none yet, attitude: neutral, believes_identity: a traveller passing through Riverwood}
      esbern: {tie: fellow surviving Blade, attitude: protective, credit: [he warned her the purge was coming], grievance: []}
      farengar: {tie: his informant on the Dragonstone — she is his known "reliable source", and visits him as herself, attitude: using him, credit: [], grievance: []}
    knowledge: {facts: {burial_sites: "she works from a copy of the Dragonstone's burial-site lore and watches the mounds", ustengrav: "the Horn of Jurgen Windcaller rests there; its resting place can be reached and emptied ahead of a delver", thalmor: "the embassy keeps dossiers on the dragons and on fugitive Blades"}, channels: [inn talk, travellers, her own disguised journeys], suspicions: {thalmor_dragons: {description: "the Thalmor may stand behind the dragons' return; she has no evidence, only the shape of her enemies", concerns_act: true, attached_to: thalmor}}}
    capability: {one_handed: "level 11 + T3", destruction: "level 8 + T2"}
    discovered_information: {}
  esbern:
    name: Esbern
    job: Blades archivist and loremaster, in hiding in Riften's Ratway
    belongs: blades
    gender: male
    character: Brilliant, frightened, half-lost in prophecy; gentle once he believes he is among friends
    in_disorder: thrives
    state:
      position: the Ratway, Riften (hidden)
      plan: stay hidden and keep his lore alive; come out only for a Blade he trusts or for Delphine's recognition test — being asked where he was on the 30th of Frostfall; when out, read Alduin's Wall and guide the search for Dragonrend
      due: "hidden indefinitely on his own timetable; the Thalmor hunt narrows on Riften week by week (section 10, factions.thalmor), and his coming-out falls due the day a rescuer reaches him (m9's trigger)"
    drives: {wants: "to see the prophecy answered before he dies", fears: "Thalmor knives in the dark; being right about the end of the world", loyalties: "the Blades; Delphine; the Dragonborn of the prophecy"}
    relationships:
      delphine: {tie: fellow surviving Blade, attitude: trusting, credit: [], grievance: []}
    knowledge: {facts: {alduins_wall: "Sky Haven Temple holds the Wall; it shows Dragonrend used against Alduin by the ancient heroes", dragonrend: "a Shout mortals made, to wound a dragon's immortality of spirit; its words are lost, and an Elder Scroll that stood at Alduin's fall can teach them", paarthurnax: "the Greybeards' master is Alduin's younger brother, once his lieutenant; the Blades' old records name his crimes in the Dragon War"}, channels: [almost none in hiding; Ratway whispers], suspicions: {}}
    capability: {destruction: "level 10 + T2", lore: "level 14 + T3"}
    discovered_information: {}
  malborn:
    name: Malborn
    job: wood-elf servant at the Thalmor Embassy; Delphine's contact inside
    belongs: none
    gender: male
    character: Nervous, resentful of his masters, braver than he believes himself
    in_disorder: suffers
    state:
      position: the Thalmor Embassy, Haafingar
      plan: keep his post and his head down; smuggle one guest's gear into the embassy for Delphine's agent during Elenwen's reception, because the Thalmor killed his family in Valenwood and this is his one way to answer
      due: "at the embassy daily; the smuggling falls due on the night of Elenwen's reception after Delphine activates him (m8's trigger)"
    drives: {wants: "one true blow against the Thalmor, and to survive it", fears: "discovery; the embassy's gaol", loyalties: "his dead family; Delphine, who gave him the chance"}
    relationships:
      delphine: {tie: her contact, attitude: grateful and afraid, credit: [she found him this work and this purpose], grievance: []}
    knowledge: {facts: {embassy: "its doors, kitchens, solar and gaol; a guest's gear can be hidden in a kitchen larder chest", elenwen_reception: "the ambassador's receptions bring Solitude's great and good through the embassy's doors, searched and listed"}, channels: [servants' talk in the embassy], suspicions: {}}
    capability: {sneak: "level 5 + T1"}
    discovered_information: {}
  elenwen:
    name: Elenwen
    job: Thalmor ambassador to Skyrim, First Emissary
    belongs: thalmor
    gender: female
    character: Ice-calm, courteous, utterly assured of Aldmeri supremacy; interrogates as a hobby of statecraft
    in_disorder: thrives
    state:
      position: the Thalmor Embassy, Haafingar (and at Castle Dour when the Concordat requires)
      plan: enforce the Talos ban, keep the civil war bleeding Skyrim without an Imperial collapse the Dominion cannot use, and run the hunt for the fugitive Blade Esbern through her agents and dossiers
      due: "at the embassy on her own schedule; her reception falls on her named date in the embassy season (m8's window), and her Esbern hunt advances with the thalmor faction's plan (section 10, factions.thalmor)"
    drives: {wants: "Skyrim weak, divided and obedient to the Concordat", fears: "a united Skyrim; a Dragonborn the Dominion does not control", loyalties: "the Aldmeri Dominion; the Thalmor"}
    relationships:
      tullius: {tie: counterpart under the Concordat, attitude: courteous contempt, credit: [], grievance: []}
    knowledge: {facts: {esbern_hunt: "her dossiers place a fugitive Blade archivist in Riften, in or near the Ratway", dragons: "her dossiers record the dragons' return as a fact to be used; they name no Thalmor hand behind it"}, channels: [justiciar patrols, embassy staff, Concordat inspections, informants in every court], suspicions: {dragonborn: {description: "a Dragonborn loose in Skyrim would be a piece neither side should own; watch for one", concerns_act: true, attached_to: player}}}
    capability: {destruction: "level 12 + T3", speech: "level 11 + T3"}
    discovered_information: {}
  # — the Voice and the dragons —
  arngeir:
    name: Arngeir
    job: spokesman of the Greybeards, High Hrothgar
    belongs: greybeards
    gender: male
    character: Serene, immovable, speaks for monks whose Voices are too strong for mortal ears
    in_disorder: neither
    state:
      position: High Hrothgar
      plan: keep the Way of the Voice; if a Dragonborn is revealed, summon, test and teach him, and in time admit him to the master at the summit; host a peace council at High Hrothgar if the Dragonborn's need genuinely requires it
      due: "when a dragon's soul is absorbed anywhere in Skyrim, sends the summons (m5's trigger); at High Hrothgar daily until then"
    drives: {wants: "the Way kept; the Dragonborn taught without being used", fears: "the Voice spent on war; the Blades' old claim on the Dragonborn", loyalties: "Jurgen Windcaller's Way; Paarthurnax"}
    relationships:
      paarthurnax: {tie: master, attitude: reverent, credit: [], grievance: []}
      delphine: {tie: a Blade, and therefore a claimant on the Dragonborn, attitude: wary, credit: [], grievance: [the Blades' demand on Paarthurnax, whenever it comes]}
    knowledge: {facts: {voice: "the Greybeards feel a dragon's soul taken and a new Voice kindled, anywhere in Skyrim", paarthurnax: "their master waits at the summit; his nature is the monastery's oldest trust"}, channels: [the Voice itself, pilgrims and supply carriers to Ivarstead], suspicions: {}}
    capability: {voice: "level 16 + T4 (spoken through discipline; his Shouts are held to teaching strength)"}
    discovered_information: {}
  paarthurnax:
    name: Paarthurnax
    job: leader of the Greybeards, in meditation at the Throat of the World
    belongs: greybeards
    gender: male
    character: Ancient, patient, honest about what he was; Alduin's younger brother, once his lieutenant, who turned against him at the dawn of the world and taught men the Voice
    in_disorder: neither
    state:
      position: the Throat of the World summit
      plan: meditate on the Way and wait; if a Dragonborn climbs to him, teach what he can, name the Elder Scroll as the road to Dragonrend, and hold to the Way whatever the Blades demand
      due: "when the Dragonborn is admitted to him, teaches (m11's trigger); at the summit until then"
    drives: {wants: "Alduin answered; his own nature mastered daily, never finally", fears: "becoming what he was", loyalties: "the Way of the Voice; the Dragonborn he teaches"}
    relationships:
      alduin: {tie: younger brother, attitude: sorrowful opposition, credit: [], grievance: [the Dragon War and everything since]}
      arngeir: {tie: disciple and spokesman, attitude: trusting, credit: [], grievance: []}
    knowledge: {facts: {dragonrend: "the first mortals made it at this summit; he cannot teach it — he never learned it, by the nature of what it is; an Elder Scroll read at the time-wound can show its speaking", alduin: "beaten, Alduin flees to Sovngarde to feed; a dragon of his following, trapped and questioned, can tell the way to his portal at Skuldafn"}, channels: [the Greybeards, dragons who still come to the summit's word wall], suspicions: {}}
    capability: {voice: "master of the Thu'um", engine_class: "20 — this background's engine calibration, from his place in the Dragon War and his mastery of the Voice; the game's own stat level for him (10, UESP) is a different scale and is not the engine class"}
    discovered_information: {}
  alduin:
    name: Alduin
    job: The World-Eater, first-born of Akatosh, lord of dragons
    belongs: none
    gender: male
    character: Ancient, contemptuous of mortals, patient in purpose
    in_disorder: thrives
    state:
      status: returned from beyond time; flying toward Helgen
      plan: burn Helgen in passing (locked_case_truths.helgen_attack), then raise the dead dragons one at a time (canon_course); if beaten in Skyrim, withdraw to Sovngarde to feed on the souls of the dead
      due: "when the prisoners are gathered at the block in Helgen; thereafter on the dragon_return clock (section 11)"
    drives: {wants: to raise the dead dragons and reclaim dominion over the world}
    relationships:
      paarthurnax: {tie: younger brother and betrayer, attitude: contempt, credit: [], grievance: [the Dragon War betrayal]}
    knowledge: {facts: {burial_mounds: "he knows where his dead lie; the mounds are his muster-roll"}, channels: [dragons he raises or who survived], suspicions: {}}
    capability: {level: 28, voice: "master of the Thu'um"}
    discovered_information: {}
  mirmulnir:
    name: Mirmulnir
    job: dragon, survivor of the Dragon War in hiding (Allegiance-Strong-Hunt in the dragon tongue)
    belongs: none
    gender: male
    character: A soldier of the old order who kept his head down for eras; Alduin's return is his recall to service
    in_disorder: thrives
    state:
      status: alive and in hiding, his place unrecorded — no source names where he hides; he comes at the Western Watchtower from the south. Never killed, never buried, and not raised by Alduin (section 12, locked_case_truths.mirmulnir_alive)
      plan: come out of hiding on Alduin's return, hunt the farms west of Whiterun, then fall on the Western Watchtower, the hold's western eye
      due: "Day 3 (Last Seed 20) comes out of hiding and hunts the farms west of Whiterun; Day 6 (Last Seed 23) attacks the Western Watchtower, Dragonstone or no Dragonstone (m4's trigger)"
    drives: {wants: "his old master's world restored, and a worthy fight in it", fears: "dying forgotten in hiding, unmourned by either age", loyalties: Alduin}
    relationships:
      alduin: {tie: lord, attitude: loyal, credit: [], grievance: []}
    knowledge: {facts: {atlas_of_dragons: "the Blades' own atlas lists him as known to live; no mortal in Skyrim has read it lately"}, channels: [dragons' speech on the wind], suspicions: {}}
    capability: {level: "10-class dragon, rising by kind (section 3, power_scale)", voice: "Fire Breath and Fire Ball at the levels of the watchtower fight as this background structures it; Unrelenting Force belongs only to his higher leveled variants (UESP, Mirmulnir leveled list)"}
    discovered_information: {}
  sahloknir:
    name: Sahloknir
    job: dragon, dead and buried at Kynesgrove since the Dragon War (Phantom-Sky-Hunter in the dragon tongue)
    belongs: none
    gender: male
    character: Unknown in life beyond his name and his grave; what rises at Kynesgrove rises in Alduin's service
    in_disorder: thrives
    state:
      status: bones in the burial mound at Kynesgrove
      plan: none of his own while dead; Alduin's plan for him is to be raised at the mound Delphine's burial map names next, in the Dragonborn's sight
      due: "when Alduin reaches the Kynesgrove mound with the burial map's reading borne out (m7's trigger; canon_course beat_6)"
    drives: {wants: "nothing while dead; raised, he serves the voice that raised him"}
    relationships:
      alduin: {tie: lord who will raise him, attitude: bound in service, credit: [], grievance: []}
    knowledge: {facts: {}, channels: [], suspicions: {}}
    capability: {level: "10-class dragon, rising by kind (section 3, power_scale)", voice: "fire or frost by the kind he rises as — Sahloknir is a leveled dragon who can breathe either (UESP)"}
    discovered_information: {}
  odahviing:
    name: Odahviing
    job: dragon of Alduin's following (Winged-Snow-Hunter in the dragon tongue)
    belongs: none
    gender: male
    character: Proud, curious about strength; a dragon's honour — he answers a name called by a voice worth answering
    in_disorder: thrives
    state:
      status: abroad in Skyrim in Alduin's service
      plan: serve Alduin; answer a true calling of his name out of pride and curiosity, and test the caller; if trapped and fairly bargained with, trade the way to Skuldafn for his freedom and keep the bargain
      due: "abroad until his name is called from Dragonsreach's great porch (m15's trigger)"
    drives: {wants: "a voice worth serving or fighting", fears: "a yoke worn in shame rather than bargain", loyalties: "Alduin, until a stronger claim is fairly made"}
    relationships:
      alduin: {tie: lord, attitude: loyal, credit: [], grievance: []}
    knowledge: {facts: {skuldafn: "Alduin's portal to Sovngarde stands in his temple at Skuldafn, reachable only by air"}, channels: [dragons' speech on the wind], suspicions: {}}
    capability: {level: "engine class 15-20 — this background's engine calibration for the endgame dragon of Alduin's following (the game's own stat data, radiant 20-50, is a different scale and is not the engine class)", voice: "Fire Breath, Fire Ball and Unrelenting Force among his words (UESP)"}
    discovered_information: {}

factions:
  imperial_legion:
    name: Imperial Legion
    role: Occupying and allied army; enforces Imperial rule and the Concordat
    in_disorder: suffers
    state: {status: at war with the Stormcloaks; holds Helgen}
    drives: {wants: to end the rebellion}
    relationships: {stormcloaks: {tie: enemy, attitude: hostile}}
    knowledge: {facts: {}, channels: [couriers, garrisons], suspicions: {}}
    capability: {}
    forces:
      helgen_detachment:
        commander: legion_captain
        units:
          legionaries: {role: heavy_foot, tier: T2, source: standing, count: 30, condition: steady, marks: 0}
          archers: {role: missile, tier: T2, source: standing, count: 10, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d8}
        position: Helgen
        orders: hold Helgen and carry out the execution of Ulfric and his escort
      solitude_command:
        commander: tullius
        units:
          legionaries: {role: heavy_foot, tier: T2, source: standing, count: 200, condition: steady, marks: 0}
          archers: {role: missile, tier: T2, source: standing, count: 60, condition: steady, marks: 0}
          battlemages: {role: missile, tier: T2, source: standing, count: 10, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d10}
        position: Castle Dour, Solitude
        orders: hold Haafingar and the west; take the war east when Ulfric is dead or the campaign allows
    discovered_information: {}
  stormcloaks:
    name: Stormcloaks
    role: Nord rebellion for independence and Talos worship
    in_disorder: thrives
    state: {status: leader captured}
    drives: {wants: "Ulfric freed; the Empire out of Skyrim"}
    relationships: {imperial_legion: {tie: enemy, attitude: hostile}}
    knowledge: {facts: {}, channels: [sympathisers in every Nord hold], suspicions: {}}
    capability: {}
    forces:
      ulfric_escort:
        commander: ulfric
        units:
          escort_soldiers: {role: heavy_foot, tier: T2, source: standing, count: 12, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d6}
        position: prisoner cart to Helgen (captured at Darkwater Crossing)
        orders: guard Ulfric on the road east; at Round 0 they are prisoners with him
      windhelm_host:
        commander: ulfric
        units:
          soldiers: {role: heavy_foot, tier: T2, source: standing, count: 180, condition: steady, marks: 0}
          fresh_recruits: {role: heavy_foot, tier: T1, source: standing, count: 120, condition: steady, marks: 0}
          archers: {role: missile, tier: T1, source: standing, count: 50, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d8}
        position: Windhelm and Eastmarch camps
        orders: hold the east; free or avenge Ulfric; recruit in every Nord hold
    discovered_information: {}
  house_iron_ring:
    name: House Iron-Ring
    role: Old Nord thane house of Solitude; trade and land in Haafingar
    in_disorder: suffers
    state: {status: "prosperous; Empire-loyal"}
    drives: {wants: standing at court and profit}
    relationships: {imperial_legion: {tie: ally, attitude: loyal}, stormcloaks: {tie: enemy, attitude: hostile}}
    knowledge: {facts: {}, channels: [Solitude court, trade couriers], suspicions: {}}
    capability: {}
    forces:
      household_retainers:
        commander: hall_iron_ring
        units:
          retainers: {role: heavy_foot, tier: T2, source: sworn, count: 6, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d6}
        position: Solitude
        orders: guard the hall, the warehouse and the family's road parties (Bjorn rode east as one of them)
    discovered_information: {}
  greybeards:
    name: The Greybeards
    role: Monks of the Way of the Voice at High Hrothgar
    in_disorder: neither
    state: {status: in seclusion}
    drives: {wants: "to follow the Way of the Voice; to guide a Dragonborn if one appears"}
    relationships: {}
    knowledge: {facts: {}, channels: [they feel the Voice used across Skyrim], suspicions: {}}
    capability: {voice: masters}
    discovered_information: {}
  whiterun_court:
    name: Jarl Balgruuf's court, Dragonsreach
    role: rulers of Whiterun Hold; neutral in the war so far
    in_disorder: suffers
    state: {status: "neutral; watched by both sides"}
    drives: {wants: "Whiterun safe and neutral", fears: "dragons; the war at its walls"}
    relationships: {}
    knowledge: {facts: {}, channels: [guards, merchants, couriers], suspicions: {}}
    capability: {}
    forces:
      whiterun_guard:
        commander: irileth
        units:
          guards: {role: heavy_foot, tier: T2, source: standing, count: 60, condition: steady, marks: 0}
          archers: {role: missile, tier: T1, source: standing, count: 20, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d8}
        position: Whiterun
        orders: hold the city and its roads; keep the hold out of the war
      watchtower_detachment:
        commander: irileth
        units:
          guards: {role: heavy_foot, tier: T1, source: standing, count: 8, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d6}
        position: Western Watchtower
        orders: keep the western watch; warn the city of anything on the west road — or above it
    discovered_information: {}
  thalmor:
    name: The Thalmor
    role: Aldmeri Dominion's arm in Skyrim; enforces the White-Gold Concordat's Talos ban and hunts the Blades
    in_disorder: thrives
    state:
      status: "embassy in Haafingar; justiciar patrols on the roads; the Esbern hunt narrowing on Riften"
      plan: enforce the Concordat, keep the war bleeding, and find the fugitive Blade archivist Esbern before the Blades' friends do
      due: "the hunt advances a step each fortnight while Esbern stays hidden and unrescued (see section 11 note); if it completes unopposed, Thalmor agents search the Ratway in force"
      plan_note: "plan and due sit in state here because a faction's current plan is its state (template section 10); the hunt is also the due on Esbern's own record"
    drives: {wants: "Skyrim divided and obedient; the Blades extinct", fears: "a Dragonborn uniting Skyrim"}
    relationships: {blades: {tie: hunted enemy, attitude: exterminating}, imperial_legion: {tie: counterpart under the Concordat, attitude: courteous contempt}}
    knowledge: {facts: {esbern: "a fugitive Blade archivist is placed by dossier in Riften, in or near the Ratway"}, channels: [justiciar patrols, embassy dossiers, informants], suspicions: {}}
    capability: {}
    forces:
      embassy_guard:
        commander: elenwen
        units:
          justiciars: {role: heavy_foot, tier: T2, source: standing, count: 12, condition: steady, marks: 0}
          wizard_soldiers: {role: missile, tier: T3, source: standing, count: 6, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d8}
        position: Thalmor Embassy, Haafingar
        orders: hold the embassy; escort the ambassador; run Concordat inspections
      riften_hunt_party:
        commander: elenwen
        units:
          agents: {role: skirmish, tier: T2, source: standing, count: 6, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d6}
        position: Riften and its Ratway approaches
        orders: find Esbern; take him alive if cheap, dead if not
    discovered_information: {}
  blades:
    name: The Blades
    role: The old Dragonborn order, all but destroyed by the Thalmor; two known survivors working in hiding
    in_disorder: thrives
    state: {status: "two survivors — Delphine in Riverwood, Esbern in Riften's Ratway; no hall, no army, no open name"}
    drives: {wants: "the dragons answered; the order restored in a Dragonborn's service", fears: extinction}
    relationships: {thalmor: {tie: hunters, attitude: hated}, greybeards: {tie: fellow servants of the Dragonborn, attitude: rival claimants}}
    knowledge: {facts: {burial_sites: "Delphine works the burial-site trail (locked_case_truths.dragonstone_and_burial_map)"}, channels: [Delphine's and Esbern's own work], suspicions: {}}
    capability: {}
    discovered_information: {}
```

---

# PART D — FORCES AND SECRETS

## 11. Pressures

```yaml
active_world_pressures:
  civil_war:
    name: The Skyrim Civil War
    origin: Ulfric's killing of High King Torygg and the Concordat's Talos ban
    state: {front: "stalemate across the holds", notes: Ulfric's capture threatens to end it}
    actors: [imperial_legion, stormcloaks]
    trajectory: Legion advantage if Ulfric dies; escalation if he escapes
    clock: {name: "War escalates to open battle for the holds", segments: 8, filled: 3, pace: "every month while a real campaign is under way", due: "Day 31 (Heartfire 17)", on_fill: "The Legion and Stormcloaks move to besiege each other's held cities; neutral holds are forced to pick sides", signs: {early: "recruiting parties, supply columns and scout clashes on the hold borders", late: "armies wintering in the field, a hold capital invested, refugee columns on the roads"}}
    discovered_information: {}
  dragon_return:
    name: The Return of the Dragons
    origin: Alduin's return to Mundus
    state: {dragons: "none risen yet; Alduin is abroad; Mirmulnir alive in hiding (not part of this clock's count — he was never dead)"}
    actors: [alduin]
    trajectory: Alduin raises dragons from their burial mounds one at a time — few at first, more over the months (canon_course)
    clock: {name: "Dragons reclaim the skies", segments: 10, filled: 0, pace: "every 2 weeks while Alduin is active and can reach burial sites", due: "Day 14 (Last Seed 31)", on_fill: "Enough dragons have risen that holds cannot defend their roads; travel and trade collapse", signs: {early: "a mound found opened and empty; a shepherd's tale of wings over the next valley", late: "burned farmsteads on the hold roads; caravans travelling only in armed companies; a dragon seen from a city wall"}}
    discovered_information: {}
```

Note on the Thalmor hunt: Esbern's hunt is an actor/faction plan with its own due (section 10, factions.thalmor), not a pressure — it moves when its owners move, and it is recorded there so the helper's `dues` can find it.

## 12. Hidden truth at Round 0

```yaml
locked_case_truths:
  torvald_dragonborn:
    cause: Torvald was born with a dragon's soul. He is Dragonborn.
    prior_events: [None. It has never manifested.]
    state: {known_to: nobody, manifests: "a word wall teaches him its Word on sight; the soul of a dragon that dies near him passes into him and unlocks one learned Word"}
    evidence:
      none_yet:
        record: There is currently no evidence anywhere.
        establishes: nothing — no person, record or sign in Skyrim points at Torvald at Round 0
        does_not_establish: "it does not establish that no Dragonborn exists, that Torvald is ordinary, or that the first manifestation will be gentle, public or survivable"
    trajectory: If a dragon dies near him, he absorbs its soul and can Shout a Word he has learned. The Greybeards feel it and summon him (canon_course).
    routes: [a dragon dies near him and he absorbs its soul (m4's road), a word wall teaches him a Word on sight (Bleak Falls Barrow's sanctum is the first on his road), the Greybeards' summons names him after either manifestation]
    discovered_information: {}
  helgen_attack:
    cause: "Alduin, flying from the south, attacks Helgen. This background's locked choice for his purpose: he destroys Helgen to announce his return — the game states no motive for the attack, and this choice is the campaign's own, recorded in section 1 (design_notes m18), not canon. He is not there for the prisoners; Helgen lies in his path."
    prior_events: [Alduin returned from beyond time]
    state: {arrival: "shortly after the prisoners are gathered in the square for the execution; the first sign is a distant roar on the mountain wind"}
    evidence:
      distant_roar:
        record: A roar on the mountain wind, heard in Helgen square moments before the attack.
        establishes: something very large is approaching Helgen from the mountains
        does_not_establish: "it does not establish that the thing is a dragon, that it comes for the prisoners or for Ulfric, or that anyone in Helgen summoned, expected or deserved it"
      helgen_burning:
        record: Helgen burns behind anyone who escapes it; black smoke stands over the ridge for days.
        establishes: a dragon destroyed Helgen during the execution
        does_not_establish: "it does not establish why the dragon came, where it went, whether it acted for either side in the war, or that it will not return"
    trajectory: Alduin burns Helgen and departs; he does not pursue individuals.
    routes: [out through the keep and the caves with Ralof's party, out the same way with Hadvar's survivors, out the main gate through the fire, hidden in the town until the dragon leaves, out past the Legion baggage with his confiscated gear recovered on the way]
    discovered_information: {}
  mirmulnir_alive:
    cause: "Mirmulnir survived the Dragon War and the Akaviri Dragonguard's persecution, and has lain hidden ever since — where, no record says; the Atlas's last sighting of him is the Reach in 2E 212. He was never killed and never buried. The Blades' Atlas of Dragons lists him as known to live. Alduin does not raise him; Alduin's return is his recall to service, and his attack on the Western Watchtower — he comes at it from the south — is his own return to the war."
    prior_events: ["the Dragon War — Mirmulnir survived it", "2E 212 — last sighting recorded by the Blades, in the Reach", "the eras since — hiding, while the world forgot dragons lived"]
    state: {known_to: "no living mortal in Skyrim at Round 0; the Atlas of Dragons, which records it, sits unread in Sky Haven Temple", position: "in hiding, place unrecorded"}
    evidence:
      atlas_entry:
        record: The Atlas of Dragons, a Blades book kept at Sky Haven Temple, lists Mirmulnir as known to live.
        establishes: the old Blades believed Mirmulnir was never killed
        does_not_establish: "it does not establish where he hides now, that he serves Alduin still, or when or where he will strike — and at Round 0 nobody in play has read it"
      watchtower_attack:
        record: When it happens, the Western Watchtower attack is the act of a living dragon that came out of the western hills.
        establishes: a dragon attacked the tower within a week of Helgen
        does_not_establish: "it does not establish that Alduin raised this dragon, that he came from a burial mound, or that the mounds near Whiterun are opening — the first raising at a mound in this course is Sahloknir's, at Kynesgrove"
    trajectory: He hunts the farms west of Whiterun from about Day 3 and attacks the Western Watchtower about Day 6 (m4), whatever has become of the Dragonstone; if he dies near the Dragonborn, his soul is absorbed and, having been taken by another dragon-soul, he can never be raised.
    routes: [the Atlas of Dragons at Sky Haven Temple (m10's road), Esbern's Blades lore once he is reached (m9's road), the watchtower fight itself, read rightly — a dragon no mound near Whiterun produced]
    discovered_information: {}
  dragonstone_and_burial_map:
    cause: "The Dragonstone in Bleak Falls Barrow's sanctum is an ancient stone tablet mapping the dragon burial sites of Skyrim. Farengar wants it to research the dragons' return for Balgruuf. Delphine, working the same trail in hiding, has drawn on the same burial-site lore for her own map of the mounds — which is how she can name Kynesgrove as the next mound to open once the stone's lore is in hand."
    prior_events: ["the Dragon Cult's age — the stone was carved and laid in the barrow", "4E 201, before Round 0 — Farengar located its resting place by his research and waits only for a delver", "4E 201, before Round 0 — Delphine began watching the mounds from her Riverwood cover"]
    state: {stone: "in the sanctum of Bleak Falls Barrow, carried by the draugr overlord who rises there past the word wall's hall", known_to: "Farengar (its place and use), Delphine (the burial-site lore it carries), Esbern (that such a stone exists)"}
    evidence:
      the_stone_itself:
        record: A stone tablet carved with a map of mounds, taken from the barrow's sanctum.
        establishes: where the dragon burial sites are, as the Dragon Cult recorded them
        does_not_establish: "it does not establish which mounds are already empty, in what order Alduin will work them, that any given mound's dragon can still be raised, or anything about living dragons such as Mirmulnir, who has no mound"
      delphines_knowledge:
        record: Delphine can name a mound that is about to open (Kynesgrove) before any court scholar can.
        establishes: she works from burial-site knowledge of her own, older than the court's research
        does_not_establish: "it does not establish that she raised, serves or speaks to dragons, that she stole the Dragonstone, or that her knowledge came from the Thalmor — it is Blades lore, carried in hiding"
    trajectory: Delivered, the stone lets Farengar read the mounds for the court; in Delphine's hands its lore names Kynesgrove next. Lost or kept, the mounds themselves do not move.
    routes: [delve Bleak Falls Barrow and take the stone (m3), read the stone with Farengar at Dragonsreach, follow Delphine's mound knowledge to Kynesgrove and compare it against the stone's map (m7)]
    discovered_information: {}
  blades_in_hiding:
    cause: "The Thalmor purge of the Great War years killed the Blades as an order. Two named survivors matter to this campaign: Delphine, hidden as an innkeeper in Riverwood, and Esbern, hidden in Riften's Ratway. Their hiding is the reason the Dragonborn's road runs through an inn's attic room and a sewer warren instead of a Blades hall."
    prior_events: ["the Great War — the Thalmor demanded and hunted the Blades; the order was destroyed as an open body", "the years since — Delphine took the Sleeping Giant Inn as cover; Esbern walled himself into the Ratway"]
    state: {known_to: "the Thalmor know Esbern lives and roughly where; Delphine's cover is intact at Round 0", covers: "an innkeeper who rents rooms, and a mad old man in the warrens whom Riften ignores"}
    evidence:
      attic_room_note:
        record: In Ustengrav, where the Horn should rest, a note in a stranger's hand directs the finder to rent the attic room at the Sleeping Giant Inn.
        establishes: someone reached the Horn first, knew a Greybeard-sent seeker would come, and chose Riverwood as the meeting place
        does_not_establish: "it does not establish that the note-writer is a Blade, a Thalmor agent, or a friend — only that she was first, informed, and waiting"
      embassy_dossier:
        record: "The chest in Elenwen's Solar holds the Thalmor's Dragon Investigation: Current Status and their dossiers on Delphine and on Ulfric Stormcloak (the Ulfric dossier counts him a useful Thalmor asset), with the Interrogation Chamber Key; a separate dossier on Esbern, the fugitive Blade archivist, sits in a chest in the embassy prison near Etienne Rarnis's cell. The files record no Thalmor hand behind the dragons' return."
        establishes: the Thalmor hunt Esbern, their own files do not claim the dragons as their work, and they keep Ulfric under watch as an asset
        does_not_establish: "it does not establish that the Thalmor know nothing else about the dragons, that the dossiers are complete or honest, or where exactly in the Ratway Esbern hides"
    trajectory: "The covers hold until play disturbs them: Delphine reveals herself only to a Dragonborn she has tested, and Esbern comes out only for a Blade's phrase — or a Thalmor knife finds him first."
    routes: [the attic-room note and the meeting it arranges (m6), the embassy dossier (m8), Riften's underworld and the Ratway itself (m9)]
    discovered_information: {}
```

## 13. Development threads

```yaml
development_threads: {}
```

No development thread exists at Round 0: a thread records a direction the player character is already growing in, and Torvald's growth has not begun. His Dragonborn nature is a locked truth (section 12), not a thread.

---

# PART E — PLACES AND ENDINGS

## 14. Locations

```yaml
locations:
  road_to_helgen:
    name: The road to Helgen
    conditions: {type: "pine-forest road in Falkreath Hold, prisoner cart under Legion escort", notes: "the opening's road; Darkwater Crossing lies days east by cart, and the ambush that took the prisoners is already material history (section 17)"}
    challenge_band: {min: 1, max: 6, basis: "A guarded road in a quiet hold; wolves, weather and the war's patrols are its dangers"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: [wolves on the forest edge, a bandit scout on the Pale Pass road]
      ordinary: [a Legion patrol, travellers at a wayshrine]
  helgen:
    name: Helgen
    conditions: {type: "small walled town with a keep", garrison: "Imperial Legion detachment plus local guard", notes: "Gates to the Pale Pass road; the keep has cells and a way out through the caves below"}
    challenge_band: {min: 1, max: 10, basis: "Small garrison town on a border road; no established major threats — the dragon that ends it is an event, not a resident cause, and sits outside the band by design"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: [a bandit scout on the Pale Pass road]
      ordinary: [a Legion patrol, travellers at the gate]
  riverwood:
    name: Riverwood
    conditions: {type: "logging village on the White River", notes: "Sawmill (Gerdur); the Sleeping Giant Inn (Delphine); Riverwood Trader (Lucan); Alvor's smithy. No garrison. Ordinary work — mill, forge, inn, trader — is open to any stranger from arrival (section 10 work sources)"}
    challenge_band: {min: 1, max: 10, basis: "small village; wolves, bandits and a bandit camp nearby; no garrison"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: [wolves at the edge of the village, bandits on the road]
      ordinary: [the sawmill blade jams, gossip at the Sleeping Giant, a trader short a golden claw]
  bleak_falls_barrow:
    name: Bleak Falls Barrow
    conditions: {type: "ancient Nordic barrow above Riverwood", notes: "draugr; bandits at the entrance; a word wall in the sanctum teaching FUS (Unrelenting Force); the Dragonstone is carried by the draugr overlord who rises in the sanctum; the golden claw is a key in its lower halls"}
    challenge_band: {min: 3, max: 12, basis: "established draugr tomb of moderate depth; a draugr overlord at the bottom"}
    surface: {baseline: -3, current: -3, tension: 0}
    encounters:
      hostile: [bandits at the entrance, draugr, frostbite spiders]
      ordinary: []
  whiterun:
    name: Whiterun
    conditions: {type: "walled trade city; seat of Jarl Balgruuf", notes: "Neutral in the war so far; the Companions at Jorrvaskr; Dragonsreach above the city; the Bannered Mare inn (Hulda). Ordinary work — inn, stables, smiths, market portering — is open to any stranger from arrival"}
    challenge_band: {min: 1, max: 16, basis: "Major trade city with a Jarl's court; a warrior guild; and outlying giant camps and bandit forts (giant camps are priced in section 3 power_scale, above any early errand)"}
    surface: {baseline: 1, current: 1, tension: 0}
    realm: {population: T2, civil: T2, holder: whiterun_court}
    encounters:
      hostile: [a brawler at the Bannered Mare, a thief in the market]
      ordinary: [guards' gossip about dragons, a merchant's offer, a Companion's challenge]
  western_watchtower:
    name: Western Watchtower
    conditions: {type: "ruined watchtower on the west road from Whiterun", notes: "Whiterun's western early warning; a small guard detachment (section 10, factions.whiterun_court forces); open ground and tower cover are its whole defence against a dragon"}
    challenge_band: {min: 4, max: 12, basis: "A guard post whose named threat, once it comes, is a dragon fought by a detachment together — the band prices the cause (a dragon plus its ground), never a solo duel"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: [wolves and bandits on the west road, a dragon (Mirmulnir, on his due)]
      ordinary: [a relief patrol from the city, a farmer's cart heading in]
  dragonsreach:
    name: Dragonsreach
    conditions: {type: "the Jarl's palace in Whiterun, built to hold a captured dragon", notes: "the great porch carries the old yoke; Farengar's study sits off the main hall"}
    zone: whiterun
    encounters:
      hostile: []
      ordinary: [court business, a steward's errand, the wizard's requests]
  solitude:
    name: Solitude
    conditions: {type: "capital of Haafingar and seat of the Empire in Skyrim", notes: "Blue Palace; Castle Dour (Legion HQ); East Empire docks; Bards College; House Iron-Ring's hall; the Thalmor Embassy lies hours north-west"}
    challenge_band: {min: 1, max: 18, basis: "Largest city in Skyrim; Legion headquarters; Thalmor presence; court intrigue; Wolfskull Cave and bandits in the hold"}
    surface: {baseline: 1, current: 1, tension: 0}
    realm: {population: T2, civil: T3, holder: imperial_legion}
    encounters:
      hostile: [a Thalmor agent's thug, a pickpocket at the docks]
      ordinary: [a crowd for an execution, a Bards College recital, a courier with a letter]
  thalmor_embassy:
    name: Thalmor Embassy
    conditions: {type: "walled Aldmeri embassy in the Haafingar hills", notes: "ambassador's residence, barracks, solar with the dossiers, and a gaol below; receptions are its one open door"}
    challenge_band: {min: 4, max: 12, basis: "A guarded diplomatic compound: justiciars, wizard-soldiers and locked doors, in a hold where an alarm brings Legion questions neither side wants"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: [justiciar patrols, a wizard-soldier on the wall walk]
      ordinary: [servants at their work, a reception being prepared, a delivery at the kitchen door]
  windhelm:
    name: Windhelm
    conditions: {type: "oldest Nord city; seat of Jarl Ulfric and the rebellion", notes: "Palace of the Kings; the Grey Quarter, where the Dunmer are ghettoised; docks on the White River's north reach. House Iron-Ring's letters were bound for traders here"}
    challenge_band: {min: 1, max: 16, basis: "A rebel capital with a war court, a garrisoned palace, and the hold's bandit and giant country around it"}
    surface: {baseline: 0, current: 0, tension: 0}
    realm: {population: T2, civil: T2, holder: stormcloaks}
    encounters:
      hostile: [a brawl in the Grey Quarter, bandits on the south road]
      ordinary: [a recruiting speech in the square, a trader expecting Solitude letters, dock work for any hand]
  darkwater_crossing:
    name: Darkwater Crossing
    conditions: {type: "small mining settlement in Eastmarch, on the Darkwater river", notes: "the Legion ambushed Ulfric's party in the country near here on the night before Round 0; hot springs and broken ground around it"}
    challenge_band: {min: 1, max: 8, basis: "A mining camp in wild hold country; beasts, bandits and war patrols pass through"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: [wolves and sabre cats in the hot-spring country, a war patrol of either side]
      ordinary: [miners at the camp, a hunter's fire]
  high_hrothgar:
    name: High Hrothgar
    conditions: {type: "monastery of the Greybeards on the Throat of the World", notes: "reached by the Seven Thousand Steps from Ivarstead; supply carriers climb from the village; the Greybeards' voices are held in check indoors, Arngeir speaks for them"}
    challenge_band: {min: 2, max: 10, basis: "A pilgrim mountain: wolves and a frost troll on the steps, weather that kills the unready, and masters of the Voice at the top who are a danger to no pilgrim"}
    surface: {baseline: 1, current: 1, tension: 0}
    encounters:
      hostile: [wolves on the steps, a frost troll in the high pass]
      ordinary: [a pilgrim with an offering, a supply carrier from Ivarstead, meditating monks]
  ustengrav:
    name: Ustengrav
    conditions: {type: "tomb of Jurgen Windcaller in the Hjaalmarch marshes", notes: "draugr, necromancers and their thralls in its depths; the Horn's resting place stands in its final hall — and is empty when the delve reaches it (canon_course beat_5)"}
    challenge_band: {min: 4, max: 11, basis: "A deep hero's tomb worked by necromancers; marsh country around it"}
    surface: {baseline: -2, current: -2, tension: 0}
    encounters:
      hostile: [draugr, necromancers, marsh beasts]
      ordinary: []
  kynesgrove:
    name: Kynesgrove
    conditions: {type: "small mining village south of Windhelm, under a dragon burial mound", notes: "the mound above the village is the one Delphine's burial map names next (locked_case_truths.dragonstone_and_burial_map); an inn, a mine, and no garrison"}
    challenge_band: {min: 5, max: 12, basis: "A quiet village whose named cause is a dragon raising at its mound — the band prices the raising and the fight with help, never a village's ordinary dangers"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: [wolves in the pines, a dragon raised at the mound (Sahloknir, on Alduin's due)]
      ordinary: [miners at the inn, a sacred tree's keeper telling the mound's tale]
  riften_ratway:
    name: Riften and the Ratway
    conditions: {type: "canal city of the Rift above a sewer warren", notes: "the Ratway runs under Riften — thieves, the desperate, and one hidden archivist; the Thieves Guild's Ragged Flagon sits in its depths; Thalmor agents are working the approaches (section 10, factions.thalmor forces)"}
    challenge_band: {min: 4, max: 11, basis: "A corrupt city's underworld: guild knives, desperate men, and a hunted man's wards and traps"}
    surface: {baseline: -1, current: -1, tension: 0}
    encounters:
      hostile: [a Ratway cutpurse, a Thalmor agent's blade]
      ordinary: [a guild fence buying quietly, a beggar who knows the warren's turns]
  sky_haven_temple:
    name: Sky Haven Temple
    conditions: {type: "lost Blades stronghold in the Reach, reached through the Karthspire camp and caves", notes: "Forsworn hold the camp over its door; the temple opens to a Dragonborn's blood seal; Alduin's Wall fills its great hall; the Atlas of Dragons is kept here"}
    challenge_band: {min: 5, max: 12, basis: "A Forsworn-held camp and a trapped Akaviri temple in Reach country"}
    surface: {baseline: -2, current: -2, tension: 0}
    encounters:
      hostile: [Forsworn of the Karthspire camp, a dragon over the Reach crags]
      ordinary: []
  throat_of_the_world:
    name: The Throat of the World
    conditions: {type: "the highest summit in Skyrim, above High Hrothgar", notes: "Paarthurnax's meditation ground and word wall; a time-wound stands where Alduin was first cast out; the Notched Pickaxe's old camp lies below the peak"}
    challenge_band: {min: 6, max: 14, basis: "A summit of killing weather, thin air and dragons; nothing ordinary lives here, and its master is a dragon of the old world"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: [a dragon over the peak, Alduin himself on his challenge (m13)]
      ordinary: [Paarthurnax in meditation]
  alftand_blackreach:
    name: Alftand and Blackreach
    conditions: {type: "Dwemer ruin in the northern ice, opening into the cavern-city of Blackreach beneath Skyrim", notes: "Falmer and their chaurus, Dwemer automata still on their old orders, and an Elder Scroll kept in the Tower of Mzark at Blackreach's heart"}
    challenge_band: {min: 7, max: 15, basis: "The deepest established delve in Skyrim: a Falmer-held underworld under a trapped Dwemer ruin"}
    surface: {baseline: -3, current: -3, tension: 0}
    encounters:
      hostile: [Falmer and chaurus, Dwemer spheres and centurions, frostbite spiders]
      ordinary: []
  skuldafn:
    name: Skuldafn
    conditions: {type: "Alduin's temple in the eastern mountains, reachable only by air", notes: "draugr in strength, dragons circling, and a portal to Sovngarde guarded by the dragon priest Nahkriin"}
    challenge_band: {min: 10, max: 18, basis: "The World-Eater's own eyrie-temple at the height of his return"}
    surface: {baseline: -3, current: -3, tension: 0}
    encounters:
      hostile: [draugr deathlords, dragons, the dragon priest Nahkriin]
      ordinary: []
  sovngarde:
    name: Sovngarde
    conditions: {type: "the Nordic afterlife; Shor's Hall of Valor across a whalebone bridge", notes: "a soul-mist covers the valley where Alduin feeds; the heroes of old wait in the Hall; no living mortal belongs here"}
    challenge_band: {min: 12, max: 20, basis: "The World-Eater at his fed strength in his own refuge, and the heroes of the dawn of the world in the field — the campaign's ceiling, priced by its cause"}
    surface: {baseline: 0, current: 0, tension: 0}
    encounters:
      hostile: [Alduin in the mist, the mist itself]
      ordinary: [the heroes of old in the Hall of Valor]
```

Hold capitals without a full record above are anchored for travel in section 3 (`travel_times`), and each carries the introduction reason its own place in the campaign supports: **Falkreath** — Helgen's own hold town, first reached on the Helgen road itself, for war news, a Legion report or a prisoner's hearing; **Riften** — reached on the Esbern road (m9), or on a trader's or a thief's business in the Rift; **Markarth** — reached on the Reach roads, on the way west toward Sky Haven Temple (m10) or on Forsworn and silver business of the hold's own; **Winterhold** — reached for the College, the one seat of learning an Elder Scroll question can be carried to (m12's scholarly road); **Dawnstar** — reached on the north-coast road, on a war errand or a courier's run between Solitude and Windhelm; **Morthal** — reached on the Ustengrav road (m6), the marsh town that is the delve's last roof. A hold's full location record is first established when play actually reaches it, from the anchors in section 3. No hold is introduced by a rush itinerary: the main chain's own roads (Whiterun, Ivarstead, Riften, the Reach) open one region at a time, at the travel times section 3 states.

## 15. Ending conditions

```yaml
ending_conditions:
  core_conditions:
    - "Alduin driven off the Throat of the World with Dragonrend (m13_alduins_bane), or killed in Sovngarde (m18_dragonslayer), whichever first — the chapter's end (section 1, chapter.end)"
  hidden_conditions: []
  closed: []
```

If the chapter breaks at the Throat of the World, Alduin's flight to Sovngarde and the quests after it (m15-m18) open the next chapter.

---

# PART F — PLAYER

## 16. Player

```yaml
player:
  identity:
    name: Torvald Iron-Ring
    age: 19
    origin: Solitude, Haafingar Hold
    history:
      - Younger son of Thane Hall Iron-Ring, an old Nord house of Solitude loyal to the Empire and to Jarl Elisif
      - Raised in the family hall below the Blue Palace; tutored in letters, courtesy, and the sword by the house's retainers
      - Hunted Haafingar's hills with his father's men
      - Rode with his father's men against bandits on the family's lands a few times; has never been in a real battle
      - Sent east with one retainer, Bjorn, carrying his father's letters to trading partners in Windhelm
      - Camped at Darkwater Crossing on the night the Legion ambushed Ulfric's party; seized with the rebels. Bjorn broke away in the dark.
  appearance: Tall even for a Nord, fair-haired, strong-jawed, handsome in a way that is used to being noticed
  archetype: young noble
  job: younger son of a thane; his father's messenger on this journey
  belongs: [house_iron_ring]
  gender: male
  character: Confident, well-mannered, used to being believed and obeyed. Has fought bandits beside his father's men, but never been in a real battle.
  status: Imperial prisoner, hands bound, riding in a prisoner cart toward Helgen
  starting_activity: Waking in a prisoner cart on the road into Helgen
  skills:
    one_handed:
      class: ELITE
      tier: T2
      evidence: 0
      class_source: house retainers' sword training
      abilities: []
    block:
      class: NORMAL
      tier: T1
      evidence: 0
      class_source:
      abilities: []
    archery:
      class: NORMAL
      tier: T2
      evidence: 0
      class_source: hunted Haafingar's hills with his father's men (section 16, history)
      abilities: []
    speech:
      class: NORMAL
      tier: T2
      evidence: 0
      class_source: tutored in letters and courtesy at his father's hall (section 16, history)
      abilities: []
    two_handed:
      class: NORMAL
      tier: T1
      evidence: 0
      class_source:
      abilities: []
    light_armour:
      class: NORMAL
      tier: T1
      evidence: 0
      class_source:
      abilities: []
    smithing:
      class: NORMAL
      tier: T1
      evidence: 0
      class_source:
      abilities: []
    destruction:
      class: NORMAL
      tier: T1
      evidence: 0
      class_source: a tutor's teaching at his father's hall
      abilities: [Flames — short stream of fire, T1 power (1d8), costs 3 MP]
    restoration:
      class: NORMAL
      tier: T1
      evidence: 0
      class_source: a tutor's teaching at his father's hall
      abilities: [Healing — restores 1d8 HP to himself, T1 power, costs 3 MP]
    riding:
      class: NORMAL
      tier: T1
      evidence: 0
      class_source:
      abilities: []
  traits:
    - Nord constitution (resistant to cold and frost)
    - "Battle Cry (Nord power, once per day, draws no MP): a war shout that makes enemies near him break and flee for about half a minute. Not the Thu'um. Recovers after a night's rest."
  expertise:
    established: [Solitude court etiquette and who's who among Haafingar's thanes, reading and letters, basic trade accounts from his father's business, hunting in Haafingar]
    limitations: [Only the two spells a tutor taught him (Flames, Healing), no knowledge of the Voice, never been in a real battle, little experience surviving without servants or money]
  growth_period: {opened: 0, credited: []}
  progression:
    system: numeric_level_xp
    state: {level: 5, xp: 0}
  item_points: {rank: elite, basis: "Younger son of a wealthy thane house; the family's wealth and standing stand behind him"}
  condition:
    hp: 18
    mp: 14
    conditions: []
    nerve: {baseline: 0, current: 0, tension: 0}
    fatigue: light — stiff from the cart, otherwise fit
    last_rest: poor sleep, night before (day 0)
  equipment:
    - item_id: rags
      name: Prisoner's rags and footwraps
      type: clothing
      capability_domain: none
      condition: worn
      special_properties: []
      tier: T1
  money: 0 on person
  resources: {}
  routines: {}
  fighting_style:
    - open with the bow from range when there is time
    - test suspected draugr bodies with an arrow, one at a time, before going close
    - MP is kept for healing unless I say otherwise
    - when badly hurt, get clear and heal
    - potions only when needed
  knowledge:
    facts:
      civil_war: Knows the court view — Ulfric murdered High King Torygg with the Voice; the Stormcloaks are traitors.
      talos_ban: Knows it is law; knows many Nords resent it quietly, including some in Solitude.
      dragons: Old songs and nursery tales. Believes they are long extinct.
      ambush: Caught at Darkwater Crossing; his gear and signet ring were taken; Bjorn got away.
      family: His father, his older brother Sten (the heir), and the house steward in Solitude.
    channels: [Conversation with fellow prisoners, what he sees and hears, letters and couriers to his family once free]
```

Notes on the player record: level 5 and the T2 skills are requested (section 1); `hp` 18 and `mp` 14 are the derived maximum at level 5 (engine §10.5). `item_points` follows the template's rank scale (elite = 120, derived by the engine from the rank); a prisoner in rags has packed nothing, so the points buy only scene finds and skipped-time prep until he is free (engine §D). `fighting_style` holds the player's own stated habits; only the player changes it.

---

# PART G — OPENING

## 17. World state

```yaml
world_state:
  location: road_to_helgen
  time:
    season: late summer
    day_index: 0
    date: "Year 201, Last_Seed 17 (17th of Last Seed, 4E 201, Morndas)"
    clock_minutes: 480
    daypart: morning
    precision: exact
  environment: {weather: "clear and cold", terrain: "pine forest on the Falkreath road"}
  material_history:
    - Imperial ambush at Darkwater Crossing captured Ulfric Stormcloak and his escort, plus Torvald and Lokir; Bjorn escaped
  pending: {}
  unowned_facts:
    visible: []
    hidden: []
  glossary:
    zh_hans:
      torvald: Torvald Iron-Ring = 托瓦尔德·铁环 (Torvald = 托瓦尔德)
      hall_iron_ring: Hall Iron-Ring = 霍尔·铁环
      sten_iron_ring: Sten Iron-Ring = 斯滕·铁环
      bjorn: Bjorn Stone-Hand = 比约恩·石手
      proventus_avenicci: Proventus Avenicci = 普洛文图斯·阿维尼奇
      ralof: Ralof = 拉罗夫
      lokir: Lokir of Rorikstead = 罗基尔
      ulfric: Ulfric Stormcloak = 乌弗瑞克·风暴斗篷
      hadvar: Hadvar = 哈达瓦
      legion_captain: Captain Aurelia Vanto = 奥蕾莉亚·万托队长
      tullius: General Tullius = 图留斯将军
      alduin: Alduin = 奥杜因
      balgruuf: Jarl Balgruuf = 巴尔古夫领主
      farengar: Farengar = 法伦加
      irileth: Irileth = 伊瑞莱斯
      lydia: Lydia = 莱迪亚
      gerdur: Gerdur = 葛尔杜
      alvor: Alvor = 阿尔沃
      lucan_valerius: Lucan Valerius = 卢坎·瓦勒瑞斯
      hulda: Hulda = 胡尔达
      delphine: Delphine = 黛芬
      esbern: Esbern = 埃斯本
      malborn: Malborn = 马尔博恩
      elenwen: Elenwen = 艾伦雯
      arngeir: Arngeir = 昂盖尔
      paarthurnax: Paarthurnax = 帕图纳克斯
      mirmulnir: Mirmulnir = 米尔穆尼尔
      sahloknir: Sahloknir = 萨洛克尼尔
      odahviing: Odahviing = 傲达威英
      elisif: Jarl Elisif = 伊莉希芙领主
      house_iron_ring: House Iron-Ring = 铁环家族
      imperial_legion: Imperial Legion = 帝国军团
      stormcloaks: Stormcloaks = 风暴斗篷
      thalmor: Thalmor = 萨尔莫
      greybeards: the Greybeards = 灰胡子
      blades: the Blades = 刀锋卫士
      companions: the Companions = 同伴会
      tamriel: Tamriel = 泰姆瑞尔
      skyrim: Skyrim = 天际
      helgen: Helgen = 海尔根
      riverwood: Riverwood = 河木镇
      whiterun: Whiterun = 雪漫城
      dragonsreach: Dragonsreach = 龙霄宫
      western_watchtower: Western Watchtower = 西部哨塔
      solitude: Solitude = 独孤城
      castle_dour: Castle Dour = 杜尔城堡
      thalmor_embassy: Thalmor Embassy = 萨尔莫大使馆
      windhelm: Windhelm = 风盔城
      riften: Riften = 裂谷城
      ratway: the Ratway = 鼠道
      sky_haven_temple: Sky Haven Temple = 天空圣殿神庙
      haafingar: Haafingar = 哈芬加
      falkreath: Falkreath = 佛克瑞斯
      darkwater_crossing: Darkwater Crossing = 暗水渡口
      bleak_falls_barrow: Bleak Falls Barrow = 寒落古墓
      high_hrothgar: High Hrothgar = 高吼峰
      ustengrav: Ustengrav = 乌斯滕格拉夫
      throat_of_the_world: the Throat of the World = 世界之喉
      sovngarde: Sovngarde = 松加德
      skuldafn: Skuldafn = 斯库尔达芬
      kynesgrove: Kynesgrove = 凯恩林
      dragonborn: Dragonborn = 龙裔
      thuum: "the Thu'um, the Voice = 龙吼"
      word_wall: word wall = 龙语墙
      dragonstone: the Dragonstone = 龙石
      dragonrend: Dragonrend = 裂龙吼
      draugr: draugr = 尸鬼
      battle_cry: Battle Cry = 战吼
      septim: septim = 塞普丁
      thane: thane = 领主近臣
      jarl: Jarl = 领主
      months: Last Seed = 末种之月; Heartfire = 炉火之月
      round: ROUND N = 第 N 回合; saved R40 = 已存 R40; save R50 = 下次存档 R50
      stats: HP = 生命, MP = 魔力, XP = 经验, Level = 等级, fatigue = 疲劳, money = 金钱
      bands: "YES, AND = 是，而且; YES = 是; NO, BUT = 否，但是; NO, AND = 否，而且"
      outcomes: Success = 成功; Failure = 失败; Difficulty = 难度
      item_points: item points = 物品点数
```

## Setting notes (GM-facing)

- **Opening.** The cart, the road into Helgen, Ralof talking, Lokir panicking, Hadvar's list without Torvald's name, the Captain sending him to the block anyway. Alduin arrives while the prisoners are at the block; m1 opens then. Torvald is no one special to anyone in Helgen.
- **Canon is the default, not a rail.** The actors in `canon_course` pursue their steps with their own means; the steps can happen without Torvald, be delayed, or fail. Nothing pulls him toward them.
- **Dragons stay rare early.** One raising at a time, by the dragon_return clock; never a sky full of dragons in the first weeks. Mirmulnir is not a raising at all — he was never dead (section 12).
- **Bandits break.** Per `norms`: a fight turning is enough to send them running or begging.
- **Ordinary work is always there.** Mill shifts in Riverwood, forge help, inn work in Riverwood and Whiterun, trader errands, posted bounties — none of it waits for a name, a title or a reputation (section 10 work sources; section 3 prices.work). A broke, unknown Torvald can always eat and lodge on work; only the court's larger contracts wait until the court knows him.
- **Power is priced, not implied.** Section 3 `power_scale` is the standing calibration: dragons and giants are above the starting Torvald alone, housecarls and veterans above him one to one, and a dragon fight is a group fight until souls and Shouts change the reckoning.
- **Distances are real.** Section 3 `travel_times` governs every road in the background: holds are days apart, the Seven Thousand Steps are half a day of climbing, and no errand crosses Skyrim between breakfast and supper. Seasons turn on the same scale — the dragon war is measured in months, the civil war in campaigning seasons.
- **His own people.** Bjorn reaches Solitude about Last Seed 27; from then Hall and Sten act on the news through real channels (couriers, Castle Dour, Sten riding east). Letters reach Torvald only where someone can carry them.
- **No paperwork scenes.** Bounties, Legion records and trade letters stay off screen; the people and the road are played.
- **Never at the end.** At the chapter end (Alduin's defeat, section 1) weigh everything Torvald did, with every side, then give the future and prompt to continue (engine §16.8). Never write "the end".

---

*End of Background — Skyrim: The Dragonborn v7*

# BACKGROUND — Crusader Kings: Britain 867 v7

For `NEW ENGINE v7`. **Round-0 truth**; once play begins this file is history and the Ledger changes instead. **Player: pick a role and set the `[UNASSIGNED]` entries before starting; the GM fills the `[ROLE]` entries from the role and family tables at Round 0.** The GM withholds `locked_case_truths`, plans not yet seen, undiscovered NPC knowledge and hidden faction information during play.

**Undefined parts:** anything this background leaves undefined is the AI GM's to develop in play, consistent with its setting anchors, recorded history and established facts (engine I3, §13.1 CANON MODE, §16.6) — never a gap to wait on, refuse over, or expect the engine to fill. Unsure what the sources say → search if a tool exists, never guess; where historians disagree, this file says so.

Design: Crusader Kings style, historical default. Britain and Ireland, 1 January 867. The Great Heathen Army has held York since All Saints' Day; the two rival kings of Northumbria are making peace to take it back. Mercia, Wessex and East Anglia watch and hope it stays north. Real history is the world's default course (canon mode): its actors pursue their recorded plans whether the PC is there or not, and play can change any of it. **Time flies:** play moves a season at a time; scenes run only where something reaches the PC or a real decision comes up. The PC is the head of a small house; when they die, the player chooses to go on as the heir or to end.

### Before starting

- Player sets `[UNASSIGNED]` fields: the PC's **role** (pick one below, or propose another — the GM builds it in the same pattern), name, gender, age, appearance.
- Freeze as Round-0 truth: no clock moves, reveals or belief changes during setup.

**Role / 身份** — sets skills, gear, rank, home, family and who they already know. Everything else is the same.

| Role | Skills (tier) | Gear | Item rank | Level | Home (zone) | Knows |
|---|---|---|---|---|---|---|
| Mercian ealdorman / 麦西亚郡长 | command T2, sword T2, law T1, riding T1 | pattern-welded sword (T2), mail byrnie, helmet, shield, spear, 3 horses | elite | 4 | Wealdham hall on the Trent, north-east Mercia (mercia) | King Burgred, Queen Æthelswith |
| West Saxon king's thegn / 威塞克斯王室塞恩 | sword T2, riding T2, hunting T1, courtliness T1 | sword (T1), mail byrnie, helmet, shield, spear, 2 horses | well_off | 3 | Cealcford, 5 hides in Berkshire (wessex) | King Æthelred, Alfred the ætheling |
| Northumbrian lord / 诺森布里亚领主 | spear T2, riding T1, command T1, local lore T1 | sword (T1), mail byrnie, shield, spear, 2 horses | well_off | 3 | Hrefnesholt hall in Deira, a day north of York (northumbria) | King Ælla, Archbishop Wulfhere |
| Norse ship-captain of the Great Army / 维京船长 | axe T2, seafaring T2, raiding T1, shield-wall T1 | bearded axe (T1), sword (T1), helmet, leather jerkin, shield; the ship *Sæúlfr* (24 oars) | well_off | 3 | the Army's camp at York (northumbria) | Halfdan, Ubba by sight; Ivar's men |
| Welsh lord of Gwynedd / 圭内斯领主 | spear T2, riding T1, poetry T1, Welsh law T1 | spear (T2), sword (T1), shield, padded coat, 2 horses, 40 cattle | well_off | 3 | Llys Caerwen in Arfon (gwynedd) | Rhodri ap Merfyn |

**Family / 家族** — the PC's own people. Spouse's gender follows the PC's (the other name). A woman PC as ealdorman or lord holds it as a widow keeping it for her son, or by her own grant; the world reacts to that as 867 would.

| Role | Spouse | Heir | Second child | Rival kin | Retainer |
|---|---|---|---|---|---|
| Mercian ealdorman | Wulfrun (wife) / Leofwine (husband), 31 | Æthelnoth, son, 13 | Eadgyth, daughter, 9 | Beornwulf, the PC's younger brother, 27 | Tidhelm, the old reeve, 58 |
| West Saxon thegn | Cyneburh (wife) / Wulfstan (husband), 24 | Ælfric, son, 4 | Leofgifu, daughter, 1 | Osric, the PC's cousin, 33 | Wigheard, sworn man, 40 |
| Northumbrian lord | Hild (wife) / Eadwulf (husband), 29 | Uhtred, son, 10 | Æthelburh, daughter, 7 | Eardwulf, the PC's cousin, 35 | Coenred, priest of the hall, 50 |
| Norse ship-captain | Þóra (wife) / Ketill (husband), 26, at home in Jutland | Hrafn, son, 7, at home | Ása, daughter, 4, at home | Þorbjǫrn, the PC's half-brother, 30, in the crew | Gunnarr, the old helmsman, 48 |
| Welsh lord | Nest (wife) / Cadwgan (husband), 28 | Idwal, son, 11 | Gwenllian, daughter, 8 | Iorwerth, the PC's brother, 25 | Meilyr, captain of the warband, 45 |

### For players / 玩家须知 (no spoilers)

Britain, the winter of 867. The island is a quilt of kingdoms — Northumbria, Mercia, East Anglia and Wessex of the English; Gwynedd and the Welsh lands; the Picts and Scots of Alba in the north; Strathclyde on the Clyde — with Norse Dublin across the sea. Kings rule by the sword, the oath and the Church, and every great family watches every other.

Two winters ago a heathen army landed in East Anglia: not a raid but a host, led by sons of a sea-king named in songs. Last All Saints' Day it took **York**, the second city of the English. Now the two kings of Northumbria, who hated each other, are making peace to win it back, and the rest of England hopes the storm stays in the north.

You are the head of a small house. You have land, a family, a rival in your own blood, and men who follow you. The years will pass quickly. What your house becomes is up to you.

867年冬，不列颠。这座岛被许多王国分割——英格兰人的诺森布里亚、麦西亚、东盎格利亚和威塞克斯；圭内斯与威尔士诸国；北方皮克特人与苏格兰人的阿尔巴；克莱德河上的斯特拉斯克莱德——海对面还有诺斯人的都柏林。国王凭剑、誓言和教会统治，每个大家族都盯着别的家族。
两年前，一支异教大军在东盎格利亚登陆：不是劫掠，而是一支大军，由歌谣中一位海王的儿子们率领。去年万圣节，他们攻占了英格兰人的第二大城 **约克**。如今诺森布里亚两位彼此仇视的国王正握手言和，准备夺回它；英格兰其余各国只盼风暴停在北方。
你是一个小家族的家主。你有土地、家人、一个同族里的对手，还有追随你的人。岁月会过得很快。你的家族会变成什么，由你决定。

### History — how the GM keeps it

```text
COURSE   canon_course is the default: its actors follow recorded history as their plans,
  settled, never rolled; each step needs its actors' knowledge, means and time;
  play can speed, delay, divert or end any step; a step happens without the PC
SOURCES  the Anglo-Saxon Chronicle, Asser, the Irish annals and later chroniclers (Symeon
  of Durham, Abbo on Edmund) are the canon; saga tales (Ragnar Loðbrók, the blood eagle)
  are legend: people in the world tell them, they are not this world's facts unless this
  file says so
DATES    only dates the sources give are fixed; the rest are this file's best placing,
  marked "not recorded"; the GM never invents a precise date beyond these
GAPS     filled from the period, then from the sources; never invention that contradicts
  either (engine I3); unsure → search, never guess
NO HERO  the PC is one lord among hundreds; kings do not wait on the PC; a king's
  favour is earned (credit), never granted for being the PC
```

### Seasons — time flies (GM)

```text
SEASON   play moves by season stretches: winter from 1 Dec, spring 1 Mar, summer 1 Jun,
  autumn 1 Sep; after a ROUND closes with no order covering time, routine continuation
  (engine §2) runs to the next season's start; the player may name a shorter or longer
  stretch ("skip to harvest", "two years")
ORDERS   what the player sets for the stretch (build, train men, court a match, raid,
  travel, stay home) becomes routines and plans, carried out by engine §7; the GM fills
  competent detail, never the player's choices
STOPS    the stretch stops at the first real DECISION (engine §2) or the first thing that
  reaches the PC by a real channel: a due firing at or near the PC, a messenger, a
  visitor, an attack, a birth or death in the household; scenes then run at normal scale
  until the player sends the season on again
ADVANCE  one helper `dues --since` call for the whole stretch, without --pc-zone, then one
  `encounter --surface N` for each zone the PC spent a real part of the stretch in (home,
  each journey) — this replaces engine §13.3's per-daypart roll for season stretches only
  (replaces); scenes keep the engine rule
REPORT   a stretch closes with a short season report: the land and its food rent, the
  household (births, illness, deaths, the children growing), news that reached the PC
  by real channels with travel time (traders, monks, messengers, the king's summons);
  never news the PC has no channel for
HARVEST  each autumn stretch: `ask` "a good harvest on the PC's lands?" — likelihood from
  recorded facts (raiding on the lands −2, a wet summer −1, a quiet year +1); YES AND: the
  household stores' usage die steps up twice · YES: once · NO BUT: holds · NO AND: steps
  down; this is the stores' real resupply (engine §15 USAGE DIE); each winter draws once
```

### Life, age and death (GM)

```text
WHO      the PC, the PC's household (family table, plus any spouse or child added in
  play), and the rulers in this file whose history gives no death date in play's span
AGE      every tracked actor's age +1 each 1 December; growth stays engine §11
DEATH    each 1 December, helper `roll 1d100` per tracked actor; at or under the number,
  they die in the coming year (GM sets when and how from age and state) or, for the
  young, fall gravely ill and live (GM by state): child under 5: 6 · 5–39: 1 · 40s: 2 ·
  50s: 4 · 60s: 8 · 70+: 15 · +5 with a lasting body condition · these are this
  background's play numbers, not historical statistics
HISTORY  a historical natural death happens on its recorded date if its causes still
  hold; a violent death happens only by play or by the course
BIRTHS   each 1 December, each married couple with the wife under 40: `roll 1d100` ≤ 30 →
  a child is born in the coming year (month by `roll 1d12`); each birth: the mother
  `roll 1d100` ≤ 3 dies of it · the child ≤ 15 is stillborn or dies within the month ·
  design numbers again; a child's name and gender are set at birth (gender `roll 1d2`)
MARRIAGE a match is a deal between houses (rights_obligations): dowry or morning-gift,
  alliance, the Church's blessing; arranged by the heads of house; the young people
  have their own wants (engine §13.1 RELATION) and may resist, love, or endure it
PC DEATH any cause → engine §14.3 REVIEW of the PC's whole life; then the player chooses:
  heir  chapter.end is met → engine §16.8 EXTEND: the heir becomes the player in the next
    chapter; the dead PC's credit and grievance pass to the house only where the holder's
    own drives carry them (a feud passes; a personal debt of gratitude may not)
  end   the campaign ends in that state
SUCCESSION by custom: English bookland passes by the holder's will or to kin; an office
  (an ealdormanry) is the king's to grant — the heir must win it (an open question to
  the king, engine §13.1) · Norse: the crew follows whom it chooses; the ship passes to
  the heir by law if the heir can hold it · Welsh law divides land among the sons: the
  heir takes a share, brothers take theirs
```

### War (GM)

```text
WAR      a war is a clock at the side that started it: {segments: 6, pace: every season
  while either side campaigns, on_fill: the defender must accept the attacker's terms —
  tribute, land, submission, a client king}; the clock moves both ways: an attacker's
  battle won +2 · a fortress or town taken +2 · a season of unopposed raiding +1 · a
  defender's battle won −2 · the attacker's leader killed −2; empty and the defender wins
  again → the attacker's war ends (truce, payment, hostages)
PEACE    either side may offer terms at any time; the other answers from its own state
  (settled, else `ask`); buying peace (tribute, horses, hostages) is a real option, as the
  English kings did again and again
BATTLE   engine §E: phases, fronts, ForceMod from the troops; command capability = level +
  command tier (no command skill → level only); a PC commanding from the line fights in it:
  loss → one hit on the PC · severe → two hits, or captured if the PC's own unit breaks
  around them; a battle without the PC → canon_course where it holds, else engine §E
  commander vs commander
GROUND   the English and the Army fight on foot in shield-walls; horses carry men to the
  fight and the Army's riders forage and scout; a shield-wall on a ridge makes the attacker
  fight uphill; the Army's camps are a ditch and rampart (wall) between rivers
MORALE   engine §12 with setting norms below; a broken host scatters, a lord's hearth troop
  may die over his body; the Army behind ramparts waits rather than fights a bad battle
TROOPS   a realm raises at most what engine §E REALM gives (rough sizes in
  calibration_notes.realm_tiers.field); levies count in hundreds, a whole kingdom's
  muster in a few thousand; historians disagree how large these hosts were (minimalists say
  hundreds, others thousands): this file's numbers settle it for play, not sure as history
  the PC's men (player.resources.men) are one unit by role: ealdorman's hearth troop
  heavy_foot T3 sworn · thegn's sworn men heavy_foot T3 sworn · Northumbrian lord's men
  spear T1 levy (his own tenants; levies sit one tier below civil T2) · Norse crew heavy_foot T2 ship_crew · Welsh teulu
  skirmish T3 sworn; the ealdorman may also call his shire's fyrd when the king summons it
  (spear T1 levy, about 400: his share of Mercia's muster); a lord's own men are part of
  the realm's muster, never added on top of it
```

```yaml
background_id: ck3_britain_867
provenance: mixed
requested:
  - A background based on Crusader Kings 3.
  - Time flies — a round covers about a season (~3 months).
  - Start 867.
  - Real history as the default course (historical default).
  - On the PC's death the player chooses to continue as the heir or end.
  - Focus region the British Isles.
design_logic:
  mystery: {rolled_n: null, picked: [M1, M2, M5, M6, M8], weighted: [M5, M8]}
  spine_topic: "copied history — the course of the Great Heathen Army (Anglo-Saxon Chronicle 865–878); the campaign spine is the PC's house"
  lenses: [factions, combat, romance]
chapter: {campaign: ck3_britain_867, n: 1, previous: none, end: "the PC's death; then the player chooses heir (engine §16.8 EXTEND, the heir as the player) or end (§14.3 REVIEW, stop)"}
replaces:
  "engine §13.3 SURFACE trigger, season stretches only": "one `encounter --surface N` per zone the PC spent a real part of the stretch in, after one `dues --since` call without --pc-zone (Seasons block); scenes keep the per-daypart roll"
# historical background; principles picked, not rolled

setting:
  world: Earth, history as recorded; no magic
  era: early medieval; the Viking Age; 867 AD
  starting_region: Britain and Ireland — England, Wales, Alba, Strathclyde, Norse Dublin
  mode: canon
  canon_scope: everything before 1 January 867 is fixed (the Army's landing in East Anglia in 865, York taken
    on 1 November 866); from then on, recorded history is the actors' default plans (canon_course)
  allowed_deviations: any step may be delayed, diverted, prevented, done by someone else, or fail; no outcome
    is protected; Alfred can die young; Wessex can fall; the Army can be broken at York

canon_course:
  # Recorded history as the actors' default plans. Each beat opens on an event; dates only where the sources
  # give them (timed_plans). Where a date is this file's placing, it says "not recorded".
  beat_1_york:
    opens: Day 0 (the Army holds York; the Northumbrian kings are making peace)
    quest: tq_york
    northumbrians: >-
      Osberht and Ælla, who fought each other for the throne, set their feud aside and gather an army through
      the winter. In late March 867 they attack York, break in through the old walls, and fight in the streets.
      Both kings are killed with a great many Northumbrians; the survivors make peace with the Army.
    army: >-
      Ivar, Halfdan and Ubba hold York through the winter, gathering horses and food from Deira. They let the
      Northumbrians in, then turn and destroy them inside the walls. After the battle they set Ecgberht, a
      Northumbrian, to rule north of the Tyne as their client and take tribute; the Army rests at York into the
      summer.
  beat_2_nottingham:
    opens: beat_1 closed (York held or lost) and summer 867 over
    quest: tq_nottingham
    army: >-
      In the autumn of 867 the Army rides south into Mercia and takes winter quarters at Nottingham, behind a
      ditch and rampart (date not recorded; this file places the march by 1 November 867).
    mercians: >-
      King Burgred and his council send to King Æthelred of Wessex and his brother Alfred for help. In 868 the
      West Saxons come; together they besiege Nottingham, but the Army will not come out to fight and the
      English cannot break in. No great battle is fought; the Mercians make peace with the Army.
    wessex: >-
      Æthelred and Alfred lead the West Saxon host to Nottingham at Burgred's call. In 868 Alfred marries
      Ealhswith, a Mercian noblewoman; Asser says a sudden painful illness struck him at the wedding feast.
    after: The Army goes back to York in 868 and stays there a year (868–869).
  beat_3_east_anglia:
    opens: beat_2 closed and the Army's year at York done (autumn 869)
    quest: tq_east_anglia
    army: >-
      The Army rides across Mercia into East Anglia and takes winter quarters at Thetford. Ivar and Ubba lead
      it (later writers name them; the Chronicle names no leader here).
    east_anglians: >-
      King Edmund fights them; the Army wins, kills Edmund (20 November 869, his feast day) and takes the land.
      Later writers say he was taken and shot through with arrows when he would not renounce Christ; the
      Chronicle says only that he fought them and was slain.
  beat_4_wessex:
    opens: beat_3 closed (late 870)
    quest: tq_wessex
    army: >-
      Late in 870 the Army comes into Wessex and makes a camp at Reading between the Thames and the Kennet, led
      by Halfdan and Bagsecg. In the winter and spring of 871 it fights the West Saxons again and again:
      beaten at Englefield by Ealdorman Æthelwulf, winning at Reading, beaten at Ashdown (early January 871;
      Bagsecg and five jarls killed), winning at Basing and Meretun. A second host, the Great Summer Army,
      comes to Reading in 871.
    wessex: >-
      Æthelred and Alfred fight battle after battle. Æthelred dies after Easter 871 (cause not recorded) and
      Alfred becomes king; after a defeat at Wilton he buys peace, and the Army goes to London for the winter.
  later_steps: as recorded — 872 the Army winters at London, then Torksey; the Northumbrians drive out Ecgberht
    and Archbishop Wulfhere · 873 winter at Repton · 874 Burgred driven out (he goes to Rome and dies there);
    Ceolwulf II set over Mercia · 875 the Army splits — Halfdan to Northumbria, raiding the Picts and
    Strathclyde; Guthrum, Oscetel and Anwend to Cambridge · 876 Halfdan shares out the land of Northumbria
    among his men · 877 Mercia divided · 878 Guthrum takes Chippenham at Twelfth Night; Alfred in the
    Athelney marshes, then victory at Edington; Guthrum baptised
  elsewhere:
    dublin_and_the_north: 870 Amlaíb and Ímar besiege Dumbarton Rock for four months and take it; 871 they come
      back to Dublin with many captives — English, Britons and Picts · 872 Artgal of Strathclyde killed at
      Constantine's urging · 873 Ímar dies · 877 Constantine killed fighting the Norse
    wales: Rhodri rules Gwynedd and Powys and fights the Norse; 877 he is driven out to Ireland after a defeat;
      878 he is killed by the English (Mercians)
  identity_note: this background treats Ivar of the Great Army and Ímar of Dublin as one man (a design choice;
    historians are split — not sure); in the world, people say it as rumour
  timed_plans:
    # these run on their own dates whether or not anyone is ready (engine §13.1 PLAN)
    york_assault: 0867-03-21 the Northumbrian kings attack York (Symeon of Durham gives 21 March; some
      readings give 23 March — not sure); unstopped and unchanged, the kings die and Northumbria's surface takes −2
    edmund: 0869-11-20 King Edmund killed if the Army is in East Anglia and he still stands against it
    ashdown: 0871-01-08 the battle of Ashdown if the Army is at Reading and the West Saxons still in the field
      (early January 871; the 8th is the traditional date — not sure)
    aethelred_death: 0871-04-20 King Æthelred dies (after Easter 871; this file's placing), if no earlier death

setting_anchors:
  peoples_or_species:
    - Humans only. English (Angles and Saxons, each kingdom with its own law), Britons (Welsh, Cornish,
      Strathclyde), Picts and Gaels (Alba), Irish, Norse (Danes and Norwegians), Frisian and Frankish traders.
  powers_or_supernatural_rules:
    - No magic. Saints' relics, curses, omens, seers and the old gods are believed in by those who hold them;
      their effect is what belief, fear and men do because of them.
  technology:
    - Iron age of the North — sword (rare, costly), spear, seax, axe, bow, shield, helmet, mail byrnie (rare);
      longships and trading knorrs; horses for lords and the Army's riders; earth and timber ramparts, old
      Roman walls (York), no stone castles; writing in Latin and Old English among clerics; charters.
  institutions:
    - Kingship, elected from the royal kin (æthelings) by the witan; ealdormen rule shires for the king;
      thegns hold land for service; ceorls farm; slaves are owned and sold.
    - The Church — archbishops of Canterbury and York, bishops, minsters, monasteries, charters, tithes;
      the Pope far off.
    - The Great Army — a confederation of ship-crews under jarls and the sons of a sea-king; shares loot.
    - Welsh kingship (Gwynedd, Powys, Dyfed and the rest), Welsh law (Cyfraith Hywel is later, but its
      customs older — not sure how far); Gaelic kin-groups and mormaers in Alba; Irish kings and the
      Norse longphort of Dublin.
  religions_or_beliefs:
    - Christianity everywhere among the English, Welsh, Irish and Picts; Norse paganism (Óðinn, Þórr, Freyr)
      in the Army, some of whom take baptism for gain or peace.
  economics_or_trade:
    - English silver pennies; the shilling is a unit of account — 5 pence in Wessex, 4 in Mercia; a pound is
      240 pence. Northumbria uses stycas, small coins of base metal. The Norse weigh hack-silver.
    - Most wealth is land, cattle and food rent (feorm); coin is for tribute, fines and trade.
    - Wergild sets a man's price — a ceorl's 200 shillings, a thegn's 1200 (West Saxon law); fines for
      injury by the wound.
  economy_model: "England c. 870 — food rent and kind for most exchange; prices nearest the record from
    Æthelstan's laws (c. 930) and older law codes; in pennies (engine §15 PRICES)"
  tool_prices: standard
  law_and_social_structure:
    - A lord answers for his men; a man without a lord is suspect.
    - Kin avenge kin or take wergild; feud is lawful until settled.
    - Oaths are binding before God or the gods; an oath-breaker loses standing everywhere.
    - Land held by charter (bookland) can be left by will; folkland goes by custom; an ealdormanry is the
      king's to give.
    - Hostages are exchanged to bind peace; killing a hostage is the worst breach.
    - Slaves are taken in war and sold; the Church frees some.
  creatures_or_threats:
    - The Great Army's crews, raiding ships, outlaws in the woods, a rival lord's men, wolves, famine,
      murrain, fevers, a bad winter, childbirth.
  norms:
    law_and_outlaws:
      - People care about land, kin, lord, harvest and God's favour.
      - A lord's honour is his men's trust; a lord who flees a fight or breaks faith loses it.
      - A heathen raider is an enemy of God to the English; a Christian killed by heathens may be called a
        martyr; to the Norse, a man killed fighting well is honoured whatever his god.
      - "War: each side feels no pity for enemies killed in war; killing in battle, raiding and taking slaves
        are expected; real cruelty is killing hostages, burning a church with people in it, torture for its
        own sake."
    morale:
      fyrd: holds while its lord stands and the line holds; breaks when the lord falls or it is outflanked
      hearth_troop: holds for its lord; some die over his body rather than leave it
      great_army: disciplined; behind ramparts it waits rather than fight a bad battle; in the open it holds
        while its jarls stand; withdraws in good order to its ships or camp
      raiders: run to the ships when the fight turns; never die for loot
      welsh_warband: hits and withdraws; holds hard at a ford or a pass of its own
      irish_host: a king's household holds for him; the rising-out (kerns) raids and scatters; holds at its
        own border or a ford
  unit_types:
    fyrd: {as: spear, note: "farmers called out with spear and shield; levy T1"}
    hearth_troop: {as: heavy_foot, note: "a lord's or king's own sworn men in mail and helmet; sworn T3, a king's best T4"}
    thegns: {as: heavy_foot, note: "landed men riding to war, fighting on foot in the front rank; sworn T3 (bound to their lord by land and oath)"}
    army_crews: {as: heavy_foot, note: "the Great Army's ship-crews in the shield-wall; ship_crew T2, a jarl's own crew T3"}
    army_riders: {as: light_horse, note: "the Army's mounted foragers and scouts on taken horses; ship_crew T2"}
    bowmen: {as: missile, note: "a few hunters and Norse archers; never a large arm here; levy or ship_crew T1"}
    welsh_spears: {as: skirmish, note: "Welsh free men in the hills, javelin and spear; levy T1"}
    teulu: {as: skirmish, note: "a Welsh king's or lord's warband; sworn T3"}
    kerns: {as: skirmish, note: "Irish light foot of the rising-out, javelins and raids; levy T1"}
    pictish_spears: {as: spear, note: "the men of Alba in close spear-ranks; levy T1–T2"}
    # no heavy cavalry and no siege engines in these isles in 867; a ditch and rampart is ground (wall)
  unit_sources:
    fyrd_duty: {as: levy, note: "service owed for land; the fyrd serves a set time and goes home to the harvest"}
    ship_crew: {as: hired, note: "a crew holds for its captain and its share of the loot; will not die for land it
      does not hold"}
  mp_powers:
    draws_mp: []
    notes: no MP-drawing powers
  prices:
    currency: silver pence (d); shilling = 5d (Wessex) or 4d (Mercia); pound = 240d; stycas in Northumbria;
      hack-silver weighed among the Norse
    note: few prices survive from the 860s; values below are the nearest record (Æthelstan's laws c. 930,
      older law codes) and this file's placing; not sure of any of them closely
    livestock:
      sheep: about 5d
      pig: about 10d
      cow: about 20d
      ox: about 30d
      horse: about 120d (half a pound); a good war-horse much more
      slave: about 240d (a pound)
    gear:
      spear_and_shield: tens of pence
      seax: tens of pence
      sword: very costly — many pounds' worth for a pattern-welded blade (not sure; a lord's treasure)
      mail_byrnie: worth more than a sword (not sure)
      helmet: costly; most fighters go without
    land_and_living:
      hide: the land to keep one free household; a thegn's holding is about 5 hides
      food_rent: an estate's yearly feorm feeds a lord's household for a set time (loaves, ale, cheese,
        cattle, honey)
      a_night's_lodging: given by hospitality; at a town, a few pence
    law:
      ceorl_wergild: 200 shillings
      thegn_wergild: 1200 shillings
      fine_for_a_lost_eye: 50 shillings (Alfred's laws, later — not sure)
    tribute:
      danegeld: kings pay the Army in silver, horses and hostages; sums are rarely recorded
  calibration_notes:
    skill_tiers:
      T1: trained and reliable — a fyrd man with a spear, a reeve with accounts
      T2: a solid professional — a king's thegn, a ship-captain, a lord who has led men
      T3: master — Ivar's command, Rhodri's war-craft, Alfred in his prime
      T4: once in an age
    class_sources:
      ELITE: a lord's training from boyhood, a ship's life in the Army, a minster's schooling
      LEGENDARY: none common; a name the songs carry for generations
    equipment_tiers:
      T1: ordinary gear — a spear, a seax, a plain sword, a leather coat
      T2: fine gear — a pattern-welded sword, a good byrnie, a well-built ship
      T3: a king's treasure — a famous sword with a name and a history
      T4: none
    weapon_and_armour_classes:
      t1_weapon: seax (light 1d6); spear, sword, axe (one-handed 1d8); bow (1d8)
      armour: leather or padded coat light (soak 1); mail byrnie heavy (soak 2)
    unit_tiers:
      T1: farmers with spear and shield, kerns, green raiders
      T2: the select fyrd, thegns, a seasoned ship-crew
      T3: a lord's hearth troop, a jarl's own crew, a Welsh teulu
      T4: a king's best household men, few in any kingdom
    realm_tiers:
      population:
        T1: a thin upland or a small island kingdom
        T2: a kingdom of scattered farms and few towns
        T3: a large rich kingdom — Wessex, Mercia, Northumbria
        T4: none in these isles (Francia would be)
      civil:
        T1: the kin-kingdoms of Ireland, Alba, Strathclyde and Wales; tribute in cattle
        T2: the English kingdoms — ealdormen, shires, fyrd service
        T3: a kingdom with tax, burhs and a standing core (Wessex can grow to it in play)
        T4: none
      field: {T1: 300, T2: 1500, T3: 4000, T4: 15000}   # rough host per population tier; this file's play numbers, not sure as history

content_bounds:
  depicts:
    - war, raids, battles, sieges, burning, slavery, feud and wergild, as the sources show them
    - kings killed, martyrs, hostages, marriage alliances, inheritance disputes
    - family life over years — children growing, marriages, illness, death in childbirth
    - faith on all sides, played straight
    - real historical figures as the sources show them
    - death and injury without graphic detail
  excludes:
    - graphic gore, torture shown in detail, sexual content
    - the blood eagle as fact (saga legend; men may tell the tale)
  notes: recorded history is the default course, never a promise.

enabled_modules:
  numeric_level_xp: true
  flexible_item_entitlement: true
  mass_battle: true

narrative_theme:
  initial:
    tone: weighty, grounded, wry; the long view of a house over years; hard choices without moralising; warmth
      in the household
    style: seasons and land, mead-halls and minsters, short sharp battle beats; plain period voice, no
      pastiche; season reports brief and concrete
  current:
    tone: weighty, grounded, wry; the long view of a house over years; hard choices without moralising; warmth
      in the household
    style: seasons and land, mead-halls and minsters, short sharp battle beats; plain period voice, no
      pastiche; season reports brief and concrete

premise: Britain, winter 867 — the Great Heathen Army holds York and the English kingdoms are next; the PC is
  the head of a small house with land, kin, a rival in their own blood and men who follow them.
question: What does the PC's house become while the Army breaks the old kingdoms — and who rules when it is
  done?
storylines:
  great_army:
    kind: main
    line: The Army's course from York to Nottingham, East Anglia and Wessex, beat by beat as history runs.
    refs: [quests.age_of_the_army, factions.great_army, npcs.ivar, npcs.halfdan, npcs.ubba]
  northumbrian_ruin:
    kind: side
    line: Two rival kings unite too late; after York, Northumbria is ruled by a Danish client and its lords
      make what terms they can.
    refs: [npcs.aelle, npcs.osberht, npcs.ecgberht, npcs.wulfhere, quests.tq_york]
  mercia_between:
    kind: side
    line: Burgred's Mercia, tied to Wessex by marriage, pays and hopes; its lords watch which way to jump.
    refs: [npcs.burgred, npcs.aethelswith, factions.mercia, quests.tq_nottingham]
  wessex_brothers:
    kind: side
    line: Æthelred and his young brother Alfred hold Wessex together; Æthelred's sons are small, and the
      question of who follows whom is never far off.
    refs: [npcs.aethelred, npcs.alfred, factions.wessex, quests.tq_wessex]
  east_anglia:
    kind: side
    line: Edmund's small kingdom bought the Army off once with horses; it will not be so lucky twice.
    refs: [npcs.edmund, quests.tq_east_anglia]
  the_west_and_north:
    kind: side
    line: Rhodri holds Gwynedd against the Norse and the English; Amlaíb and Ímar of Dublin raid Alba and
      Strathclyde; Constantine and Artgal hold their own.
    refs: [npcs.rhodri, npcs.amlaib, npcs.constantine, npcs.artgal]
  pc_house:
    kind: ordinary_life
    line: The PC's own family — a spouse with their own mind, children to raise and marry, an old retainer
      who knows everything.
    refs: [npcs.pc_spouse, npcs.pc_heir, npcs.pc_child_2, npcs.pc_retainer]
  kin_scheme:
    kind: wrongdoer
    line: The PC's rival kinsman is working quietly to take what the PC holds.
    refs: [npcs.pc_rival_kin, locked_case_truths.kin_scheme, quests.side_kin_scheme]

quests:
  age_of_the_army:
    role: MAIN
    type: CHAIN
    source_ref: canon
    objective: Live through the Great Army's war on the English kingdoms — resist it, ride with it, profit from
      it, or be broken by it.
    hook: A heathen host holds York, and every lord in Britain is counting his spears.
    spine:
      question: Who rules the English kingdoms when the Army is done — and where does the PC's house stand?
      stake_hooks:
        mercian_ealdorman: your shire lies on the Trent, the Army's road south
        west_saxon_thegn: your king's war, your lands, your oath
        northumbrian_lord: your kingdom is already falling around your hall
        norse_ship_captain: land and silver for your crew, or a grave in a foreign field
        welsh_lord: the English and the Norse weaken each other; Rhodri means to use it
      pressure: canon_course; great_army track on each kingdom
      end: the Army's war settled — 878 or its equal in play — the kingdoms ruled by whoever is left
    status: active
    child_quests: [tq_york, tq_nottingham, tq_east_anglia, tq_wessex]
  tq_york:
    role: MAIN
    type: SHORT
    source_ref: canon
    objective: The Northumbrian kings mean to take York back from the Army in the spring.
    hook: The two kings who hated each other have sworn peace, and they are calling every spear in Northumbria.
    spine:
      question: Who holds York when the spring is over?
      stake_hooks: {mercian_ealdorman: if York holds the Army will stay north — or come south, northumbrian_lord:
        your king calls you to the walls, norse_ship_captain: your crew will hold the walls or die on them,
        west_saxon_thegn: news from the north decides Wessex's next year, welsh_lord: Rhodri wants to know
        which way the English break}
      pressure: canon_course beat_1; york_assault timed plan
      end: the assault won, lost or never made; the kings alive or dead; who rules north of the Tyne
    quest_level: 10   # the Great Army in York under Ivar, Halfdan and Ubba; Ivar L7+T3
    status: available
    routes: [answer Ælla's summons and fight at York, hold the walls with the Army, scout the walls and the
      breach, broker the kings' peace or break it, warn either side, make terms early, stay home]
  tq_nottingham:
    role: MAIN
    type: SHORT
    source_ref: canon
    objective: The Army sits behind its rampart at Nottingham, and Mercia must drive it out or pay it.
    hook: Heathen riders are in the Trent valley, and King Burgred has sent to Wessex.
    spine:
      question: Does Mercia break the Army at Nottingham — or buy it off?
      stake_hooks: {mercian_ealdorman: it is your shire they winter in, west_saxon_thegn: your king answers
        Burgred's call, northumbrian_lord: the Army's back is turned on the north, norse_ship_captain: a winter
        behind the rampart and an English host outside, welsh_lord: Mercia's eyes are turned east}
      pressure: canon_course beat_2
      end: the siege fought, failed or bought off; the Army gone north, or broken
    quest_level: 9   # the Great Army behind its rampart; Halfdan L6+T3
    status: blocked
    trigger: beat_2 opens (the Army marches south from York), or the PC's own channel reaches the march
    routes: [the siege lines, Burgred's council, the West Saxon host, the Army's foragers, the rampart itself,
      the peace talks and the tribute]
  tq_east_anglia:
    role: MAIN
    type: SHORT
    source_ref: canon
    objective: The Army rides into East Anglia, and King Edmund will fight.
    hook: Edmund paid them in horses once. This time they want the kingdom.
    spine:
      question: Does East Anglia keep its king?
      stake_hooks: {mercian_ealdorman: the Army crosses your land to get there, west_saxon_thegn: Wessex will be
        next, northumbrian_lord: the Army is gone from the north for a winter, norse_ship_captain: a kingdom's
        silver, welsh_lord: news of a king martyred}
      pressure: canon_course beat_3; edmund timed plan
      end: Edmund alive or dead; East Anglia held, lost or shared
    quest_level: 10   # the Great Army under Ivar and Ubba; Ivar L7+T3
    status: blocked
    trigger: beat_3 opens, or the PC's channel reaches the Army's march east
    routes: [ride to Edmund, guide the Army or mislead it, Thetford's winter camp, the East Anglian thegns,
      the minsters and their silver]
  tq_wessex:
    role: MAIN
    type: SHORT
    source_ref: canon
    objective: The Army comes to Reading, and Wessex fights for its life.
    hook: The heathens have dug in at Reading, between two rivers.
    spine:
      question: Does Wessex stand?
      stake_hooks:
        mercian_ealdorman: Burgred's in-laws are fighting for all England now
        west_saxon_thegn: your king, your land, your oath — battle after battle
        northumbrian_lord: the Army is far from your hall
        norse_ship_captain: the richest kingdom left
        welsh_lord: if Wessex falls, who is next?
      pressure: canon_course beat_4; ashdown and aethelred_death timed plans
      end: peace bought or forced; the Army beaten, settled or gone to London; who is king of Wessex
    quest_level: 9   # the Great Army at Reading under Halfdan, L6+T3
    status: blocked
    trigger: beat_4 opens, or the PC's channel reaches the march on Reading
    routes: [the West Saxon host and its battles, the camp at Reading, the ealdormen of the shires, the king's
      council, the peace terms]
  side_kin_scheme:
    role: SIDE
    type: SHORT
    source_ref: pc_rival_kin
    objective: The PC's rival kinsman is working to take what the PC holds (role table, kin_scheme).
    hook: Your kinsman has been away from the hall more than usual, and he smiles too easily.
    spine:
      question: What is the PC's kinsman doing — and what will the PC do about kin?
      stake_hooks: {mercian_ealdorman: your brother and your shire, west_saxon_thegn: your cousin and your
        hides, northumbrian_lord: your cousin and your hall, norse_ship_captain: your half-brother and your
        ship, welsh_lord: your brother and your share}
      pressure: pc_rival_kin's plan
      end: the scheme stopped, exposed, forgiven, bought off or successful; the kinsman reconciled, exiled,
        dead or in the PC's place
    quest_level: 5   # the rival kinsman, persuasion L3+T2
    status: blocked
    trigger: the PC meets any evidence of kin_scheme, or pc_rival_kin's plan reaches its next step in the PC's
      sight
    support_refs: [kin_scheme]
    routes: [the go-between (role table), the kinsman's own servant, the token or silver he was paid, the other
      side's man who would mention it, the PC's retainer who has noticed]

rights_obligations:
  pc_lands:
    type: holding
    parties: [pc, '[ROLE lord — Burgred | Æthelred | Ælla | the Army''s share | Rhodri]']
    state: {terms: '[ROLE — ealdorman: the shire held at the king''s grant, his own estates as bookland · thegn:
      5 hides of bookland, service to the king · Northumbrian: his hall and lands for service to the king ·
      Norse: the ship his own, a share of the Army''s loot · Welsh: his share of the family land under Rhodri]'}
active_commitments: [pc_lands]

npcs:
  # --- the PC's own people (names and ages from the family table) ---
  pc_spouse:
    name: '[ROLE family table — spouse]'
    job: the PC's spouse; runs the household
    belongs: [pc_house]
    gender: '[the other of the PC''s]'
    character: >-
      shrewd, warm with the children, proud of the house; has their own family's interests and their own view
      of the PC's choices; speaks plainly in private
    in_disorder: suffers
    state:
      position: the PC's home
      plan: keep the household fed and safe; find a good match for the heir
      due: 0867-09-01 raises a match for the heir with the PC, from a house the GM sets by role and region
    drives: {wants: [the children safe and well married, the house's standing], fears: [the Army, losing a
      child], values: [family, faith]}
    relationships:
      pc: {tie: spouse, attitude: loyal, frank, bond: {history: married some years; children together,
        means: partner in the house, habits: running the hall together; arguments kept private, wants: to be
        heard in what touches the children, unsaid: GM sets once — a worry or hope they keep}}
    capability: {overall_level: 1, skills: {household: T2}}
    discovered_information: {}
  pc_heir:
    name: '[ROLE family table — heir]'
    job: the PC's eldest son and heir
    belongs: [pc_house]
    gender: boy
    character: GM sets once from age and role — eager, sullen, bookish, wild; a child grows into his own person
    in_disorder: neither
    state:
      position: the PC's home (the Norse PC's heir at home in Jutland)
      plan: grow up; learn what a lord's son learns
      due: 0867-12-01 (yearly — Life block)
    drives: {wants: [the PC's notice, his own place], fears: [GM sets once]}
    relationships:
      pc: {tie: parent, attitude: looks up to the PC, bond: {history: the PC's child, means: the PC is the
        measure of a man, habits: GM sets once, wants: to be trusted, unsaid: GM sets once}}
    capability: {overall_level: 1}
    discovered_information: {}
  pc_child_2:
    name: '[ROLE family table — second child]'
    job: the PC's daughter
    belongs: [pc_house]
    gender: girl
    character: GM sets once from age — a child of her own temper
    in_disorder: neither
    state: {position: the PC's home (the Norse PC's daughter at home in Jutland), plan: grow up, due: 0867-12-01 (yearly — Life block)}
    capability: {overall_level: 1}
    discovered_information: {}
  pc_rival_kin:
    name: '[ROLE family table — rival kin]'
    job: the PC's kinsman (role table)
    belongs: [pc_house]
    gender: man
    character: capable, likeable in company, resentful in private; believes he deserves more than he has and
      that the PC was given what he earned
    in_disorder: thrives
    state:
      position: near the PC's home (for the Norse PC, in the crew at York)
      plan: kin_scheme (locked_case_truths) — wait on the other side's answer and act at the next step
      due: >-
        by role — mercian_ealdorman: when the Army enters Mercia, meets the Army's captains with Wybrand ·
        west_saxon_thegn: 0867-04-10 brings his claim at the Easter shire court · northumbrian_lord: when the
        muster for York is called, pleads a fever and stays · norse_ship_captain: 0867-04-15 the spring sailing,
        tries to take the ship · welsh_lord: 0867-05-01 Cynan's riders come through the PC's land by night
      if_blocked: waits; looks for a new patron; or makes peace if the PC gives him something worth it
    drives: {wants: [what the PC holds, respect], fears: [being found out before he is strong], values: [himself,
      his own sons]}
    relationships:
      pc: {tie: kin, attitude: friendly in public; bitter in private, grievance: ["GM sets once from the role — an old share or slight"],
        bond: {history: grew up with the PC or beside them, means: the one who got what he should have had,
        habits: easy jokes; old stories, wants: the PC to fail without his hand being seen, unsaid: he still
        wants the PC's respect}}
    knowledge: {facts: {kin_scheme: his own plan}, channels: [his go-between, his servant]}
    capability: {overall_level: 3, skills: {persuasion: T2, sword: T1}}
    discovered_information: {}
  pc_retainer:
    name: '[ROLE family table — retainer]'
    job: the PC's old retainer (role table)
    belongs: [pc_house]
    gender: man
    character: dry, loyal, slow to speak, quick to notice; served the PC's father; tells the PC hard truths
    in_disorder: suffers
    state:
      position: the PC's home (for the Norse PC, on the ship at York)
      plan: keep the PC's lands, men or ship in order; watch the rival kinsman
      due: when the PC is home after a long absence, tells them what happened while they were gone
    drives: {wants: [the house to stand, to die in its service and be remembered], fears: [the kinsman, the
      Army], values: [loyalty, the old ways]}
    relationships:
      pc: {tie: sworn man, attitude: loyal, blunt, bond: {history: served the PC's father; taught the PC,
        means: the old lord's child grown up, habits: plain words; the old stories at the fire, wants: the PC
        to be worthy of the father, unsaid: proud of them}}
    knowledge: {facts: {rival_kin: has seen him away often and say nothing to the PC yet}}
    capability: {overall_level: 3, skills: {stewardship: T2, spear: T1}}
    discovered_information: {}

  # --- the Great Army ---
  ivar:
    name: Ivar (Ívarr), called the Boneless
    job: leader of the Great Army
    belongs: [great_army]
    gender: man
    character: >-
      cold, patient, clever, feared; plans war as a merchant plans a voyage; the nickname's meaning is not
      known; said in the songs to be a son of Ragnar Loðbrók (legend)
    in_disorder: thrives
    state:
      position: York
      plan: hold York through the winter; let the Northumbrians come and destroy them inside the walls; then
        Mercia (canon_course)
      due: 0867-03-21 the Northumbrian attack on York (beat_1)
      if_blocked: falls back to the ships; buys time with hostages; finds a weaker kingdom
    drives: {wants: [land and silver for the Army, kings broken], fears: [the Army splitting], values: [victory,
      cunning]}
    capability: {overall_level: 7, skills: {command: T3, axe: T2, guile: T3}}
    discovered_information: {}
  halfdan:
    name: Halfdan (Hálfdan)
    job: a leader of the Great Army
    belongs: [great_army]
    gender: man
    character: hard, ambitious, a fighter more than a schemer; wants land of his own to rule
    in_disorder: thrives
    state:
      position: York
      plan: hold York with Ivar; after the Northumbrians are broken, take the Army south (canon_course)
      due: 0867-03-21 the defence of York (beat_1)
    drives: {wants: [a kingdom of his own], fears: [growing old on campaign]}
    capability: {overall_level: 6, skills: {command: T2, sword: T3}}
    discovered_information: {}
  ubba:
    name: Ubba
    job: a leader of the Great Army
    belongs: [great_army]
    gender: man
    character: a raider's raider; bold, loud, generous to his men; Frisian links in some sources (not sure)
    in_disorder: thrives
    state:
      position: York
      plan: hold York; take the riders out foraging across Deira
      due: 0867-02-10 a foraging ride north of York
    drives: {wants: [loot, fame], fears: [nothing he admits]}
    capability: {overall_level: 5, skills: {command: T2, axe: T3}}
    discovered_information: {}

  # --- Northumbria ---
  aelle:
    name: Ælla
    job: King of Northumbria
    belongs: [northumbria]
    gender: man
    character: >-
      a hard man who took the throne from Osberht (the sources call him not of the royal line); proud,
      brave; saga makes him Ragnar's killer (legend)
    in_disorder: suffers
    state:
      position: Northumbria, north of York
      plan: make peace with Osberht; gather every spear; take York back in the spring (canon_course)
      due: 0867-02-15 sends the summons to every thegn of Northumbria to muster against York
    drives: {wants: [York, his crown], fears: [being remembered as the king who lost York]}
    capability: {overall_level: 5, skills: {command: T2, sword: T2}}
    discovered_information: {}
  osberht:
    name: Osberht
    job: King of Northumbria (the deposed one, now reconciled with Ælla)
    belongs: [northumbria]
    gender: man
    character: older, bitter at being deposed, still a king in his own eyes; later tales blame him for
      wronging a thegn's wife (legend)
    in_disorder: suffers
    state:
      position: Northumbria, north of York
      plan: stand with Ælla against the Danes this once; take back his share after
      due: 0867-03-21 the attack on York (beat_1)
    drives: {wants: [his throne], fears: [Ælla's treachery]}
    capability: {overall_level: 4, skills: {command: T2}}
    discovered_information: {}
  ecgberht:
    name: Ecgberht
    job: a Northumbrian nobleman
    belongs: [northumbria]
    gender: man
    character: careful, practical, willing to rule under heathens rather than see the land burned; hated for it later
    in_disorder: neither
    state:
      position: Northumbria, north of the Tyne
      plan: survive the war; if the kings fall, take the Army's offer to rule north of the Tyne as its client (canon_course)
      due: when the kings fall at York, accepts the Army's terms
    drives: {wants: [to rule, to keep his people alive], fears: [the Army's anger, the people's hatred]}
    capability: {overall_level: 3, skills: {diplomacy: T2}}
    discovered_information: {}
  wulfhere:
    name: Wulfhere
    job: Archbishop of York
    belongs: [church]
    gender: man
    character: worldly, careful, a survivor; keeps the Church's lands by dealing with whoever holds power
    in_disorder: suffers
    state:
      position: Northumbria (away from York while the Army holds it)
      plan: keep the see's lands and people safe; bless the kings' war; deal with the victors after
      due: when the kings fall at York, makes his peace with Ecgberht and the Army
    drives: {wants: [the see intact], fears: [martyrdom, losing the lands]}
    capability: {overall_level: 2, skills: {letters: T2, diplomacy: T2}}
    discovered_information: {}

  # --- Mercia ---
  burgred:
    name: Burgred
    job: King of Mercia
    belongs: [mercia]
    gender: man
    character: cautious, pious, a payer of tribute rather than a fighter when he can choose; married into the
      West Saxon royal house
    in_disorder: suffers
    state:
      position: Tamworth
      plan: keep the Army north; if it comes, call Wessex and pay rather than lose the kingdom (canon_course)
      due: 0867-03-10 holds council at Tamworth on the news from York (not recorded; this file's placing)
    drives: {wants: [Mercia whole, his soul saved], fears: [the Army, a great battle lost]}
    relationships:
      aethelred: {tie: brother-in-law and ally, attitude: trusting}
    capability: {overall_level: 4, skills: {command: T2, diplomacy: T2}}
    discovered_information: {}
  aethelswith:
    name: Æthelswith
    job: Queen of Mercia
    belongs: [mercia]
    gender: woman
    character: Æthelred's and Alfred's sister; capable, devout, a real voice at her husband's court; childless
    in_disorder: suffers
    state:
      position: Tamworth
      plan: keep the bond with Wessex strong; give lands to the Church
      due: when Burgred holds council, speaks for sending to Wessex
    drives: {wants: [her brothers and her husband together], fears: [being caught between them]}
    capability: {overall_level: 1, skills: {diplomacy: T2}}
    discovered_information: {}
  ealhswith:
    name: Ealhswith
    job: a Mercian noblewoman, daughter of Æthelred Mucel, ealdorman of the Gaini
    belongs: [mercia]
    gender: woman
    character: young, well-born on her mother's side to the Mercian kings; steady, devout; the sources say
      little of her (GM fills from the period)
    in_disorder: neither
    state:
      position: Mercia, the land of the Gaini (Lincolnshire, not sure)
      plan: marry as her family arranges — in 868, Alfred of Wessex (canon_course)
      due: when Wessex comes to Mercia's aid, the match with Alfred is made
    capability: {overall_level: 1}
    discovered_information: {}

  # --- Wessex ---
  aethelred:
    name: Æthelred
    job: King of Wessex
    belongs: [wessex]
    gender: man
    character: pious (Asser says he would not leave his Mass before Ashdown), brave, close to his brother;
      his sons Æthelhelm and Æthelwold are small children
    in_disorder: suffers
    state:
      position: Wessex (Winchester and the royal estates)
      plan: hold Wessex; answer Mercia's call; fight the Army when it comes (canon_course)
      due: when Burgred sends for help, leads the West Saxon host to Mercia
    drives: {wants: [Wessex safe, his sons provided for], fears: [dying with his sons too young to rule]}
    relationships:
      alfred: {tie: brother and heir, attitude: trusting, bond: {history: the last two of five brothers, means:
        the one man he can rely on, habits: rule and fight side by side, wants: Alfred to keep the kingdom
        whole, unsaid: worries what Alfred will do about the boys}}
    capability: {overall_level: 5, skills: {command: T2, sword: T2}}
    discovered_information: {}
  alfred:
    name: Alfred
    job: ætheling of Wessex; the king's brother and second man (secundarius)
    belongs: [wessex]
    gender: man
    character: >-
      about 18; restless, clever, devout, eager to learn letters he never had as a boy; quick to act; troubled
      by illness (Asser); not yet the king he will be
    in_disorder: suffers
    state:
      position: Wessex
      plan: stand by his brother; make a good marriage; fight the Army (canon_course)
      due: when the West Saxon host goes to Mercia, rides with it; the match with Ealhswith is made then
    drives: {wants: [to be worthy, to learn, Wessex to stand], fears: [his illness, God's judgement]}
    capability: {overall_level: 3, skills: {command: T1, hunting: T2, sword: T1}}
    discovered_information: {}

  # --- East Anglia ---
  edmund:
    name: Edmund
    job: King of East Anglia
    belongs: [east_anglia]
    gender: man
    character: young, devout, determined; little is known of him beyond his death (later writers made him a
      saint)
    in_disorder: suffers
    state:
      position: East Anglia
      plan: rebuild after the Army's first winter; fight if it comes again (canon_course)
      due: when the Army enters East Anglia, gathers his thegns to meet it
    drives: {wants: [his kingdom free, God's favour], fears: [renouncing Christ]}
    capability: {overall_level: 4, skills: {command: T1}}
    discovered_information: {}

  # --- the Church ---
  ceolnoth:
    name: Ceolnoth
    job: Archbishop of Canterbury
    belongs: [church]
    gender: man
    character: old, long in office; Canterbury's lands raided by the Danes before; dies in 870
    in_disorder: suffers
    state:
      position: Canterbury
      plan: keep the see; pray; die in office (870, canon_course)
      due: 0870-02-04 dies (February 870; the day is this file's placing)
    capability: {overall_level: 1, skills: {letters: T3}}
    discovered_information: {}

  # --- the west and north ---
  rhodri:
    name: Rhodri ap Merfyn (Rhodri Mawr, "the Great")
    job: King of Gwynedd and Powys
    belongs: [gwynedd]
    gender: man
    character: >-
      experienced, ambitious, a war-leader who beat the Norse before (he killed the Danish leader Horm in 856);
      builds his house's power by marriage and inheritance; married to Angharad of Seisyllwg
    in_disorder: suffers
    state:
      position: Gwynedd (Aberffraw on Môn)
      plan: hold Gwynedd and Powys against the Norse and the English; gain Seisyllwg through his wife's line
      due: 0867-02-02 calls his lords to Aberffraw at Candlemas over the Norse in York and ships off Môn (not
        recorded; this file's placing)
    drives: {wants: [a greater Wales under his house], fears: [the English and the Norse together]}
    capability: {overall_level: 6, skills: {command: T3, spear: T2}}
    discovered_information: {}
  constantine:
    name: Causantín mac Cináeda (Constantine)
    job: King of the Picts (Alba)
    belongs: [alba]
    gender: man
    character: son of Cináed mac Ailpín; hard-pressed by Dublin's raids; deals and fights as needed
    in_disorder: suffers
    state:
      position: Fortriu (Alba)
      plan: hold Alba against Dublin; keep Strathclyde weak (canon_course)
      due: 0867-05-01 musters against the Dublin fleet's summer raids
    drives: {wants: [Alba safe and his], fears: [Amlaíb]}
    capability: {overall_level: 5, skills: {command: T2}}
    discovered_information: {}
  artgal:
    name: Artgal
    job: King of Strathclyde (Alt Clut)
    belongs: [strathclyde]
    gender: man
    character: holds Dumbarton Rock, the old fortress on the Clyde; proud of it; little else is known
    in_disorder: suffers
    state:
      position: Dumbarton Rock
      plan: hold the Rock and the Clyde (canon_course)
      due: when the Dublin fleet comes to the Clyde, shuts himself in the Rock
    capability: {overall_level: 4, skills: {command: T2}}
    discovered_information: {}
  amlaib:
    name: Amlaíb (Óláfr)
    job: King of the Norse of Dublin, with Ímar
    belongs: [dublin]
    gender: man
    character: a sea-king of Dublin; raids Ireland, Alba and the Britons; makes and breaks Irish alliances
    in_disorder: thrives
    state:
      position: Dublin
      plan: raid Alba and the Britons; take Dumbarton Rock (dublin_raids, canon_course)
      due: 0867-05-01 the summer fleet sails north
    drives: {wants: [slaves and silver, kings bending the knee], fears: [Irish kings uniting]}
    capability: {overall_level: 6, skills: {command: T3, seafaring: T3}}
    discovered_information: {}

factions:
  great_army:
    name: The Great Heathen Army
    role: a host of ship-crews under Ivar, Halfdan and Ubba; winters behind ramparts, rides on stolen horses
    in_disorder: thrives
    state: {condition: holds York; well fed on Deira; some thousands strong (not sure how many)}
    drives: {wants: [silver, land, kings broken], fears: [a great battle lost far from the ships]}
    capability: {reach: wherever it can ride or row}
    forces:
      great_army_host:
        commander: ivar
        units:
          jarls_crews: {role: heavy_foot, tier: T3, source: ship_crew, count: 400, condition: steady, marks: 0}
          crews: {role: heavy_foot, tier: T2, source: ship_crew, count: 1800, condition: steady, marks: 0}
          riders: {role: light_horse, tier: T2, source: ship_crew, count: 300, condition: steady, marks: 0}
          bowmen: {role: missile, tier: T1, source: ship_crew, count: 100, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d10}
        position: York
        orders: hold York; let the Northumbrians in through the broken walls and fight them in the streets
        note: >-
          about 2,600 in all (historians disagree — some say under a thousand, some many thousands; this file's
          number for play); it grows only by recorded causes (the Great Summer Army, 871)
    discovered_information: {}
  northumbria:
    name: Kingdom of Northumbria
    role: Deira and Bernicia; two kings reconciled for one war
    in_disorder: suffers
    state: {condition: its capital in heathen hands; its kings at the muster}
    drives: {wants: [York back]}
    capability: {reach: north of the Humber}
    discovered_information: {}
  mercia:
    name: Kingdom of Mercia
    role: the midland kingdom of Burgred; allied to Wessex by marriage
    in_disorder: suffers
    state: {condition: at peace, afraid}
    drives: {wants: [the Army to stay north]}
    capability: {reach: the Midlands}
    discovered_information: {}
  wessex:
    name: Kingdom of Wessex
    role: the West Saxons under Æthelred, with Alfred; Kent and the south-east under them
    in_disorder: suffers
    state: {condition: strong; untested by the Army so far}
    drives: {wants: [Wessex whole]}
    capability: {reach: south of the Thames}
    discovered_information: {}
  east_anglia:
    name: Kingdom of East Anglia
    role: Edmund's small eastern kingdom; gave the Army horses in 865
    in_disorder: suffers
    capability: {reach: Norfolk and Suffolk}
    discovered_information: {}
  church:
    name: The Church in England
    role: archbishops of Canterbury and York, bishops, minsters; land, letters, saints
    in_disorder: suffers
    drives: {wants: [its lands and people safe, the heathens converted or gone]}
    capability: {reach: every kingdom; through priests}
    discovered_information: {}
  gwynedd:
    name: Gwynedd (and Powys) under Rhodri
    role: the strongest Welsh kingdom
    in_disorder: suffers
    capability: {reach: north Wales}
    discovered_information: {}
  alba:
    name: Alba (the Picts and Scots) under Constantine
    role: the northern kingdom
    in_disorder: suffers
    capability: {reach: north of the Forth}
    discovered_information: {}
  strathclyde:
    name: Strathclyde (Alt Clut) under Artgal
    role: the Britons of the Clyde
    in_disorder: suffers
    capability: {reach: the Clyde valley}
    discovered_information: {}
  dublin:
    name: Norse Dublin under Amlaíb and Ímar
    role: the Norse kingdom across the Irish Sea; slave market and fleet
    in_disorder: thrives
    capability: {reach: the Irish Sea and the western coasts}
    forces:
      dublin_fleet:
        commander: amlaib
        units:
          kings_crews: {role: heavy_foot, tier: T3, source: ship_crew, count: 200, condition: steady, marks: 0}
          crews: {role: heavy_foot, tier: T2, source: ship_crew, count: 800, condition: steady, marks: 0}
          gall_gaedil: {role: skirmish, tier: T2, source: hired, count: 200, condition: steady, marks: 0}
        supply: {tracking: usage_die, usage_die: d8}
        position: Dublin
        orders: sail north with the summer (dublin_raids)
        note: >-
          about 1,200; Dublin's own realm is small, its strength is its crews; Irish allies join only by a
          recorded alliance
    discovered_information: {}
  irish_kings:
    name: The Irish kingdoms
    role: >-
      five over-kingdoms and many lesser kings, each raising his own host: Áed Findliath of the Northern Uí Néill
      is king of Tara (862–879); Cerball mac Dúnlainge of Osraige is the strongest king in the south; Cenn Fáelad
      rules Munster, Dúnlaing mac Muiredaig Leinster; they fight each other and ally with or against Dublin by turns
    in_disorder: suffers
    drives: {wants: [tribute, hostages, their neighbours humbled, the Norse kept to their ports]}
    capability: {reach: Ireland; one over-king raises one kingdom's host (realm); never all Ireland's}
    discovered_information: {}
  pc_house:
    name: '[the PC''s house — the player names it, e.g. "the house of <founder>"]'
    role: the PC's family, lands and sworn men
    in_disorder: suffers
    capability: {reach: the PC's lands}
    discovered_information: {}

active_world_pressures:
  great_army_track:
    name: The Great Army in the kingdoms
    origin: the heathen host that landed in East Anglia in 865 and took York in 866
    state: {current: wintering at York; foraging across Deira}
    actors: [ivar, halfdan, ubba]
    trajectory: it moves through the kingdoms by canon_course; where it quarters or raids, order breaks
    track:
      northumbria:
        layer: surface
        direction: destabilising
        pace: every 30 days while the Army is quartered in or raiding Northumbria
        due: 0867-02-01
        on_step:
          -3: the old rule is gone — Northumbria's thegns make their own terms with the Army or flee; the Army
            sets a client king and takes tribute
      mercia:
        layer: surface
        direction: destabilising
        pace: every 30 days while the Army is quartered in or raiding Mercia
        due: when the Army enters Mercia
        on_step:
          -2: Mercian thegns split — some pay the Army for peace, some look to Wessex, some to their own walls
          -3: Burgred's rule breaks; the Army can set whom it likes over Mercia
      east_anglia:
        layer: surface
        direction: destabilising
        pace: every 30 days while the Army is quartered in or raiding East Anglia
        due: when the Army enters East Anglia
        on_step:
          -3: the kingdom falls to the Army; its thegns submit or die
      wessex:
        layer: surface
        direction: destabilising
        pace: every 30 days while the Army is quartered in or raiding Wessex
        due: when the Army enters Wessex
        on_step:
          -2: West Saxon thegns begin to submit to the Army or flee over the sea
          -3: Wessex's king is a fugitive; the Army rules the shires it holds
    discovered_information: {}
  dublin_raids:
    name: The Dublin kings' raids in the north
    origin: Amlaíb and Ímar of Dublin raiding Alba and the Britons of the Clyde
    state: {current: Amlaíb raided Pictland in 866 and took hostages (Irish annals)}
    actors: [amlaib]
    trajectory: toward Dumbarton Rock (870) as recorded
    clock:
      segments: 6
      filled: 1
      pace: every 90 days while Amlaíb's fleet is in the north
      due: 0867-05-01
      on_fill: Amlaíb (with Ímar if he is free) besieges Dumbarton Rock; after four months it falls unless
        relieved; captives sold in Dublin
      stages: {early: 1-3, late: 4-6}
      signs: {early: Dublin ships seen off the western isles, late: the fleet gathers in the Clyde}
    discovered_information: {}

locked_case_truths:
  kin_scheme:
    cause:
      mercian_ealdorman: >-
        Beornwulf wants the ealdormanry. Through Wybrand, a Frisian trader who works the Trent, he has sent word
        to the Army at York that if it comes up the Trent he will give it guides and fodder, in return for their
        backing to rule the shire under whoever they set over Mercia. He has had an arm-ring of hack-silver from
        York as a pledge.
      west_saxon_thegn: >-
        Osric means to take two of the PC's five hides at the shire court. He has paid a priest, Beornheard of a
        small minster near Wantage, to swear that the PC's late father promised the land to Osric's father. The
        PC's charter does not mention it; the old thegn Ealdred who witnessed the grant is still alive.
      northumbrian_lord: >-
        Eardwulf will not ride to York. When the muster comes he will plead a fever and stay home. If the kings
        fail he means to go to the Danes and to Ecgberht and offer himself as lord of the PC's lands, saying the
        PC rode against them. He has already sent his man Cuthred to York with a gift.
      norse_ship_captain: >-
        Þorbjǫrn tells the crew the PC keeps the best of the share and licks Ivar's boots. He has promised eight
        men a larger share if they follow him; at the spring sailing he means to take Sæúlfr and join Amlaíb's
        Dublin fleet in the north.
      welsh_lord: >-
        Iorwerth wants more than his share of their father's land. He has been riding to Cynan, a Mercian
        border lord near the Dee, promising to let his men pass through the PC's land to raid in return for
        backing when the land is divided again.
    prior_events: ["the kinsman's grievance is old — a share, an office, a slight from the PC's father (GM sets from the role)"]
    state: {stage: the first message has gone; nothing yet done that the PC can see}
    evidence:
      go_between: the go-between named above — he knows the message, not why, and will talk for silver, fear,
        or a grudge of his own
      servant: the kinsman's own servant or crewman, who carried or saw something and is uneasy
      token: the pledge or payment (arm-ring, silver to the priest, gift, promised share) — found only by
        looking where the kinsman keeps it
      other_side: someone on the other side (an Army captain, the priest's bishop, Ecgberht's steward, Amlaíb's
        man, Cynan's riders) who might mention it in passing
      retainer: the PC's retainer has noticed the kinsman's absences and said nothing yet
    trajectory: the kinsman acts at his plan's next step; a step done in the open becomes a claim the PC must
      answer at law, in the hall, or with the sword
    discovered_information: {}

development_threads: {}

locations:
  northumbria:
    name: Northumbria
    surface: {baseline: 0, current: -2, tension: 0}
    realm: {population: T3, civil: T2, holder: northumbria}
    conditions: {features: [York and its old Roman walls, the minsters of Deira, the Tyne, Bernicia's
      strongholds], activities: [the kings' muster, the Army's foraging, refugees, monks hiding treasures]}
    challenge_band: {min: 1, max: 10, basis: the kings' war and the Army raiding out of York}
    encounters:
      hostile: [Army riders foraging, outlaws among the refugees, a thegn's men who think you a spy]
      ordinary: [refugees with carts, a monk carrying relics north, a thegn riding to the muster]
  mercia:
    name: Mercia
    surface: {baseline: 1, current: 0, tension: 0}
    realm: {population: T3, civil: T2, holder: mercia}
    conditions: {features: [Tamworth, the Trent, Nottingham, Repton minster, the Fosse Way], activities:
      [Burgred's councils, trade on the Trent, tribute talk]}
    challenge_band: {min: 1, max: 6, basis: a kingdom at peace and afraid; outlaws up to the king's own war-band}
    encounters:
      hostile: [a border feud flaring, robbers on the Fosse Way]
      ordinary: [Frisian traders on the river, a king's reeve collecting dues, a pilgrim]
  east_anglia:
    name: East Anglia
    surface: {baseline: 1, current: -1, tension: 0}
    realm: {population: T2, civil: T2, holder: east_anglia}
    conditions: {features: [Thetford, the fens, the minsters, the coast], activities: [rebuilding after the
      Army's winter, horse-breeding, coastal watch]}
    challenge_band: {min: 1, max: 5, basis: a small kingdom once raided; Edmund's war-band}
    encounters:
      hostile: [a lone raiding ship on the coast, fen outlaws]
      ordinary: [horse-traders, monks, fishermen]
  wessex:
    name: Wessex
    surface: {baseline: 1, current: 1, tension: 0}
    realm: {population: T3, civil: T2, holder: wessex}
    conditions: {features: [Winchester, Reading, the Thames, Wiltshire downs, Kent's coast], activities: [the
      shire courts, the king's progress, hunting, coastal watch]}
    challenge_band: {min: 1, max: 7, basis: a strong kingdom untouched so far; Æthelred's war-band}
    encounters:
      hostile: [a feud at a shire court, a raiding ship on the Kentish coast]
      ordinary: [the king's messengers, a minster's fair, a thegn's hunting party]
  gwynedd:
    name: Gwynedd
    surface: {baseline: 1, current: 0, tension: 0}
    realm: {population: T2, civil: T1, holder: gwynedd}
    conditions: {features: [Aberffraw on Môn, Arfon, the mountains, the Menai strait], activities: [Rhodri's
      court, cattle-raids, the Norse ships off Môn]}
    challenge_band: {min: 1, max: 9, basis: a strong Welsh kingdom on a raided coast; Rhodri's war-band}
    encounters:
      hostile: [a cattle-raid from Powys or the English side, a Norse landing party]
      ordinary: [a bard on the road, drovers, a monk of Bangor]
  dublin:
    name: Dublin
    surface: {baseline: 0, current: 0, tension: 0}
    realm: {population: T1, civil: T1, holder: dublin}
    conditions: {features: [the longphort on the Liffey, the slave market, the fleet], activities: [trade,
      slaving, the kings' councils]}
    challenge_band: {min: 2, max: 9, basis: a Norse war-port under Amlaíb}
    encounters:
      hostile: [a brawl among ship-crews, slavers who see a likely captive]
      ordinary: [traders from everywhere, a skald, a ship coming in]
  alba:
    name: Alba
    surface: {baseline: 0, current: -1, tension: 0}
    realm: {population: T2, civil: T1, holder: alba}
    conditions: {features: [Fortriu, Dunkeld, the eastern coast], activities: [musters against Dublin, cattle,
      the Church of Columba]}
    challenge_band: {min: 2, max: 7, basis: raided by Dublin last year; Constantine's war-band}
    encounters:
      hostile: [a Norse raiding party, a kin-feud]
      ordinary: [monks of Columba, drovers]
  strathclyde:
    name: Strathclyde
    surface: {baseline: 0, current: 0, tension: 0}
    realm: {population: T2, civil: T1, holder: strathclyde}
    conditions: {features: [Dumbarton Rock, the Clyde], activities: [Artgal's court, river trade]}
    challenge_band: {min: 1, max: 6, basis: a small kingdom with a great fortress; Artgal's war-band}
    encounters:
      hostile: [a border raid]
      ordinary: [river traders, herdsmen]
  ireland:
    name: Ireland (the Irish kingdoms)
    surface: {baseline: 0, current: -1, tension: 0}
    realm: {population: T2, civil: T1, holder: irish_kings}
    conditions: {features: [Tara and the Uí Néill lands, Osraige, Munster's Cashel, Leinster, the great monasteries
      of Armagh and Clonmacnoise], activities: [kings' hostings and cattle-raids, tribute, Norse raids from the
      ports], note: "the realm is ONE over-kingdom's raising (about 750 at most); a host bigger than that needs a
      recorded alliance of kings"}
    challenge_band: {min: 2, max: 5, basis: kings at war with each other and with Dublin}
    encounters:
      hostile: [a king's hosting on a cattle-raid, kerns who take a stranger for a Norse spy, Norse raiders up a river]
      ordinary: [monks and scholars, a king's poet, cattle-drovers, traders bound for Dublin]
  york:
    name: York (Eoforwic)
    zone: northumbria
    conditions: {features: [the old Roman walls, broken in places; the minster; the river Ouse; the Army's
      camp and ships], holder: the Great Army}
    challenge_band: {min: 4, max: 10, basis: the Army's main camp and its leaders}
  nottingham:
    name: Nottingham (Snotengaham)
    zone: mercia
    conditions: {features: [a small burh on a bluff over the Trent], note: the Army will dig a ditch and rampart
      here if it comes}
    challenge_band: {min: 1, max: 3, basis: a quiet place for now}
  tamworth:
    name: Tamworth
    zone: mercia
    conditions: {features: [the Mercian kings' hall]}
    challenge_band: {min: 0, max: 6, basis: the king's own seat and his hearth-troop}
  winchester:
    name: Winchester
    zone: wessex
    conditions: {features: [the West Saxon kings' city, the Old Minster]}
    challenge_band: {min: 0, max: 7, basis: the king's own seat and his hearth-troop}
  aberffraw:
    name: Aberffraw
    zone: gwynedd
    conditions: {features: [Rhodri's llys on Môn]}
    challenge_band: {min: 0, max: 9, basis: the king's own seat and his teulu}
  dumbarton_rock:
    name: Dumbarton Rock (Alt Clut)
    zone: strathclyde
    conditions: {features: [a fortress on a twin-peaked rock over the Clyde; one well]}
    challenge_band: {min: 2, max: 6, basis: the Britons' stronghold under Artgal}
  pc_home:
    name: '[ROLE home from the role table]'
    zone: '[ROLE zone from the role table]'
    conditions: {features: '[ROLE — a timber hall, byres, a church or shrine, fields and woods; the Norse PC''s
      is the ship and the crew''s booths in the Army''s camp]'}
    challenge_band: {min: 0, max: 2, basis: the PC's own home}

player:
  identity:
    name: '[UNASSIGNED]'
    age: '[UNASSIGNED]'
    origin: '[ROLE — the kingdom of the role]'
    history:
      - '[ROLE history — head of the house since the father''s death; how the PC came to hold what they hold]'
  appearance: '[UNASSIGNED]'
  archetype: '[ROLE]'
  job: '[ROLE]'
  belongs: ['[ROLE kingdom: mercia | wessex | northumbria | great_army | gwynedd]', pc_house]
  gender: '[UNASSIGNED]'
  character: player-defined in play
  status: rested; at home after Yule
  starting_activity: >-
    1 January 867, winter, at the PC's home; Yule is over; everyone knows the heathen army has held York since
    All Saints' Day. Routine continuation runs to the role's first contact (Opening note), first scene there.
  skills:
    '[ROLE skills from the role table]':
      class: ELITE for the role's war skills (command, sword, spear, axe, seafaring); NORMAL otherwise
      tier: as the role table
      evidence: 0
      class_source: the role's upbringing
      abilities: []
  traits:
    - '[ROLE trait — e.g. the king''s ear (ealdorman) · the king''s companion (thegn) · knows Deira''s back
      roads (Northumbrian) · a captain the crew chose (Norse) · Rhodri''s man (Welsh)]'
  expertise:
    established: ['[ROLE expertise]']
    limitations: ['[ROLE limits — e.g. no letters (most lords cannot read); no standing outside their kingdom]']
  growth_period: {opened: 0, credited: []}
  progression:
    system: numeric_level_xp
    state: {level: '[ROLE level from the role table]', xp: 0}
  condition:
    nerve: {baseline: 1, current: 1, tension: 0}
    conditions: []
    fatigue: rested
    last_rest: full night
  equipment:
    - '[ROLE gear from the role table]'
    - item_id: lords_clothes
      name: wool tunic, cloak with a brooch, boots — fitting the role
      type: clothing
      capability_domain: none
      condition: serviceable
      special_properties: []
      tier: T1
      abilities: []
  money:
    cash: "[ROLE — ealdorman: about 600d in silver pennies and some hack-silver · thegn: about 120d · Northumbrian:
      a bag of stycas and about 60d · Norse: hack-silver and coin, about a pound's worth by weight (not sure of
      the exact weight) · Welsh: little coin, about 30d; wealth in cattle]"
  resources:
    household_stores: {name: the household's food stores, tracking: usage_die, usage_die: d10}
    men: {name: '[ROLE — ealdorman: hearth troop of 30 · thegn: 6 sworn men · Northumbrian: 12 · Norse: the
      crew of 26 · Welsh: a warband (teulu) of 15]', tracking: exact, count: '[ROLE]'}
  routines: {}
  fighting_style: []
  knowledge:
    facts:
      the_army: the heathen army took York on All Saints' Day; its leaders are said to be sons of a sea-king
      role: '[ROLE — what their own people have told them]'
    channels: [the household, the king's messengers, traders, priests and monks, the shire court or the crew's talk]
  item_points:
    rank: '[ROLE rank from the role table]'
    basis: '[ROLE — standing and land]'

world_state:
  location: pc_home
  time:
    season: winter
    day_index: 0
    date: 0867-01-01
    clock_minutes: 600
    daypart: morning
    precision: exact
  environment:
    weather: hard frost, grey sky, short daylight
    land: fields bare, beasts in the byres, Yule's ale nearly gone
  material_history:
    - 865 — the Great Army landed in East Anglia and wintered there; King Edmund made peace and gave them horses.
    - 1 November 866 — the Army rode north and took York; the Northumbrian kings Osberht and Ælla were then at
      war with each other.
    - 856 — Rhodri of Gwynedd killed the Danish leader Horm.
    - 866 — Amlaíb of Dublin raided Pictland and took hostages (Irish annals).
    - 853 — Burgred of Mercia married Æthelswith of Wessex; Mercia and Wessex fought the Welsh together that year.
  unowned_facts:
    visible:
      - The heathen army holds York.
      - The Northumbrian kings are said to have made peace with each other.
    hidden: []
  glossary:
    zh_hans:
      # names are unofficial forms unless the player gives others
      great_army: the Great Heathen Army = 异教徒大军
      ivar: Ivar the Boneless = 无骨者伊瓦尔
      halfdan: Halfdan = 哈夫丹
      ubba: Ubba = 乌巴
      aelle: Ælla = 埃拉
      osberht: Osberht = 奥斯伯特
      ecgberht: Ecgberht = 埃格伯特
      wulfhere: Wulfhere = 伍尔夫希尔
      burgred: Burgred = 伯格雷德
      aethelswith: Æthelswith = 埃塞尔斯维斯
      ealhswith: Ealhswith = 埃尔斯维斯
      aethelred: Æthelred = 埃塞尔雷德
      alfred: Alfred = 阿尔弗雷德
      edmund: Edmund = 埃德蒙
      ceolnoth: Ceolnoth = 切奥尔诺斯
      rhodri: Rhodri the Great = 罗德里大王
      constantine: Constantine = 君士坦丁
      artgal: Artgal = 阿特加尔
      amlaib: Amlaíb = 奥拉夫
      northumbria: Northumbria = 诺森布里亚
      mercia: Mercia = 麦西亚
      east_anglia: East Anglia = 东盎格利亚
      wessex: Wessex = 威塞克斯
      gwynedd: Gwynedd = 圭内斯
      alba: Alba = 阿尔巴
      strathclyde: Strathclyde = 斯特拉斯克莱德
      dublin: Dublin = 都柏林
      ireland: Ireland = 爱尔兰
      irish_kings: the Irish kingdoms = 爱尔兰诸王国
      aed_findliath: Áed Findliath = 艾德·芬利亚斯
      cerball: Cerball mac Dúnlainge = 克尔伯尔
      kerns: kerns = 轻步兵（克恩）
      teulu: teulu = 亲卫战团
      shield_wall: shield-wall = 盾墙
      york: York = 约克
      nottingham: Nottingham = 诺丁汉
      ealdorman: ealdorman = 郡长
      thegn: thegn = 塞恩
      aetheling: ætheling = 王子（有继承资格者）
      witan: witan = 贤人会议
      fyrd: fyrd = 民兵
      hearth_troop: hearth troop = 亲兵
      wergild: wergild = 偿命金
      hide: hide = 海德（土地单位）
      bookland: bookland = 特许领地
      danegeld: danegeld = 丹麦金
      currency: penny / shilling / pound = 便士／先令／镑
      seasons: winter / spring / summer / autumn = 冬／春／夏／秋
      round: ROUND N = 第 N 回合; saved R40 = 已存 R40; save R50 = 下次存档 R50
      stats: HP = 生命, XP = 经验, Level = 等级, fatigue = 疲劳, money = 金钱
      bands: YES, AND = 是，而且; YES = 是; NO, BUT = 否，但是; NO, AND = 否，而且
      outcomes: Success = 成功; Failure = 失败; Difficulty = 难度
      item_points: item points = 物品点数
```

## Setting notes (GM-facing)

- **Opening.** 1 January 867, at the PC's home. Routine continuation (engine §2) runs to the role's first contact, first scene there — Mercian ealdorman: 0867-03-10, Burgred's council at Tamworth on the news from York · West Saxon thegn: 0867-04-10, Osric's claim at the Easter shire court (or earlier if the PC meets the case's evidence) · Northumbrian lord: 0867-02-15, Ælla's summons to the muster · Norse ship-captain: 0867-02-10, Ubba's foraging ride, which Ubba asks the PC's crew to join · Welsh lord: 0867-02-02, Rhodri's council at Aberffraw. Before that, the winter passes in one short season line; no invented errand or question fills the gap. The player may act before the contact, and the skip stops at their action.
- **Season reports.** Short and concrete: what the land gave, who in the household grew, fell ill, was born or died, what news came and by whom. Not a list of everything in the world.
- **Kings are people.** Ivar is patient and cold; Halfdan wants a kingdom; Ælla is proud; Burgred pays; Æthelred is pious and brave; Alfred is young and restless; Rhodri is the cleverest king on the island. Each acts on their own plan and knowledge.
- **The house.** The spouse has a mind of their own and their own family's interests. Children grow and change; the GM gives each a temper once and keeps to it. The retainer knows more than he says. The rival kinsman is charming. None of them is a quest-giver.
- **Marriages.** Matches are proposed by heads of houses through real channels (the spouse, a neighbour, the king). A good match is worth land, men and allies; a bad one costs. The young people have their own wants.
- **Faith.** Played straight on every side. A saint's relic matters because people believe in it. The Army's men take baptism when it pays.
- **Pay and prices.** Real England c. 870 (economy_model): land and food rent first, coin rare. A pound of silver is a great sum.
- **History holes.** If unsure what the sources say, search; never guess. Saga stories are tales told in halls.
- **Death.** When the PC dies, run the full review of their life, every deed, every name. Then ask: go on as the heir, or end.

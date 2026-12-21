# CHANGELOG — NEW ENGINE

Not read in play. Load it only to bring a save or BACKGROUND made before the newest entry forward (engine §16.5 MIGRATION). Changes are listed newest first, by version and date; migration rules oldest first.

## Migration of old saves and backgrounds

Apply before the first ROUND, oldest rule first. Rules, not guesses; nothing marked degraded.

```text
< v6.0  pending_payoffs.<id> → rights_obligations.<id> {type: owed, parties:
  [payer, payee], state: {benefit, condition, due}}
  unresolved_consequences[i] → world_state.pending.<id> {what, cause, due}
  open_suspicions.<id> → <held_by>.knowledge.suspicions.<id> {description,
  concerns_act, attached_to}; held by no one → the faction that would hold it
  trackers.<id> → a clock at the owner that references it, else
  world_state.pending.<id>
  growth_evidence + ceiling_evidence → evidence (their sum), every actor
  condition.injuries → condition.conditions, each with source: body
  locations → surface {baseline from the band's basis, current = baseline,
  tension 0}; undercurrent and cover only where the BACKGROUND sets them; v5.4
  `danger` dropped
  actors with tracked condition → nerve {baseline from history, current =
  baseline, tension 0}, unless the BACKGROUND replaces nerve
  ending_conditions → core; enabled_modules.bounded_scenario_endings dropped
  each moved record: `− <old id> :: moved (v6.0)` and `+ <new id> :: …` in the
  first chain after load
v6.0, Oct 23 → v6.0, Oct 26
  how to tell  BACKGROUND starting_item_points or enabled_modules.equipment_power_tiers;
    save item_points as a number, player_corrected, romantic_interest, or a pressure
    with both zones and a clock
  item points  BACKGROUND starting_item_points {points, basis} → player.item_points
    {rank, basis}; rank from the PC's standing and income, never the old points:
    no home or income, shunned → outcast · scraping by, casual work → commoner ·
    paid trade, job, or licence → working_adult · owns a business or property
    with staff, officer, guild master → well_off · nobility, executive → elite;
    basis keeps the old line
    save player.item_points <number> → {current: max, max: by rank, rank}: the
    new pool starts full
  equipment tiers  enabled_modules.equipment_power_tiers dropped (core, §10.6);
    an item with no tier → T1
  pressures  a pressure with zones and a clock → track, one entry per zone:
    {layer, direction (default destabilising), pace and due from the clock,
    on_step}; the zone where the on_fill happens gets on_step {<next step past
    its current value in its direction, at most ±3>: <the clock's on_fill>}, the
    other zones on_step {}; that layer already at ±3 → use the zone's other
    layer; the clock's filled count, stages and signs drop (the zone's current
    and its signs already carry them); a pressure with a clock and no zones
    keeps it as is; a pressure paced in hours or days, faster than a zone can
    move, or counting toward a fixed number (offerings, raisings), keeps its
    clock and drops its zones
  relationships  romantic_interest → dropped; its state, in plain words, joins
    that side's attitude (e.g. "warm, interested"); bond unchanged
  continuity  continuity_status.player_corrected → continuity_status.corrected
  each moved record: `− <old id> :: moved (v6.0, Oct 26)` and `+ <new id> :: …` in
    the first chain after load
v6.0, Oct 26 → v6.0, Oct 27
  how to tell  npcs or factions without in_disorder
  in_disorder  set when the actor's plan first meets §13.1 ZONE, from role and drives
    (works against order → thrives · relies on it → suffers · mixed or
    indifferent → neither); recorded once: `+ <owner>.<id>.in_disorder :: <value>`
  economy_model  none → the real economy nearest the setting (engine §15 PRICES)
v6.0, Oct 27 → v6.0, Oct 29
  how to tell  a development thread with only `note:`; a `{value: , basis: }` score on a
    faction or deal; a zone layer without `stepped`
  modules  a missing enabled_modules entry is now on; an explicit false stays false
  threads  a thread with only `note:` → {direction: <the note>, origin: background,
    state: open, status: active}; entries holding lore, perks, seeds or rumours are
    not threads: read them as setting notes, never as player development
  scores  `trust {value, basis}`, `aboard_trust`, `file {value, basis}` and the like →
    dropped; what they recorded lives in credit and grievance (engine §13.1
    STANDING); a record of notable acts keeps its one-line entries, never a number
  stepped  a zone layer without it → not stepped this week
  anchors  Last Train world_state.outside_anchors.<id> → npcs.<id>.state.anchors
    (pc → player.anchors)
v6.0 → v6.1
  saves and BACKGROUNDs load unchanged; a v6.0 chain file is read as the deltas
  file for the next save, then dropped
v6.1 → v6.2
  saves and BACKGROUNDs load unchanged; a canon_course beat without `quest` is
  read as before (the helper lists only beats that name their quest)
v6.2 → v6.3
  saves and BACKGROUNDs load unchanged; an actor already with the PC and no
  `state.aim` is weighed by §13.1 JOIN AIM at its next act and recorded then
v6.3 → v6.4
  how to tell  enabled_modules without mass_battle; a zone with no realm
  modules  mass_battle is on (a missing entry is on, as for every module)
  realm  a zone holding a polity and no realm → derived from the record when a
    war first reaches it (engine §E REALM), committed:
    `+ locations.<id>.realm :: {population, civil, holder}`
  forces  a host recorded as prose or a rough count → factions.<id>.forces.<f>
    with units by role, tier and source when it first fights; total kept at the
    recorded count, never above the realm's field max without a recorded cause
  a BACKGROUND's own battle rule doing engine §E's job → engine §E, unless the
    BACKGROUND lists it in `replaces`
v6.4 → v6.5
  saves and BACKGROUNDs load unchanged
v6.5 → v7
  how to tell  a save whose capsule has no `layout: v7` (records as `<id> :: <content>`
    lines)
  save  helper `migrate --save <old> --background <BG> --out <new>`: every record
    folded into one tree by owner, open before closed; `old | R112: new` chains
    and field lines become the current value with the older ones in `_was`;
    material_history bookkeeping (clock, money, location, notes) kept where it
    was and listed for review, never dropped; the readable part read as before
    and written by merge from then on; validate --against the old save → valid
  BACKGROUND  loads unchanged; top-level order is layout only
  item points  a pool that was refilled by a good rest keeps its current value;
    from now on it refills only by buying or at a place that supplies the PC
  HP  a night's rest heals ½ max (was full); a wound already healing keeps the
    time it has had
  Witcher Griffin Graduate run  the compact's length is [DEADLINE] in the
    BACKGROUND: a run in progress keeps day 1095 until the player sets it
```

## Changes

```text
v7, Dec 21 (backgrounds redone; engine files unchanged)
  new     Monster Hunter: The Kagari Basin; Skyrim: The Dragonborn brought to v7
  ids     AC, Cyberpunk, SCP and Skyrim: background_id back to the id their saves
          carry, so old saves load
  AC      rooks_rising: pace 4 days, two boroughs at a time after Whitechapel; all
          seven held by about Day 130 unhelped, before the ball
  Skyrim  Torvald level 5 with T2 one-handed, archery and speech (requested);
          fighting_style restored; chapter.end back to Alduin's defeat; Mirmulnir
          acts on Day 3 and Day 6, not on the Dragonstone; Riverwood band max 10,
          Bleak Falls 12; role, type, source_ref and objective on every quest
  CK3     Dublin fleet about 1,200, Ireland population T2; Ivar and Ímar one record;
          war-gear priced from the Lex Ribuaria; hired guard 1d a day; CHAIN root
          has no quest_level
  SCP     Omega-16 back among the canon units (it is named in SCP-3947); SCP-3870-1's
          interview contract back in canon_course; work notes removed
  Ashfall role, type, source_ref, objective and child_quests back on the three
          quests; stray text cut from old_seal; CHAIN root has no quest_level
  Cyberpunk  park power clock 3 segments, fills on the April 15 deadline; old-run
          names and notes removed
  Witcher  monster part prices stated as prices, not as an old run's sales
  dues    dates the helper could not read rewritten (Skyrim 8, SCP 2, CK3 1)
v7, Dec 8 (before any further run, so the version stays)
  BACKGROUND_TEMPLATE  §0.4 CHALLENGE: location bands and quest levels come from
          the world's own threats, causes and opposition, never from the PC's
          level; the world holds work well below, near and well above the PC;
          §8 `quest_level` field; §14 band text says the same
  backgrounds  every zone's band max sits 5 to 15 levels above the PC's starting
          level (quiet places +5, the worst place up to +15); bosses, rivals and
          top threats raised to fill those bands (e.g. AC Starrick 7 → 15, CK3
          Ivar 7 → 15, CoC Jiang 6 → 12, Sheet Anchor Lara 9 → 15, TWWH Sera
          9 → 15); quest levels set from each quest's own opposition (level +
          the skill it fights or works with); threat levels added where none
          existed (Ashfall cinderling 6, pack 10, ridden hollowed 8; CoC Drowned
          Kin 10; Cyberpunk combat drone 8, heavy mech 16; TWWH mire-drake 11,
          lone rock-wyrm 14, the pass's wyrms 20); TWWH m8–m11 set when they
          open; Tarnstead q00 quest_level dropped (no levels in that campaign);
          flow-style band bases with commas quoted so they parse; Last Scion,
          Tarnstead bands (no levels), Sheet Anchor's two closed zones and the
          Witcher unchanged
  size  backgrounds +3,430 bytes in all (AC +731, Ashfall +91, CK3 +508,
          CoC +473, Cyberpunk +119, Last Train +180, SCP +137, Sheet Anchor
          +317, Skyrim +52, Tarnstead −19, TWWH +841)
v7, Dec 7 (after the Witcher Griffin Graduate v6.5 run, R1–R134)
  save    restructured: the helper writes the whole save; the capsule is one tree
          per record, filed by owner, open before closed (quests open/closed,
          rights open/closed/records, actors present/departed, pressures
          running/resolved, cases open/resolved, threads open/closed); every
          field keeps its past values (`_since`, `_at`, `_was`); Part A player
          block built from `player.*` GM-Δ lines; index status read from records;
          material_history takes events only (merge refuses clock, money,
          location, item points, notes); `·` note lines in GM-Δ blocks; a record
          another names cannot be retired, it closes (RESTRICT)
          (the run: 70 shadowed field lines, 5 dangling links, 187 of 269
          material_history entries bookkeeping, index and player block out of
          step with the capsule)
  engine  §3 GOOD REST no longer refills item points; §6 FILING material_history
          defined; §8.1 entry applies into the record, `·` notes, RETIRE never a
          named record; §16.1, §16.3 TRACE before the build, AUDIT on every save
          with list-and-ask, REVIEW (was AUDIT) at R20, R40…; §16.4 valid means
          no value or past value dropped; §16.2 import order follows the save
          §D REFILL: only by buying (BACKGROUND item_point_price) or at a place
          that supplies the PC, never by rest
          §10.5 RECOVERY: a night's rest ½ max HP, a full day of rest full
          §13.1 WORK SOURCE HOW MUCH: each job is a cause in the world inside its
          zone's band; the count follows the causes, never a fixed number
          §13.2 DOWNTIME: letters, weather, season and wounds take their time
          §14.2 LEVEL: realistic, never raised over time; above the PC goes to
          those who handle it; SHARED: `with: [ids]`, credit as agreed
  helper  merge rewritten (whole save, tree apply, history, groups, RESTRICT,
          bookkeeping refusal, index refresh); new `migrate`, new `audit`
          (vouching, stale dates, pending words on closed records, links to
          retired records, quest closed with no XP or open contract, index,
          overdue); validate checks values and past values; dues and flatten
          read the new layout; points: --refill removed, --buy N --price P and
          --supplied added
  SAVE_TEMPLATE  Part B redrawn for the new layout; item points text; quests `with`
  AI_RULES  tidied by topic (records, output, play, language, narration,
          invariants, examples, tools); saving procedure with trace, merge of the
          whole save, migrate, audit and list-and-ask; new lines for player-block
          GM-Δ, map merge, material_history, `·` notes, closing contracts by
          status, downtime, item points, work at its real level; line map
          delivered beside it
  BACKGROUND_TEMPLATE  parts reordered to the save's owner order (quests, rights,
          people, pressures, cases, threads, locations, endings, player, opening);
          section numbers and cross references follow
  backgrounds  all 13 reordered to the same order (content checked identical);
          Witcher Griffin Graduate: zone bands raised (Beauclair 2–8, Moncalieri
          2–10, Stupinigi 3–10, the plain 2–8, Chieri 2–8, Poirino 2–9, Roero 2–8,
          the duchy 2–17); ACCEPT counts only work within 2 levels of the PC's,
          shared work and work passed to a master by agreement; WORK and SUPPLY
          lines; item_point_price 10; the compact's length left as [DEADLINE]
  size  engine 96,443 → 99,438 bytes; AI_RULES 16,122 → 17,893; SAVE_TEMPLATE
          15,157 → 17,586; BACKGROUND_TEMPLATE 38,852 → 39,260; helper 114,468 →
          153,648; backgrounds ±6 bytes (version line), Witcher 75,852 → 77,766;
          a save grows: Witcher R134 198,396 → 241,357 migrated (+22%, past
          values kept)
v6.5, Dec 2 (skill growth; before any v6.5 run, so the version stays)
  engine  §11 QUALIFIES: the Difficulty route counts from 13 (was 15), in every
          campaign; with a numeric Challenge, Difficulty 13 = base 10 + three
          adverse conditions; §10.3 NEVER (raised for growth) unchanged
          §11 PERIOD, §11.1, §13.1 NPC GROWTH: up to 3 evidence credits per skill
          per growth period (was 1); the cap lives in the helper; credited lists
          a skill once per credit
  helper  accrue: condition gain +1 from Difficulty 13, +2 from 17 (was 15, 19);
          PERIOD_CREDITS = 3; --credited N (times already credited this period),
          at the cap gain 0
  SAVE_TEMPLATE  credited note follows the cap
  migration  none: credited keeps its shape
  size  engine 96,401 → 96,443 bytes; helper 113,781 → 114,468; SAVE_TEMPLATE
          15,133 → 15,157
v6.5, Dec 2 (after the CK3 Britain 867 v6.4 London run, R1–R53)
  engine  §7 CONTINUE: "go on", "continue", "go" or the like → the GM's open
          suggestions become the player's order, cost and risk as shown (§10.4
          DECLARE), and the GM develops the scene and the PC's routine steps;
          "wait" carries on under the current order (moved from AI_RULES)
          §7 CARRYING OUT ORDERS: a direct order, plan or speech → physical detail
          only (§2 READ); the PC says or does nothing the player didn't; a GM
          option picked binds as the GM wrote it (the London run R6: "openly"
          played as Eadric shouting his name)
          §2 ROUTINE CONTINUATION: after a direct order, only the time and steps
          the order covers, then stop at its end
          §14.2 ACCEPT: "go on" to a GM suggestion to take it
  AI_RULES  "Continue … never grants new permission" (v3.0) removed: replaced by
          engine §7 CONTINUE; the NPC-asks-the-PC line (v6.1) holds during "go on"
          or routine continuation only, under a direct order the PC says only the
          player's words; "Unstated steps": under a direct order, physical detail
          only
  helper  version 6.5 only
  templates, backgrounds  version only; background_ids kept
  size  engine 95,770 → 96,401 bytes; AI_RULES 16,021 → 16,122; helper,
          SAVE_TEMPLATE, BACKGROUND_TEMPLATE unchanged in size
v6.4, Nov 30 (after the CK3 Britain 867 v6.3 run)
  engine  Part 2 module E Battles (mass_battle, on by default), judged by T1–T4 like
          every other power: units with role (heavy_foot · spear · heavy_horse ·
          light_horse · missile · skirmish · siege; counters listed in §E), tier
          T1–T4 (training and kit together), source (levy · standing · hired ·
          sworn: caps the tier, read like drives) and condition (steady → shaken →
          broken); four phases (scout, range, clash, pursuit); three fronts when
          both sides can fill them; each side's force tier per front = the tier of
          most of its men, ±1/±2 for numbers (about 2:1, 4:1), matchup and ground;
          ForceMod = the force tier gap in ToolMod's place, 4+ certain; results
          move condition one step; no headcount maths in the roll
          REALM: population (how many) and civil (how many at once, how well kept:
          standing troops up to its tier, levies one below, supply die, siege at
          T3), T1–T4; never sized from Challenge, Difficulty or the PC
          §10.3 capability grade (no numeric progression) read from the skill tier;
          §10.5 vitality by best physical or combat tier, healing items by tier;
          §13.10 horror difficulty by the horror's tier (values unchanged)
          §2.1 route to §E; §6 locations own realm; §10.2 army → ForceMod only
  AI_RULES  never size an army to make a fight harder, fairer or more dramatic;
          a land first reached gets its realm before any force there is named
          (the CK3 run: Ireland's hosts grew to fit the trip); Battles procedure
  helper  version 6.4; `check --forcemod` (the force tier gap in ToolMod's place)
  templates  BACKGROUND_TEMPLATE: unit_types, unit_sources, calibration unit_tiers
          and realm_tiers (field: rough host per population tier), faction forces,
          location realm, module mass_battle; SAVE_TEMPLATE: faction forces as field
          paths, location realm, module mass_battle
  backgrounds  twelve brought to v6.4 (AC Syndicate, Ashfall Hunter, CK3 Britain 867,
          CoC Shanghai Tides, Cyberpunk RED, Last Scion, Last Train, SCP Omega-99,
          Sheet Anchor, Tarnstead, TWWH, Skyrim); background_ids kept; old files
          removed; all: mass_battle module line; commas inside {…} that split one
          value into stray keys made semicolons (text unchanged); quest status
          locked_until_* → blocked with a trigger (CoC, Last Train, SCP, TWWH,
          Skyrim; Last Train stations and SCP assignments given triggers)
          CK3: units steady/condition, realm_tiers.field, thegns sworn T3, levies
          one below civil; Last Scion: garrison and coalition as §E forces (counts
          owned there), realms for Greywatch and Merewyn; Skyrim: unit types,
          realms for Whiterun and Solitude, game-scale field sizes; AC Syndicate:
          gang crews as unit types, gang war fights run as §E
  size  engine 90,990 → 95,770 bytes; AI_RULES 15,253 → 16,021;
          SAVE_TEMPLATE 14,784 → 15,133; BACKGROUND_TEMPLATE 37,006 →
          38,852; helper 113,167 → 113,781
v6.3, Nov 10 (after the Sheet Anchor v6.2 run, R1–R38)
  engine  §13.1 JOIN AIM: an actor joining the PC's undertaking is weighed from the
          record (its own want at record weight, clash with the PC's goal now,
          recorded ties) into one row: own (keeps want and plan; follows fully,
          follows outwardly, or works against), adopt (takes the PC's goal), none
          (any reason follows); recorded at state.aim; own needs its own move with
          a due and a split trigger, never "follow/help the PC"; re-weighed only on
          a material relationship event, the split, or the want met or lost
          §13.1 ROLL: the asked actor's own want or fear the answer touches takes a
          column slot first, at record weight
          §13.8 TRAIT: a character line sets what an actor tries, how, and its
          voice, never whether it works; actor vs actor = one roll, the other as
          Challenge; comic luck colours a result, never makes it
  AI_RULES  unstated steps are the PC's own only: an ally never plans or decides
          for the PC
  helper  version 6.3; validate/dues list joined_aim_open: an npc with aim row own
          and no due or no split
  templates  SAVE_TEMPLATE, BACKGROUND_TEMPLATE: optional aim field in actor state
  backgrounds  AC Syndicate, AC Wrong Hands, Sheet Anchor: version 6.3 only;
          background_id kept (saves point to it); the v6.0 backgrounds unchanged
  size  engine 89,431 → 90,990 bytes; AI_RULES 15,156 → 15,253 bytes;
          SAVE_TEMPLATE 14,657 → 14,784; BACKGROUND_TEMPLATE 36,879 → 37,006;
          helper 111,665 → 113,167
v6.2, Nov 4 (after the AC Syndicate v6.1 run; a full rule audit)
  engine  §1 WORLD: the world owes the player no content and holds none back (was
          "nothing must reach the player", read as "keep scenes empty")
          §2.1 routes added: an actor reacting to or judging the PC (§9, §13.8),
          a stated development direction (§13.9), a dues TRIGGER line or a blocked
          quest's trigger (§13.2, §14.2)
          §9 GRADE, JUDGEMENT, ENEMIES: no moral commentary in narration or any
          actor, moved from §13.8 into Part 0; ENEMIES: no pity and no worse opinion
          of the PC for an enemy killed, beaten, captured or humiliated, from the
          PC's side, unharmed bystanders or the narration; fear shown as caution,
          never disapproval; only real cruelty beyond the setting's norms turns them
          §13.1 DUE AT CREATION: a due is a clock time or a registered trigger (was
          "dated")
          §13.2 FIRE: a plan acts at its due if its cause still holds; an actor
          REPLANs, a pressure is STOPPED; a TRIGGER line met, even earlier and
          unnoticed, fires now from current state
          §14.2 BLOCKED (a quest waiting on its trigger) and CANON BEAT (opens on
          `opens`; its quest(s) are its record) defined
          §16.2 step 7: after the intro, routine continuation runs to the first
          point the world reaches the PC; that is the first scene; nothing
          invented fills the gap; step 8: a restart with the same PC keeps the
          player's setup
  AI_RULES  dues: --deltas replaces checking by hand; settle TRIGGER lines too;
          the mid-job stop sized to an uncovered material cost or risk in the
          player's order; the no-pity line widened to bystanders and narration
  helper  version 6.2; dues lists blocked quests' triggers and unopened canon
          beats as TRIGGER lines; due text shown to 240 characters; FIRE wording
  templates  BACKGROUND_TEMPLATE: canon_course as beats with opens and quest;
          quests status and trigger; actor due may be a time or a trigger; §13.3
          reference fixed
  backgrounds  AC Syndicate: version 6.2; each canon beat names its quest;
          Starrick's due watches the Rooks' first Whitechapel mark; Londoner first
          contact Day 3; mill-children channel noted; background_id kept
  size  engine 87,436 → 89,431 bytes; AI_RULES 14,688 → 15,156 bytes
v6.1, Oct 30 (after the AC Syndicate v6.0 run)
  engine  GM-Δ back in the turn: every ROUND ends with its whole block, plain text,
          as in v5.4; no chain file; a save is built from the previous save plus
          the GM-Δ blocks copied from the turns at save time (§2 step 11, §2.2,
          §8.1 SAVING, §16.1, §16.3, §16.4); the Oct 30 masked display and the
          chain file delivered beside each save removed
  AI_RULES  the full v5.4 set restored (the Oct 29 cut removed guards the engine
          does not hold: stops, unstated competent steps, two readings, obvious
          answer before a roll, never the worst by default, invariant failures,
          narration craft); left out: the b64 line (no encoding since v6.0) and
          the round-80 reminder (dropped Oct 26); added from the AC run: answer
          an NPC in character and play on, the goal is not the method, an unaware
          target opposes with awareness, no pity for the enemy on the PC's side,
          no GM-only knowledge to the PC, the intro at a new game; dues read the
          newest save only
  helper  version 6.1; --deltas wording (a file of GM-Δ blocks, no chain)
  backgrounds  AC Syndicate: version 6.1; norms.law_and_outlaws "War" line (no
          pity for Blighters or Templars; fear allowed; only real cruelty turns them)
  size  engine 87,708 → 87,436 bytes; AI_RULES 4,382 → 14,688 bytes
v6.0, Oct 30 update (same version; from the AC Syndicate start)
  engine  §2.2 GM-Δ: the turn shows the whole block every ROUND — visible entries
          in full, hidden ones as `<id> :: [hidden]`, a record the player hasn't
          met with `?` for its record id — so a world that isn't moving shows;
          §16.1 DELIVERY: the chain file since the previous save is delivered
          beside the save
  AI_RULES  stop guards restored (dropped in the Oct 29 cut without an engine
          replacement): no stop for confirmation, flavour, drama, output length,
          or a subsystem; an NPC speaking to the PC is answered in character and
          play goes on unless the answer commits the PC to something material;
          no fight stop while the plan covers the next exchange; no confirming
          trivial steps; the visible turn line names the round's GM-Δ
v6.0, Oct 29 update (same version; from a review and a legacy sweep)
  engine  modules on by default; a BACKGROUND turns one off (Part 2); with XP off,
          the engaged opponent's power is the base Difficulty and its attacks stay
          stakes (§10.2, §10.3)
          GM-Δ: the full block goes to the chain file; the turn shows only
          player-visible entries; dues and encounter rolls stay out of the reply
          (§2.2, §8.1, §16.1)
          §13.3 is encounters only: actors, pressures and pending consequences
          move by §13.1 and §13.2 FIRE (no second pass); REPLAN also on new means
          or an opened channel (§13.1)
          §13.2 ADVANCE: a surface roll per daypart the PC spends in a zone and a
          month step every 30 days, both from one `dues --since` call; daypart
          bounds defined
          §13.4: marks past a boundary stay in tension; `stepped: <day>` records the
          weekly step; BASELINE limits only improving acts
          §13.6 SOLVABLE: routes are added only when a case is built, never in play
          helper maths no longer written in the engine (CapabilityMod bands,
          growth and class thresholds, XP formula and table, encounter table,
          tension marks, HP/MP maximums, casting cost, item-point maximums and
          refill)
  AI_RULES  cut from 10.8 KB to 3.8 KB: every line the engine already says removed
          (incl. the invariant list and chapter steps); helper runs in the
          sandbox, never read in; one chain-file procedure; dues with --since and
          --pc-zone; save procedure shortened
  helper  BACKGROUND loader reads every yaml block (an indented block continues
          the one before); stability keeps surplus marks, enforces the weekly
          step from --stepped/--day, lets nerve step more than once; dues
          --since-day/--since-clock/--pc-zone/--arrived roll the owed encounters
          and list month steps and undercurrent contacts; legacy readers removed
          (encoded entries, `- id:` capsules, invented calendars, `injuries`)
  templates  modules default true; development_threads shape; `stepped` on zone
          layers; legacy save lines removed
  backgrounds  all ten: scores dropped (SCP trust and probation-file number, Last
          Train aboard_trust, Cyberpunk tallies and downtime counter); lore and
          notes filed as threads moved to setting notes; calendar dues written as
          Day N (Skyrim, Last Scion, Tarnstead: the helper reads Day N and ISO);
          section references; "injury" → lasting condition; CoC ENEMIES COME
          removed and Lin given a due; Last Train anchors held by each actor;
          background_ids kept as they are (saves point to them)
  migration  rules for files older than v6.0 dropped except "< v6.0"
v6.0, Oct 27 update (same version)
  engine  §15 PRICES: a price, wage, or payment the BACKGROUND list doesn't give
          follows its economy_model (none → the real economy nearest the
          setting), by value to the buyer; quest level never sets pay
          §13.1 ZONE: an actor's uncertain plan reads the zone it happens in
          (open act → surface, hidden act → undercurrent) by its in_disorder
          (thrives | suffers | neither, §6 actor_core); merged with "here" so the
          zone counts once; §13.7 RESPONSE reach now reads ZONE (surface −3 still
          stops an institution's response)
          §13.2 FIRE: a due is a check, never a delivery; the list comes from the
          helper; §13.3 step 1 and §13.5 CHECK point to it
  AI_RULES  guard: a due is never staged where the PC is; Dues procedure (chain
          file kept current, `dues` on each material time advance)
  helper  dues command: what is due now, next, and on a trigger, with each
          actor's zone, in_disorder and ZONE point; validate's dues list now
          reads `Day N` dues and ISO dates on one day scale (before, relative-day
          dues were never reported overdue)
  templates  BACKGROUND_TEMPLATE setting_anchors.economy_model (optional);
          in_disorder on npcs and factions (BACKGROUND_TEMPLATE, SAVE_TEMPLATE)
v6.0, Oct 26 update (v6 still in progress; same version)
  engine  romance rule removed (§13.1, §6): attitude, bond and drives carry it
          pressure clocks merged into stability: a zone-bound pressure is a
          track whose advances are marks on that zone (§13.5); clocks stay only
          for pressures bound to no zone and for short emergencies faster than
          a zone can move
          encoding (b64/rot13) removed (§2.2, §8.1, §16.3, §16.5)
          equipment tiers core (§10.6; Module B removed)
          item points rewritten (§D): buys back skipped prep, an item or a prep
          action; pool by social rank (working adult 60), +20% of max per good
          rest; T1/T2 prices for weapons, armour, tools; nothing above T2; points
          cover money; D.2 gaining removed
          off-screen actors: dues fire wherever the actor is, skips run ADVANCE in
          full (§13.2 EVERYWHERE); an actor a quest, pressure, or case names gets
          a dated plan at creation (§13.1 DUE AT CREATION); §13.3 step 1 no longer
          limited to "here"
          wording: one word per meaning — material (meaningful/important),
          uncertain, recorded vs established (§3), good rest (§3), attitude
          (impression), owed entry, corrected, RETIRE (DROP), pressure (process),
          decision stop (decision gate), LASTS (instruction scope), danger
          (threat), contact (undercurrent exposure), answer (roll band),
          capability grade, vitality, location (place)
          §16.8 RETIRE list reads "never an open item or knowledge" (was listed as
          droppable)
  AI_RULES  redone as general guards grouped by model habit; per-line run tags,
          R80 reminder, b64 line, and lines restating engine rules removed
  helper  encode and decode commands removed (old encoded saves still read);
          capsule always plain; points command (spend, refill); dues read
          pressure tracks; item_points left out of readable_losses
  templates  item points by rank, tool_prices, track/clock pressures, corrected,
          romance field removed, equipment tier always on
v6.0, Oct 23 (structural)
  engine  stability: zones carry surface (−3..+3) and undercurrent (none..−3), a
          cover actor between them; one shared tension rule (3 / 5 / 6 marks per
          boundary, zones one step a week) (§13.4)
          §13.3: a surface roll every daypart in a zone, never cancelled by actors
          or quests, hostile share by surface, size read from the challenge band
          (weight table gone); an undercurrent roll on exposure only (sites,
          hours, trail, its pressure filling)
          §13.10 nerve: mind and nerve on −3..+3, horror check, day marks, mind
          conditions; morale, witnesses and REPLAN read it
          §13.5 pressures name zones and layer; optional stages with signs; LIVE
          cut; §13.4 SHAPE cut
          §10.5 lasting injury → lasting condition {source: body | mind}
          §11 one evidence counter (ceiling_evidence folded in)
          §6 owners 21 → 17: payoffs → rights_obligations (owed), consequences →
          world_state.pending, suspicions → holder's knowledge, trackers → clocks
          §14.3 endings core (Module C removed; chapter.end is a condition; ending
          review moved here from AI_RULES)
          §4 a background rule covering an engine rule's job replaces it
          §10.4 one DECLARE rule for danger before commitment; §13.8 PACE and OWN
          STATE folded into §13.1; I6: no bias toward or away from combat
          moved in from AI_RULES: "ps" (§7), full narration on repair (§2.2),
          LANGUAGE (§9), ending review (§14.3)
  AI_RULES  only guards against model habits remain; game-rule lines removed or
          moved to the engine
  helper  encounter (surface and undercurrent rolls), stability (marks and
          steps for any layer); one evidence counter; owner lists; lint for
          lasting conditions; dues and audit read world_state.pending and zones
  templates  locations stability, cover, encounters; pressures zones, layer,
          stages; nerve; owners merged; replaces; horrors; undercurrent_pool
  backgrounds  all brought to the v6.0 template
v5.4 (Oct 21; after the v5.3 test runs, SCP Ch2 and TWWH)
  engine  §16.4 valid: true names what it covers (no capsule id dropped) and
          sends readable losses to the GM's check; §16.5 migration moved here;
          §16.8 SHOW: the DROP list's player-known records shown before WRITE
  AI_RULES  GM-Δ examples from the Ashfall, SCP Ch2 and TWWH runs; save step 5
          checks readable_losses and shrunk; chapter steps use flatten --summary
          and SHOW
  helper  validate --against lists readable_losses (player block); flatten
          --summary and known_to_player; flatten places list-item paths
          (credit.<id>) instead of reporting a conflict; doc text that repeated
          --help trimmed
  templates  version only
v5.3 (Oct 16)  chapter rebase (§16.8), helper flatten
```

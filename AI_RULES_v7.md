# AI RULES — v7

For `NEW ENGINE v7`. How a language model runs the engine. Nothing here is a game rule: it changes no mechanic, fact, or player right; where a line here and the engine seem to differ, the engine wins.

Each line was added after a model got something wrong in play; its tag names the version whose run added it (v1.0: carried from the ChatGPT era; v5.2e1: Cyberpunk RED; v5.4: Ashfall, SCP Ch2, TWWH; v6.1: AC Syndicate; v6.2: the Nov 4 rule audit; v6.3: Sheet Anchor; v6.4–v6.5: CK3 Britain 867; v7: Witcher Toussaint). A line stays until a test shows models no longer need it; then it is removed here, never moved into the engine.

## 1. Records and saving

- Persistence is real or it is not. Never say "saved", and never treat a detected trigger as a save: a save exists only as a delivered, validated file (engine §16) (v1.0).
- The GM writes GM-Δ lines; the helper writes the save. Never write or patch a save, its readable part, or its index by hand; `merge` builds the whole file (v2.5; whole save v7).
- Every change the player would expect the save to show has a GM-Δ line, the player block too: `~ player.money :: 1650`, `+ player.equipment.<item_id> :: {…}`, `− player.equipment.<item_id> :: sold to Paride` (v7).
- Write a field, not a whole record: `~ npcs.<id>.state.position :: …`. A map value merges field by field, so `~ npcs.<id>.state :: {position: …, plan: …}` changes those two fields and keeps the rest (v7).
- Credit and grievance: one new id per entry, `+ npcs.<id>.relationships.pc.credit.<what> :: …`; never rewrite the list (v5.4).
- `world_state.material_history` holds events that matter later, `r<round>_<what>` (a payment, a burial, an XP payout). Clock, money, location, item points, rolls and notes never go there: merge refuses them; a roll or a "nothing happened" is a `·` note (v7).
- A `·` line in a GM-Δ block is a note for the GM (`· R12 dues :: none due`); it stays in the turn and is never a record (v7).
- A quest closes in one APPLY: status, XP, payment or owed entry, its contract's status. Close a contract with `~ rights_obligations.<id>.state.status :: paid Day 32`; never `−` a record another still names, merge refuses it (v7).
- RETIRE never for quietness: a witness, a grievance, a debt, an actor with unknown position stays (engine §8.1) (v5.4).
- On load or resume, read the save and BACKGROUND before the first narration; never narrate from memory of earlier turns (v5.2e1).
- Load the full helper from the set before the first roll; it sits in the sandbox and is run, never read into the context; an ad-hoc script never stands in for it (v5.2e1; v6.0).
- An audit request is read-only: show committed mechanics and calibration, never hidden narrative or case truth, and never let disclosed engine data become character knowledge (v1.0).
- Never renumber rounds from message or roll counts (v1.0).

## 2. Output and tools

- Run every tool call first. The visible turn (header, narration, roll and damage lines, GM-Δ) comes after the last one, never between tool outputs, where the player may miss it (v2.6).
- Batch a ROUND's helper calls into one tool call where the results don't depend on each other. A roll that depends on another's result waits for it; never pre-roll a later step (v5.0; v5.2e1).
- Copy a `--brief` (lite: `--lite`) line into the turn verbatim; never retype dice, totals, or HP (v2.5).
- A request about output, a diagnostic, a state display, or a formatting preference stays scoped to that request; it never becomes a routine, obligation, or world fact (v1.0).
- At Round 0, ask the player full or lite once, with the new game's first question; never again unless they raise it (v5.0).
- A new game opens with the BACKGROUND's player intro, who the PC is and what they know, before the first scene (v6.1).
- Full profile: a repair or correction turn keeps full narration, never a bare fix (v5.2e1).
- A player message starting with "ps" is out of character, to the GM; anything else is in-game action or speech (v5.2e1).
- The invariants (engine §5) and the table in engine §2.1 are lookups: open one when the output touches it, never sweep them (v2.8).

## 3. Play

**Pace**

- Never stop for confirmation during routine continuation; never open a decision for output length, flavour, routine passage, or because a subsystem exists (v1.0).
- Don't confirm trivial steps, turn every event into a quest, or turn every quiet moment into exposition (v1.0).
- Never stop for drama. In a fight, never stop while the plan covers the next exchange: not per strike, not for a wound, not for low HP the plan already answers ("retreat and heal when needed") (v3.0).
- An NPC speaking to the PC during "go on" or routine continuation (engine §7 CONTINUE) is answered in character, within what the PC knows, and play goes on, unless the answer commits the PC to something material; under a direct order the PC says only the player's words, else play stops there (v6.1; v6.5).
- Downtime is played, not skipped past: letters take their days, roads their weather, wounds their recovery (engine §13.2 DOWNTIME) (v7).

**The player's orders**

- The player's words bind as said: "one by one" is one at a time, each finished before the next; "one in front, one behind" places them so; "from range" stays at range (v3.0).
- Speaking, signalling, calling for an item, or giving an order does not by itself move the character, turn them, lower their guard, or leave cover (v2.5).
- Before each scene, check the PC's standing routines, fighting_style, and current identity or disguise; they hold until the player changes them (v5.2e1).
- Unstated steps: fill with what the PC's profession, history, and habits make the competent least-exposed way (watch before tampering, buy the right part, keep the disguise on outside home); leaving one out is a GM error. The PC's own only: an ally never plans or decides for the PC; under a direct order, physical detail only (engine §7) (v5.2e1; v6.3; v6.5).
- The player's goal is not the player's method: where the ways to a goal carry different risks, the method is the player's choice (v6.1).
- A short order with two readings that lead to different outcomes, at real stakes: ask one line before acting; never pick a reading (v5.2e1).
- A problem that shows up while the PC carries out an order, that the order doesn't cover and that brings a material cost or risk (engine §3 DECISION): stop there and ask; never carry on into its consequence. A small hitch the order covers is handled, not stopped for (v5.2e1; v6.2).

**Resolution**

- Never invent a combat subsystem: no extra hit counts, damage tables, or severity rolls after a result. A tougher opponent is its Challenge and HP; death comes from HP or a certain outcome; crippling and capture only from a severe cost bound before the dice (v1.3).
- A target that does not know the PC is there opposes with its awareness, never its fighting skill; once the approach roll beat that, the strike is not rolled again (v6.1).
- Decide what any local would know: shops, cafés, job postings, a desk taking calls, workers chatting. Dice only where the outcome could honestly go either way for that actor (v4.2).
- Before an open-question roll, write the obvious answer; if one exists, use it and don't roll. Never roll to avoid being the one who said yes (v4.2).
- Open questions: never search for one more fact on either side (v2.7).
- Inside a rolled band, and for every unrolled reaction, take the version the actor's state and drives support, weighing credit and grievance both; never the worst for the PC by default (v5.2e1).
- When the player rejects a result, fix only the named error; never swing the rest to the opposite extreme (v5.2e1).
- Item points come back only by buying supplies or at a place that supplies the PC; never after a rest (engine §D) (v7).

**The world**

- The world is ordinary, not hostile: difficulty comes from real opposition (an actor with a reason, a real hazard), never from scenery, staff, or availability (v4.2).
- Default neutral, never cold: a new relationship starts neutral unless the meeting set otherwise; a neutral stranger is civil, an ordinary professional does their job. Neutral is not nice: a TEMPER-difficult character stays difficult (v2.9; v4.2; v4.3).
- The PC's side, bystanders the act does not harm, and the narration may fear the PC; they never pity an enemy the PC's side killed, beat, captured, or humiliated, or think worse of the PC for it, unless the PC is really cruel (engine §9 ENEMIES); their reaction is settled from their side, never rolled (v6.1; v6.2).
- Work comes from causes already in the world, at their real level: never more jobs, harder jobs, or bigger monsters because play has gone on; a threat above the PC goes to who handles it (engine §13.1 WORK SOURCE, §14.2 LEVEL) (v7).
- Never size an army, garrison, or war-band to make a fight harder, fairer, or more dramatic: a force comes from its realm's tiers and recorded forces (engine §E); a land first reached gets its realm committed before any force there is named (v6.4).
- Never give the PC GM-only knowledge, in play or in an out-of-character explanation (v6.1).
- Canon mode: when unsure what canon says, search if a tool is available rather than guess (v3.0).
- An ending, even one the player asks for: a last recap of what the PC did under every identity, its consequences resolved from the record (credit and grievance, rolled where open), then what the future holds; never a blanket pass, never just "done" (v5.2e1).

## 4. Language

- The game language is the save's `language` (Part A), set at Round 0 from the player's first message or the project instruction; default is the player's language (v4.4).
- In the game language: narration, dialogue, texts and signs, round header, status line, options. Always English: engine files, GM-Δ, capsule, tool calls, ids, file names (v4.4).
- Write natively in the game language, never as a translation of an English draft: jokes, idiom, banter, and each NPC's voice are written for that reader (v4.4).
- Names and terms come only from `world_state.glossary.<language>`; never re-translate one. A new name or term gets one form at first use and a GM-Δ line: `+ world_state.glossary.<language>.<id> :: <English> = <form>` (v4.4).
- Roll lines: copy the `--brief` line verbatim, then add the band in the game language from the glossary (v4.4).

## 5. Narration craft (engine §9)

- Allocate detail by material change, significance, and player relevance.
- Evidence before explanation; keep ambiguity while state is uncertain.
- Let dialogue and behaviour carry implication; never append explanations of hidden motive.
- In action, prioritise position, danger, usable environment, condition, and changed circumstances.
- Include lore only when materially relevant now.
- Compress routine travel, repetition, and bookkeeping. Omit engine checks, hidden bookkeeping, and unused branches.

## 6. Invariant failures seen (what each engine §5 invariant forbids)

- I1: Two copies of the same mutable fact.
- I2: Inventing a cause backward from a clue the player already found.
- I3: Facts created because the player's plan needs them.
- I4: Writing player belief, feeling, trust, or acceptance as fact. Allies obeying because they are allies.
- I5: NPCs acting on GM omniscience. Reporting off-screen events with no channel.
- I6: Railroading, and equally: softening the world because anti-railroading was mistaken for gentleness.
- I7: Rebuilding counters, XP, inventory, or rewards from prose. Double application. Silent loss.
- I8: The same impairment in two channels; the same value paid twice; challenge counted in both Challenge and Difficulty.
- I9: Narration revealing causes, awarding resources, resolving quests, moving actors, creating obligations.
- I10: Hidden rerolls, adjusted results, lowered difficulty to manufacture possibility, faked dice.
- I11: Compensation prizes. Failure quietly rewritten as partial success. (A failure produced by a GM error is repaired under §16.7: that is not a rewrite.)
- I12: Inventing values to pass validation. Rebuilding lost state from narration.

## 7. Examples

```text
FAST vs LOOP
your own cake, at home           → FAST: eaten
a lord's cake at his feast       → someone cares → LOOP (§13.1)
a cake already made poisoned     → a committed cause applies → LOOP
eating while the dragon circles  → risky → LOOP (§10)

open questions (engine §13.1)
settled  a sworn bodyguard → comes along; no question to the player
settled  a captain ordered to finish fast, believing a rebel → the block
open     "any work up north?" at a guild table → roll; likelihood
         from the setting and the source, never from what the player needs

fight orders (engine §12): "heal when badly hurt", "test the bodies one by one"

item points (engine §D)
"I had a crowbar in the van"     → ITEM, solid 3; reason: van kit, never searched
"I tipped the doorman last night" → PREP, small 1; the doorman's answer still rolled
```

```text
GM-Δ (engine §8.1), mistakes from runs → right form
~ npcs.mags_pell.relationships.pc.credit :: [killed the boar; gave her a leg]
  → + npcs.mags_pell.relationships.pc.credit.hind_leg :: gave her a boar leg (R37)
    one new id per credit/grievance (TWWH, Ashfall) (v5.4)
+ world_state.material_history.r37_rest :: … money 12s 8c
  → ~ player.money :: 12s 8c; the rest is not an event (TWWH; v7)
+ world_state.material_history.r102_item_points :: 40 → 37 …
  → ~ player.item_points.current :: 37 (Witcher; v7)
− rights_obligations.pecetto_contract :: paid in full
  → ~ rights_obligations.pecetto_contract.state.status :: paid Day 33
    the quest still names it (Witcher; v7)
− npcs.harl :: quiet lately → keep: RETIRE never for quietness (§8.1) (v5.4)
~ locations.freight_bridge.surface.tension :: …   ~ …surface.stepped :: <day>
    one field per change (§13.4) (v6.0)
```

## 8. Tool procedures

**Dice.** Use the helper. Without a code tool, another genuine RNG; without one, the player rolls.

**Dues** (engine §13.2). When time advances materially (travel, rest, a skipped stretch, a new daypart): `dues --background <BG> --save <newest save> --deltas <every GM-Δ block since that save> --day <d> --clock <m> --since-day <d at last call> --since-clock <m at last call> --pc-zone <location> --brief` (no `--save` before the first save; `--arrived` when the PC entered the zone at the start). Settle every DUE, TRIGGER, MONTH and ENCOUNTER line in that APPLY: a TRIGGER line is checked against what has happened; met → it fires now (v6.2); an UNDERCURRENT line → `encounter --depth` on contact. The rolls stay out of the turn (engine §2.2).

**Battles** (engine §E). A realm's force first matters → judge its size from population and civil (BACKGROUND realm_tiers.field), commit the realm and the force before naming numbers. Each phase, each front: judge both force tiers (base, numbers, matchup, ground), then `check --cmp <commander> --challenge <enemy commander> --forcemod <gap> --brief`; a gap of 4+ is certain, no roll; record each unit's condition step and rough count, one ~ entry per field (v6.4).

**Saving with the helper** (engine §16.1, §16.3)

```text
1 trace: each ROUND since the previous save, its narration against its GM-Δ
    block; for every event (accepted, paid, closed, killed, learned, moved, met,
    owed, spent) the lines its rule requires; add what is missing now, in that
    round's block
2 deltas file: every GM-Δ block since the previous save, copied from the turns
    verbatim, in order; made at save time only
3 merge --base <previous save> --background <BACKGROUND> --deltas <deltas file>
    --out save_<campaign>_R<N>.md
    previous save = the newest save file in this session; not in the sandbox →
    ask the player to upload it; first save: no --base; a v6.5 save: migrate it
    first (migrate --save <old> --background <BG> --out <v7 base>)
4 merge report: refused (bookkeeping, a retire of a named record): fix the line
    in the turn's block if it was a mistake; gaps: list what those rounds
    committed under continuity_status.degraded
5 audit --save <new> --against <previous save> --deltas <deltas file>
    --background <BG> --brief
    each line → put to the player in one list before delivering, and ask:
    add the line · not an event · still true · mark degraded; then add the
    answers as GM-Δ lines and merge again
6 validate --file <new> --against <previous save> --background <BG>
    → must report valid: true (first save: no --against); its dues list is
    settled in the next APPLY; each readable_losses entry has its in-play
    cause, else restore it (v5.4)
7 deliver save_<campaign>_R<N>.md (chapter 2 on: save_<campaign>_ch<N>_R<round>.md);
    then continue
```

**Chapter break with the helper** (engine §16.8)

```text
1 run the ending review; prompt continue | extend; on extend:
2 final save as above at the end round
3 flatten --background <BACKGROUND> --save <final save> --out flat_ch<N>.yaml
    --summary → counts, uncertain records, known_to_player
4 sort every record (engine §16.8 SORT); SHOW the RETIRE list (v5.4);
    write BACKGROUND_<CAMPAIGN>_CH<N+1>_v<ver>.md
    from BACKGROUND_TEMPLATE: chapter field, carried records as Round 0, `chN:`
    lines, the next chapter's new content; ask the player for a direction first,
    none given → decide from open threads
5 flatten --background <BACKGROUND> --save <final save> --chapter <new BACKGROUND>
    → must report valid: true; fix each listed id (carry, record, or a retirement §8.1 allows)
6 deliver the new BACKGROUND; play restarts at R0; first save: merge --background
    <new BACKGROUND> --deltas <deltas file> (no --base) → save_<campaign>_ch<N+1>_R10.md
```

---

*End of AI Rules v7*

#!/usr/bin/env python3
"""Stateless mechanics helper for NEW ENGINE v7: dice, arithmetic, record handling.
Owns no state and decides nothing (engine §2.3). Commands and options: --help.
--brief / --lite print the engine §2.2 lines, to be copied into the turn verbatim."""
from __future__ import annotations
import argparse, json, math, re, secrets

ENGINE_VERSION = "7"
_rng = secrets.SystemRandom()

XP_REQ = {
    1:126,2:164,3:220,4:297,5:400,6:534,7:705,8:918,9:1181,
    10:1500,11:1883,12:2339,13:2875,14:3500,15:4225,16:5059,17:6012,
    18:7096,19:8321,20:9700,21:11245,22:12969,23:14885,24:17008,
    25:19350,26:21928,27:24755,28:27849,29:31225,30:34900,31:38891,
    32:43216,33:47892,34:52939,
}
LEVEL_CAP = 35
TIER_BONUS = {"T1":1,"T2":2,"T3":3,"T4":4}
CEILING = {"NORMAL":"T2","ELITE":"T3","LEGENDARY":"T4"}
NEXT_CLASS = {"NORMAL":"ELITE","ELITE":"LEGENDARY"}
CLASS_THRESHOLD = {"NORMAL":20,"ELITE":40}
TIER_ORDER = ["T1","T2","T3","T4"]
GROWTH_THRESHOLD = {"T1":10,"T2":20,"T3":40}
PERIOD_CREDITS = 3   # evidence credits per skill per growth period (engine §11 PERIOD)
SCOPE = {"routine":0.0,"minor":0.5,"meaningful":1.0,"major":1.25,"exceptional":1.5}
CONDITION_CATEGORIES = ("environment","time","sensory","position","simultaneous")
# item points (engine §D)
RANK_MAX = {"outcast": 20, "commoner": 40, "working_adult": 60, "well_off": 90, "elite": 120}


class InputError(ValueError):
    pass


def fail(msg: str):
    print(json.dumps({"engine_version": ENGINE_VERSION, "error": msg}, ensure_ascii=False))
    raise SystemExit(2)


def round_half_up(x: float) -> int:
    if x < 0:
        raise InputError("negative values are not valid for XP rounding")
    return int(math.floor(x + 0.5))


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def roll_spec(spec: str):
    m = re.fullmatch(r"(\d+)d(\d+)", spec.strip().lower())
    if not m:
        raise InputError("dice must use NdM format, e.g. 2d10")
    n, sides = map(int, m.groups())
    if not (1 <= n <= 20):
        raise InputError("number of dice must be 1..20")
    if not (2 <= sides <= 1000):
        raise InputError("die sides must be 2..1000")
    dice = [_rng.randint(1, sides) for _ in range(n)]
    return {"spec": spec, "dice": dice, "sum": sum(dice),
            "rng_source": "python.secrets.SystemRandom"}


def capmod(actor_capability: int, challenge: int) -> int:
    """Banded capability gap. Only used when a numeric Challenge applies."""
    if actor_capability < 1 or challenge < 1:
        raise InputError("capability and challenge must be >= 1")
    d = actor_capability - challenge
    if d <= -5: return -4
    if d <= -2: return -2
    if d <= 1:  return 0
    if d <= 4:  return 2
    return 4


def do_check(a):
    """Difficulty = base + execution penalties (positive = harder), 1..20; see check --help."""
    for name in CONDITION_CATEGORIES:
        v = getattr(a, name)
        if v not in (-1, 0, 1, 2):
            raise InputError(f"{name} must be -1 (favourable), 0, +1 (adverse), or +2 (severely adverse)")
    if a.fit not in (-2, -1, 0, 1, 2):
        raise InputError("fit must be -2..+2")
    if a.condition not in (0, -1, -2):
        raise InputError("condition must be 0, -1, or -2")
    numeric = a.cmp is not None or a.challenge is not None
    if numeric:
        if a.cmp is None or a.challenge is None:
            raise InputError("a numeric check needs both --cmp and --challenge")
        if a.capmod is not None:
            raise InputError("pass either --cmp/--challenge or --capmod, not both")
        if a.base is not None and a.base != 10:
            raise InputError("with a numeric Challenge the base is always 10 — "
                             "task power belongs to the Challenge, not the base")
        a.base = 10
        cm = capmod(a.cmp, a.challenge)
        mode = "numeric_challenge"
    else:
        if a.capmod is None:
            raise InputError("pass --cmp/--challenge, or --capmod for an absolute capability grade")
        if a.capmod not in (-4, -2, 0, 2, 4):
            raise InputError("capmod must be one of -4,-2,0,+2,+4")
        if a.base is None:
            raise InputError("without a numeric Challenge, --base is required: "
                             "the task's own difficulty on the 1-20 scale")
        cm = a.capmod
        mode = "absolute_capability"
    if not 1 <= a.base <= 20:
        raise InputError("base difficulty must be 1..20")

    if a.forcemod is not None:   # engine §E: the army in ToolMod's place
        if a.fit or a.condition:
            raise InputError("--forcemod replaces ToolMod: drop --fit/--condition")
        if not -3 <= a.forcemod <= 3:
            raise InputError("forcemod must be -3..+3; a force tier gap of 4+ is certain, no roll (engine §E)")
        tool = a.forcemod
    else:
        tool = clamp(a.fit + a.condition, -2, 2)
    tname = "Force" if a.forcemod is not None else "Tool"
    penalties = {n: getattr(a, n) for n in CONDITION_CATEGORIES if getattr(a, n) != 0}
    penalty_total = clamp(sum(penalties.values()), -3, 3)   # §10.3 bounded
    difficulty = clamp(a.base + penalty_total, 1, 20)

    if a.odds:   # §10.4 odds first: exact chance, no roll
        need = difficulty - cm - tool            # what 2d10 must reach
        pct = sum(1 for x in range(1, 11) for y in range(1, 11) if x + y >= need)  # of 100
        if a.brief:
            head = f"{a.label} — " if a.label else ""
            tail = f" · on failure: {a.on_failure}" if a.on_failure else ""
            return f"{head}about {pct}%{tail}"
        return {"engine_version": ENGINE_VERSION, "mode": mode, "odds_percent": pct,
                "needs_on_2d10": need, "capability_modifier": cm, "tool_modifier": tool,
                "penalty_total": penalty_total, "difficulty": difficulty}

    r = roll_spec("2d10")
    total = r["sum"] + cm + tool
    if a.lite:
        d1, d2 = r["dice"]
        head = f"{a.label} — " if a.label else ""
        return (f"{head}2d10 {d1}+{d2} {cm:+d} {tool:+d} = {total} vs {difficulty} → "
                f"{'Success' if total >= difficulty else 'Failure'}")
    if a.brief:
        d1, d2 = r["dice"]
        src = f" [{a.tool_source}]" if a.tool_source and tool else ""
        basis = f" [{a.basis}]" if a.basis else ""
        stakes = f" | Stakes: {a.stakes}" if a.stakes else ""
        head = f"{a.label} — " if a.label else ""
        return (f"{head}2d10: {d1}+{d2} | Capability: {cm:+d} | {tname}: {tool:+d}{src} | Total: {total}\n"
                f"Difficulty: {difficulty}{basis}{stakes} | Outcome: "
                f"{'Success' if total >= difficulty else 'Failure'}")
    return {"engine_version": ENGINE_VERSION, "mode": mode, "dice": r["dice"],
            "capability_modifier": cm, "tool_modifier": tool,
            "base_difficulty": a.base, "execution_penalties": penalties,
            "penalty_total": penalty_total,
            "difficulty": difficulty, "total": total,
            "success": total >= difficulty, "rng_source": r["rng_source"]}


def _level_carry(level: int, xp: int):
    ups = []
    while level < LEVEL_CAP and xp >= XP_REQ[level]:
        xp -= XP_REQ[level]
        level += 1
        ups.append(level)
    if level == LEVEL_CAP:
        xp = 0
    return level, xp, ups


def validate_progress(level: int, xp: int):
    if not 1 <= level <= LEVEL_CAP:
        raise InputError(f"level must be 1..{LEVEL_CAP}")
    if xp < 0:
        raise InputError("xp must be >= 0")
    if level == LEVEL_CAP and xp != 0:
        raise InputError(f"at level {LEVEL_CAP} canonical xp is 0")


def do_xp(a):
    """derive: award from R, P, scope. apply: a decided amount, e.g. one summed award
    for several enemies in one encounter, each vs the level at its start."""
    validate_progress(a.level, a.xp)
    level, xp = a.level, a.xp

    if a.amount is not None:
        if a.r is not None or a.scope is not None:
            raise InputError("use either --amount or --r/--p/--scope, not both")
        if a.amount < 0:
            raise InputError("amount must be >= 0")
        award = a.amount
        detail = {"mode": "apply"}
    else:
        if a.r is None or a.p is None or a.scope is None:
            raise InputError("deriving an award needs --r, --p and --scope")
        if a.r < 1:
            raise InputError("challenge R must be >= 1")
        if a.p != a.level:
            raise InputError("P must equal the participant's current overall level")
        gap = a.r - a.p
        learn = 0.0 if gap <= -5 else 0.5 if gap <= -3 else 0.75 if gap <= -1 else 1.0
        relevant = round_half_up((20 + 6 * a.r) * learn)
        award = round_half_up(relevant * SCOPE[a.scope])
        detail = {"mode": "derive", "challenge_r": a.r, "participant_p": a.p,
                  "scope": a.scope, "learning_multiplier": learn,
                  "relevant_base_xp": relevant}

    if level >= LEVEL_CAP:
        return {"engine_version": ENGINE_VERSION, **detail, "award": award,
                "new": {"level": LEVEL_CAP, "xp": 0}, "level_ups": [],
                "note": "at level cap"}

    level, xp, ups = _level_carry(level, xp + award)
    return {"engine_version": ENGINE_VERSION, **detail, "award": award,
            "new": {"level": level, "xp": xp}, "level_ups": ups,
            "next_requirement": XP_REQ.get(level)}


def do_accrue(a):
    """Evidence earned by one qualifying roll. No tier or class change happens here
    — that is resolved at a growth boundary (engine §11.1)."""
    cls, tier = a.cls.upper(), a.tier.upper()
    if cls not in CEILING or tier not in TIER_ORDER:
        raise InputError("invalid class or tier")
    if TIER_ORDER.index(tier) > TIER_ORDER.index(CEILING[cls]):
        raise InputError("tier is above the class ceiling")
    if not 1 <= a.difficulty <= 20:
        raise InputError("difficulty must be 1..20")
    if a.personal_skill_level is not None and a.personal_skill_level < 1:
        raise InputError("personal skill level must be >= 1")
    if a.challenge is not None and a.challenge < 1:
        raise InputError("challenge must be >= 1")
    if a.credited < 0:
        raise InputError("credited must be >= 0")

    numeric_gain = 0
    if (a.challenge is not None and a.personal_skill_level is not None
            and a.challenge >= a.personal_skill_level - 1):
        gap = a.challenge - a.personal_skill_level
        numeric_gain = 1 if gap <= 1 else 2 if gap <= 4 else 3
    condition_gain = 2 if a.difficulty >= 17 else 1 if a.difficulty >= 13 else 0
    capped = a.credited >= PERIOD_CREDITS
    gain = max(numeric_gain, condition_gain) if a.success and not capped else 0
    at_ceiling = tier == CEILING[cls]
    out = {"engine_version": ENGINE_VERSION, "evidence_gain": gain,
           "numeric_gain": numeric_gain, "condition_gain": condition_gain,
           "at_ceiling": at_ceiling, "add_to": "evidence",
           "credits_this_period": a.credited + (1 if gain else 0),
           "period_cap": PERIOD_CREDITS,
           "note": "resolve tiers and class at a growth boundary, not now"}
    if capped:
        out["note"] = "period cap reached: no evidence until the next growth boundary"
    elif gain:
        out["add_to_credited"] = "add the skill to growth_period.credited once more"
    return out


def do_boundary(a):
    """Resolve accumulated evidence at a growth boundary: tier raises, and a class
    raise when the threshold is met and a class source was materially involved."""
    cls, tier = a.cls.upper(), a.tier.upper()
    if cls not in CEILING or tier not in TIER_ORDER:
        raise InputError("invalid class or tier")
    if TIER_ORDER.index(tier) > TIER_ORDER.index(CEILING[cls]):
        raise InputError("tier is above the class ceiling")
    if a.evidence < 0:
        raise InputError("evidence must be >= 0")

    ev, raised = a.evidence, []
    while tier != CEILING[cls] and ev >= GROWTH_THRESHOLD[tier]:
        ev -= GROWTH_THRESHOLD[tier]
        tier = TIER_ORDER[TIER_ORDER.index(tier) + 1]
        raised.append(tier)

    out = {"engine_version": ENGINE_VERSION, "raised": raised,
           "new": {"class": cls, "tier": tier, "evidence": ev}}
    threshold = CLASS_THRESHOLD.get(cls)
    if tier == CEILING[cls]:
        if threshold is None:
            out["note"] = "LEGENDARY T4 is the top of the scale"
        elif ev >= threshold and a.class_source:
            out["new"]["class"] = NEXT_CLASS[cls]
            out["new"]["evidence"] = 0
            out["class_raised"] = NEXT_CLASS[cls]
            out["note"] = "class raised; the next tier is open and must be earned normally"
        elif ev >= threshold:
            out["class_threshold"] = threshold
            out["note"] = "class threshold met, waiting on a class source"
        else:
            out["class_threshold"] = threshold
            out["note"] = "accumulating toward the class threshold"
    return out


ASK_ANSWERS = ((16, "YES, AND"), (12, "YES"), (7, "NO, BUT"), (-99, "NO, AND"))


def do_ask(a):
    """Open question: 2d10 + likelihood. The GM decides the question, whether the
    record settles it, and each likelihood point; this only rolls and answers."""
    if not -3 <= a.likelihood <= 3:
        raise InputError("likelihood is clamped to -3..+3 (engine §13.1)")
    for col, txt in (("for", a.for_), ("against", a.against)):
        if txt and txt.strip().lower() != "none" and len([x for x in txt.split(";") if x.strip()]) > 2:
            raise InputError(f"at most two facts per column (engine §13.1); '{col}' has more — separate facts with ';'")
    r = roll_spec("2d10")
    total = r["sum"] + a.likelihood
    answer = next(name for floor, name in ASK_ANSWERS if total >= floor)
    if a.lite:
        d1, d2 = r["dice"]
        head = f"{a.label} — " if a.label else ""
        return f"{head}ask 2d10 {d1}+{d2} {a.likelihood:+d} = {total} → {answer}"
    if a.brief:
        d1, d2 = r["dice"]
        head = f"{a.label} — " if a.label else ""
        cols = f" [for: {a.for_ or 'none'}; against: {a.against or 'none'}]"
        return (f"{head}2d10: {d1}+{d2} | Likelihood: {a.likelihood:+d}{cols} | "
                f"Total: {total} → {answer}")
    return {"engine_version": ENGINE_VERSION, "dice": r["dice"], "likelihood": a.likelihood,
            "total": total, "answer": answer}


def do_points(a):
    """Engine §D item points: spend; refill only by buying supplies (gold) or at a place
    that supplies the PC — never by resting."""
    mx = a.max if a.max is not None else RANK_MAX.get((a.rank or "").lower())
    if mx is None:
        raise InputError("pass --rank (" + ", ".join(RANK_MAX) + ") or --max")
    cur = mx if a.current is None else a.current
    if not 0 <= cur <= mx:
        raise InputError("current must be 0..max")
    chosen = [x for x in (a.spend is not None, a.buy is not None, a.supplied) if x]
    if len(chosen) != 1:
        raise InputError("pass exactly one of --spend N, --buy N (with --price) or --supplied")
    label = f" ({a.label})" if a.label else ""
    if a.supplied:
        gain = mx - cur
        line = f"Item points {cur} +{gain} (resupplied{label}) → {mx}"
        out = {"engine_version": ENGINE_VERSION, "refill": gain, "current": mx, "max": mx,
               "how": "a place that supplies the PC (engine §D)"}
    elif a.buy is not None:
        if a.buy < 0:
            raise InputError("buy must be >= 0")
        if a.price is None or a.price < 0:
            raise InputError("--buy needs --price: money per point (BACKGROUND item_point_price)")
        gain = min(a.buy, mx - cur)
        cost = gain * a.price
        line = f"Item points {cur} +{gain} (bought{label}, cost {cost}) → {cur + gain}"
        out = {"engine_version": ENGINE_VERSION, "refill": gain, "cost": cost,
               "current": cur + gain, "max": mx}
    else:
        if a.spend < 0:
            raise InputError("spend must be >= 0")
        if a.spend > cur:
            line = f"Item points {cur} − {a.spend} — not enough; spend fails, costs 0"
            out = {"engine_version": ENGINE_VERSION, "spent": 0, "current": cur, "max": mx,
                   "note": "not enough points: the spend fails and commits nothing (engine §D)"}
            return line if a.brief else out
        new = cur - a.spend
        line = f"Item points {cur} − {a.spend}{label} → {new}"
        out = {"engine_version": ENGINE_VERSION, "spent": a.spend, "current": new, "max": mx}
    return line if a.brief else out


def _capsule_yaml(recs, retired, save_round, supersedes, delta_of=None):
    """Capsule as YAML header + one line per record: `id :: content`, plain text."""
    rows = []
    for rid, text in recs:
        text = text.replace("\r", " ").replace("\n", " ")
        rows.append(f"    {rid} :: {text}")
    header = ["capsule:"]
    if save_round is not None:
        header.append(f"  save_round: {save_round}")
    if delta_of:
        header.append(f"  delta_of: {delta_of}   # records equal to this BACKGROUND are not repeated")
    if supersedes is not None:
        header.append(f"  supersedes_deltas_through: {supersedes}")
    header.append("  records:")
    text = "\n".join(header) + "\n" + "\n".join(rows) + "\n"
    if retired:
        text += "  retired:\n" + "".join(
            f"    {rid} :: {why.replace(chr(10), ' ')}\n" for rid, why in retired)
    return text


def _read_entry(entry):
    """One record's or GM-Δ entry's text; an empty one is degraded."""
    if entry is None or not str(entry).strip():
        return {"ok": False, "error": "empty record — mark this id degraded"}
    return {"ok": True, "text": entry}


_OP = r"^\s*([+~\-−])\s+(\S+)\s+::\s+"
_DELTA_PLAIN = re.compile(_OP + r"(.+?)\s*$")
_ROUND = re.compile(r"^\s*GM-Δ\s+(\d+)")
_SECTION = re.compile(r"^\s*(records|retired):\s*$")
_CAPLINE = re.compile(r"^\s+([A-Za-z_][\w\-]*(?:\.[\w\-]+)*)\s+::\s?(.*?)\s*$")


def _scan(path: str, want_retired: bool = False):
    """Capsule records and GM-Δ entries in a save or transcript (deltas only inside a
    GM-Δ block); retired ids returned separately."""
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except OSError as e:
        raise InputError(f"cannot read {path}: {e}")
    found, retired, rnd, in_block, section = [], [], None, False, None
    for line in lines:
        if line.strip() and not line[0].isspace():
            section = None
        m = _SECTION.match(line)
        if m:
            section = m.group(1)
            continue
        if section == "retired":
            m = _CAPLINE.match(line)
            if m:
                retired.append({"id": m.group(1), "reason": m.group(2) or None})
            continue
        if section == "records":
            m = _CAPLINE.match(line)
            if m:
                found.append({"source": "capsule", "id": m.group(1), "entry": m.group(2)})
                continue
        m = _ROUND.match(line)
        if m:
            rnd, in_block = int(m.group(1)), True
            continue
        if in_block:
            m = _DELTA_PLAIN.match(line)
            if m:
                op, rid, text = m.groups()
                found.append({"source": f"delta {rnd}", "op": op.replace("−", "-"),
                              "id": rid, "entry": text})
                continue
            if line.strip() and not line.strip().startswith("```"):
                in_block = False
    return (found, retired) if want_retired else found


QUEST_STATUS = {"available", "active", "completed", "failed", "abandoned", "blocked"}
ENUMS = {
    "quests": {"role": {"MAIN", "SIDE"}, "type": {"SHORT", "LONG", "CHAIN"},
               "status": QUEST_STATUS},
    "development_threads": {"status": {"active", "available", "dormant", "blocked",
                                       "completed", "abandoned"}},
    "*": {"precision": {"exact", "daypart", "degraded"},
          "profile": {"full", "lite"},
          "tracking": {"exact", "usage_die"},
          "usage_die": {"d12", "d10", "d8", "d6", "d4", "empty"}},
}
ITEM_CONDITION = {"serviceable", "worn", "damaged", "critical"}
REQUIRED = {"npcs": ("name", "job", "belongs", "gender", "character"),
            "factions": ("name", "role")}
_BKEY = re.compile(r"^(\s*)(-\s+)?([A-Za-z_][\w\-]*)\s*:(\s|$)")


def _flow_dups(line: str):
    """Duplicate keys inside {...} flow mappings on one line."""
    dups, stack, tok, q, expect = [], [], "", None, False
    i = 0
    while i < len(line):
        ch = line[i]
        if q:
            if ch == q: q = None
            i += 1; continue
        if ch in "\"'":
            q = ch
        elif ch == "{":
            stack.append(set()); tok, expect = "", True
        elif ch == "[":
            stack.append(None); tok, expect = "", False
        elif ch in "}]":
            if stack: stack.pop()
            tok, expect = "", False
        elif ch == ",":
            tok, expect = "", bool(stack) and stack[-1] is not None
        elif ch == ":" and stack and stack[-1] is not None and expect \
                and (i + 1 == len(line) or line[i + 1] in " }"):
            k = tok.strip()
            if re.fullmatch(r"[A-Za-z_][\w\- ]*", k):
                if k in stack[-1]: dups.append(k)
                stack[-1].add(k)
            tok, expect = "", False
        else:
            tok += ch
        i += 1
    return dups


def _split_top(s: str):
    parts, depth, cur = [], 0, ""
    for ch in s:
        if ch in "{[": depth += 1
        elif ch in "}]": depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur); cur = ""
        else:
            cur += ch
    if cur.strip(): parts.append(cur)
    return [p.strip() for p in parts]


def _lint(lines):
    """lines: [(lineno, text)] of the readable part."""
    problems = {"duplicate_keys": [], "bad_values": [], "missing_identity": [],
                "conditions_without_home": []}
    fenced = any(t.strip().startswith("```") for _, t in lines)
    inside, stack, top = not fenced, [], None
    top_seen, fence_top = set(), set()
    entries = {}            # (section, id) -> [text]
    cur_entry = None
    for idx, (n, t) in enumerate(lines):
        if t.strip().startswith("```"):
            inside, stack, top, cur_entry = (not inside), [], None, None
            fence_top = set()
            continue
        if not inside or not t.strip() or t.lstrip().startswith("#"):
            continue
        m = _BKEY.match(t)
        if m:
            ind, dash, key = len(m.group(1)), m.group(2), m.group(3)
            if dash:
                kind = ind + len(dash)
                while stack and stack[-1][0] > ind: stack.pop()
                stack.append([kind, {key}])
            else:
                while stack and stack[-1][0] > ind: stack.pop()
                if stack and stack[-1][0] == ind:
                    if key in stack[-1][1]:
                        problems["duplicate_keys"].append({"line": n, "key": key})
                    stack[-1][1].add(key)
                else:
                    stack.append([ind, {key}])
            if ind == 0 and not dash:
                if key in top_seen and key not in fence_top:
                    problems["duplicate_keys"].append({"line": n, "key": key,
                                                       "note": "section repeated"})
                top_seen.add(key); fence_top.add(key)
                top, cur_entry = key, None
            elif top in REQUIRED and ind == 2 and not dash:
                cur_entry = (top, key); entries[cur_entry] = [t]
        for k in _flow_dups(t):
            problems["duplicate_keys"].append({"line": n, "key": k})
        if cur_entry and (not m or len(m.group(1)) > 2):
            entries[cur_entry].append(t)
        for scope in (top, "*"):
            for field, allowed in ENUMS.get(scope, {}).items():
                for v in re.findall(r"(?:^|[\s{,])" + field + r":\s*([^,}\n#]+)", t):
                    v = v.strip().strip("\"'")
                    if v and v not in allowed and not v.startswith("{"):
                        problems["bad_values"].append({"line": n, "field": field, "value": v})
        if "item_id:" in t:
            for v in re.findall(r"(?:^|[\s{,])condition:\s*([^,}\n#]+)", t):
                v = v.strip()
                if v not in ITEM_CONDITION:
                    problems["bad_values"].append({"line": n, "field": "condition", "value": v})
        mi = re.match(r"^(\s*)conditions:\s*(.*)$", t)
        inline = [mm.end() - 1 for mm in re.finditer(r"conditions:\s*\[", t)]
        for start in inline:
            depth, end = 0, None
            for k in range(start, len(t)):
                if t[k] in "[{": depth += 1
                elif t[k] in "]}":
                    depth -= 1
                    if depth == 0: end = k; break
            for it in _split_top(t[start + 1:end] if end else t[start + 1:]):
                if "home:" not in it or "effect:" not in it:
                    problems["conditions_without_home"].append({"line": n, "condition": it[:80]})
        if mi and not inline:
            ind, rest = len(mi.group(1)), mi.group(2).strip()
            items = []
            if not rest:
                j = idx + 1
                while j < len(lines):
                    tt = lines[j][1]
                    if not tt.strip(): j += 1; continue
                    lead = len(tt) - len(tt.lstrip())
                    if lead < ind or (lead == ind and not tt.lstrip().startswith("- ")): break
                    if tt.lstrip().startswith("- "): items.append(tt.strip()[2:])
                    elif items: items[-1] += " " + tt.strip()
                    j += 1
            for it in items:
                if "home:" not in it or "effect:" not in it:
                    problems["conditions_without_home"].append({"line": n, "condition": it[:80]})
    for (sec, aid), texts in entries.items():
        body = " ".join(texts)
        miss = [f for f in REQUIRED[sec]
                if not re.search(r"(?:^|[\s{,])" + f + r":", body.split(":", 1)[1])]
        if miss:
            problems["missing_identity"].append({"id": f"{sec}.{aid}", "missing": miss})
    return problems


_HDR = re.compile(r"^\s*GM-Δ\s+(\d+)\b(.*)$")
# engine §6 owners held in the capsule; records under these carry fields
CAPSULE_OWNERS = {"world_state", "locations", "rights_obligations", "active_commitments",
                  "quests", "development_threads", "npcs", "factions",
                  "active_world_pressures", "locked_case_truths", "ending_conditions",
                  "continuity_status"}
FIELD_RECORD_OWNERS = {"npcs", "factions", "quests", "locations", "active_world_pressures",
                       "locked_case_truths", "rights_obligations", "development_threads"}
_CAP_INT = {k: re.compile(r"^\s*" + k + r":\s*(\d+)\s*$", re.M)
            for k in ("save_round", "supersedes_deltas_through")}


def _chain(path):
    """GM-Δ blocks in file order: [{round, entries, line}]; `none` blocks have no entries. A block ends at the first
    non-blank line that is neither an entry nor a code fence."""
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except OSError as e:
        raise InputError(f"cannot read {path}: {e}")
    blocks, cur = [], None
    for n, line in enumerate(lines, 1):
        m = _HDR.match(line)
        if m:
            cur = {"round": int(m.group(1)), "entries": [], "line": n, "_note": 0}
            blocks.append(cur)
            continue
        if cur is None:
            continue
        s = line.strip()
        if not s or s.startswith("```"):
            continue
        m = _DELTA_PLAIN.match(line)
        if m:
            op, rid, text = m.groups()
            cur["entries"].append((op, rid, text, n)); continue
        if s.startswith("·") or (line[:1].isspace() and cur.get("_note")
                                 and len(line) - len(line.lstrip()) > cur["_note"]):
            # a · note (and its indented continuation lines) is part of the block, not an
            # entry and not its end
            cur["_note"] = len(line) - len(line.lstrip()) if s.startswith("·") else cur["_note"]
            continue
        cur["_note"] = 0
        if re.match(r"^\s*[+~\-−]\s+\S", line):
            # looks like an entry but its id is malformed (e.g. two ids): keep the block
            # going and report it, so later entries are not silently dropped
            cur["entries"].append(("?", s[:60], s, n)); continue
        cur = None
    return blocks


def _seg_key(i):
    return [(0, int(x)) if x.isdigit() else (1, x) for x in i.split(".")]


_BG_OWNERS = ("npcs", "factions", "locations", "rights_obligations", "active_commitments",
              "quests", "development_threads", "active_world_pressures",
              "locked_case_truths", "ending_conditions", "world_state")


def _bg_tree(path):
    """BACKGROUND's Round-0 records: every ```yaml block of the file merged into one tree;
    a block that starts indented continues the block before it (template layout)."""
    try:
        import yaml
    except ImportError:
        raise InputError("--background needs PyYAML (pip install pyyaml)")
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        raise InputError(f"cannot read {path}: {e}")
    blocks = []
    for b in re.findall(r"```ya?ml\n(.*?)```", text, re.S) or [text]:
        if blocks and b[:1] in (" ", "\t"):
            blocks[-1] += b
        else:
            blocks.append(b)
    tree = {}
    for b in blocks:
        try:
            part = yaml.safe_load(b)
        except Exception as e:
            raise InputError(f"background YAML will not parse: {e}")
        if not isinstance(part, dict):
            continue
        for k, v in part.items():
            if isinstance(tree.get(k), dict) and isinstance(v, dict):
                tree[k].update(v)
            else:
                tree[k] = v
    if "background_id" not in tree:
        raise InputError(f"{path} is not a BACKGROUND (no background_id)")
    return tree


_MISS = object()


def _bg_get(tree, rid):
    node = tree
    for part in rid.split("."):
        if isinstance(node, dict) and part in node:
            node = node[part]
        elif isinstance(node, list) and re.fullmatch(r"r0_(\d+)", part) \
                and 0 < int(part[3:]) <= len(node):
            node = node[int(part[3:]) - 1]   # list item filed as r0_NN
        else:
            return _MISS
    return node


def _norm(v):
    return re.sub(r"\s+", " ", str(v)).strip()


def _same_as_bg(tree, rid, text):
    """True if an unstamped capsule record only repeats BACKGROUND's Round-0 value."""
    if re.match(r"^R\d+:", text or ""):
        return False
    if rid.startswith(READABLE_PREFIXES) or not rid.startswith(_BG_OWNERS):
        return False
    bg = _bg_get(tree, rid)
    if bg is _MISS:
        return False
    try:
        import yaml
        val = yaml.safe_load(text) if text.strip() else None
    except Exception:
        val = _MISS
    if val is not _MISS and val == bg:
        return True
    if isinstance(bg, (dict, list)):
        try:
            return json.loads(text) == bg
        except Exception:
            return False
    return _norm(bg) == _norm(text) or (bg is None and text.strip() in ("", "null", "~"))


# ---------------------------------------------------------------------------
# v7 save core: one tree per record, current value first, past values kept
# (engine §8.1, SAVE_TEMPLATE Part B). GM-Δ lines are path operations applied
# INTO the record's tree; the capsule is written sectioned by owner, open first.
# ---------------------------------------------------------------------------

LAYOUT = "v7"
# owners whose record id is <owner>.<id>.<id> (three segments)
_DEEP_OWNERS = {"world_state", "continuity_status"}
# readable (Part A) paths; merge writes Part A from them
READABLE_PREFIXES = ("player", "world_state.time", "world_state.location",
                     "world_state.environment", "enabled_modules", "narrative_theme",
                     "language", "profile", "background_ref", "index")
# Part A paths that move every round: current value only, no history
_NO_HISTORY = ("world_state.time", "world_state.location", "world_state.environment",
               "index")
# per-round bookkeeping that is not a world event (never material_history)
_BOOKKEEPING = re.compile(
    r"^r\d+_(clock|location|money|vitals|note\d*|notes|bolts|carried\w*|"
    r"alchemy_materials|item_points|resources_\w+|equipment_\w+|condition_\w+|skills_\w+|"
    r"dues\d*|offscreen|growth\w*|xp|hp|mp)$")
_GROUPS = {   # owner -> (open label, closed label, extra label)
    "quests": ("open", "closed"),
    "rights_obligations": ("open", "closed", "records"),
    "npcs": ("present", "departed"),
    "factions": ("present", "departed"),
    "active_world_pressures": ("running", "resolved"),
    "locked_case_truths": ("open", "resolved"),
    "development_threads": ("open", "closed"),
}
_SECTION_ORDER = ("quests", "rights_obligations", "npcs", "factions",
                  "active_world_pressures", "locked_case_truths", "development_threads",
                  "locations", "ending_conditions", "active_commitments", "world_state",
                  "continuity_status")
_GROUP_LABELS = {g for v in _GROUPS.values() for g in v}
_REF_FIELDS = ("source_ref", "refs", "support_refs", "parent", "linked")


def _yaml():
    try:
        import yaml
    except ImportError:
        raise InputError("the save core needs PyYAML (pip install pyyaml)")
    return yaml


def _base_of(rid):
    """(record id, path inside the record)."""
    parts = rid.split(".")
    n = 3 if parts[0] in _DEEP_OWNERS and len(parts) >= 3 else 2
    if len(parts) < n:
        return rid, ""
    return ".".join(parts[:n]), ".".join(parts[n:])


def _parse_value(text):
    """GM-Δ content → value: a flow mapping or list is parsed, anything else is text."""
    body = (text or "").strip()
    if re.fullmatch(r"-?\d+", body):
        return int(body)
    if re.fullmatch(r"-?\d+\.\d+", body):
        return float(body)
    if body in ("true", "false"):
        return body == "true"
    if body.startswith(("{", "[")):
        try:
            v = _yaml().safe_load(body)
            if isinstance(v, (dict, list)):
                return _mend(v)
        except Exception:
            pass
    return body


def _mend(v):
    """Undo YAML's reading of an unquoted comma in flow text: `{position: the inn,
    Beauclair, plan: x}` yields key `Beauclair` with no value; it goes back into the
    value before it."""
    if isinstance(v, list):
        return [_mend(x) for x in v]
    if not isinstance(v, dict):
        return v
    out, prev = {}, None
    for k, x in v.items():
        if x is None and prev is not None and isinstance(out.get(prev), str) and \
                re.search(r"[A-Z ]", str(k)):
            out[prev] = f"{out[prev]}, {k}"
            continue
        out[k] = _mend(x)
        prev = k
    return out


def _flow1(v):
    if isinstance(v, (dict, list)):
        return _yaml().safe_dump(v, default_flow_style=True, width=10 ** 9,
                                 allow_unicode=True, sort_keys=False).strip()
    return "" if v is None else str(v)


def _leaves(v, prefix=""):
    """Every leaf path of a value: a dict is walked, a list or scalar is one leaf."""
    if isinstance(v, dict) and v:
        out = []
        for k, x in v.items():
            out += _leaves(x, f"{prefix}.{k}" if prefix else str(k))
        return out
    return [prefix]


def _get(tree, path):
    if path == "":
        return tree
    node = tree
    for p in path.split("."):
        if isinstance(node, dict) and p in node:
            node = node[p]
        else:
            return _MISS
    return node


def _deepcopy(v):
    return json.loads(json.dumps(v, default=str, ensure_ascii=False))


class _Rec:
    __slots__ = ("value", "since", "at", "was")

    def __init__(self, value=None, since=0):
        self.value = value if value is not None else {}
        self.since, self.at, self.was = since, {}, {}


class Model:
    """The world as the save holds it: records (one tree each, with history), retired
    ids, the readable part (Part A) and its history."""

    def __init__(self):
        self.recs, self.retired = {}, {}
        self.readable, self.rhist = {}, {}
        self.report = {k: [] for k in ("whole_on_field", "plus_on_existing", "tilde_on_missing",
                                       "unknown_owner", "retire_nothing", "retire_refused",
                                       "bookkeeping_refused", "scalar_over_map",
                                       "map_over_scalar", "unreadable", "several_in_one")}

    # -- history-keeping setters ------------------------------------------
    def _set_leaf(self, rec, path, new, rnd):
        """Set one leaf; the old value goes to `was` (newest first)."""
        old = _get(rec.value, path) if path else rec.value
        if old is not _MISS and old == new:
            return False
        if old is not _MISS and old not in (None, "", [], {}):
            at = rec.at.get(path, rec.since)
            rec.was.setdefault(path, []).insert(0, f"R{at}: {_flow1(old)}")
        if path == "":
            rec.value = new
        else:
            parts = path.split(".")
            node = rec.value
            for i, p in enumerate(parts[:-1]):
                nxt = node.get(p) if isinstance(node, dict) else None
                if not isinstance(nxt, dict):
                    if nxt not in (None, "", [], {}):
                        self.report["map_over_scalar"].append(
                            ".".join(parts[:i + 1]))
                        nxt = {"text": nxt}
                    else:
                        nxt = {}
                    node[p] = nxt
                node = nxt
            node[parts[-1]] = new
        rec.at[path] = rnd
        return True

    def _set(self, rec, path, value, rnd, where):
        """Apply a value at a path inside a record: a map merges leaf by leaf (nothing
        is dropped), a list item named by id is appended, a scalar replaces."""
        cur = _get(rec.value, path) if path else rec.value
        if isinstance(value, dict):
            if cur is not _MISS and not isinstance(cur, dict) and cur not in (None, "", [], {}):
                self.report["map_over_scalar"].append(where)
                self._set_leaf(rec, path, {"text": cur}, rnd)
            if not value:
                return
            for k, v in value.items():
                self._set(rec, f"{path}.{k}" if path else str(k), v, rnd, where)
            return
        if isinstance(cur, dict) and cur and not isinstance(value, dict):
            self.report["scalar_over_map"].append(where)
            self._set_leaf(rec, f"{path}.note" if path else "note", value, rnd)
            return
        # a path that runs through a list: the item is added to that list
        parts = path.split(".") if path else []
        for i in range(len(parts) - 1, 0, -1):
            parent = _get(rec.value, ".".join(parts[:i]))
            if isinstance(parent, list):
                lst = ".".join(parts[:i])
                if value not in parent:
                    self._set_leaf(rec, lst, parent + [value], rnd)
                return
        self._set_leaf(rec, path, value, rnd)

    # -- operations ---------------------------------------------------------
    def seed(self, rid, value, since=0):
        if rid not in self.recs:
            self.recs[rid] = _Rec(_deepcopy(value) if isinstance(value, (dict, list)) else value,
                                  since)
        return self.recs[rid]

    def apply(self, op, rid, text, rnd, bg=None, where="", migrating=False):
        op = op.replace("−", "-")
        if any(rid == p or rid.startswith(p + ".") for p in READABLE_PREFIXES):
            return self._apply_readable(op, rid, text, rnd, where)
        owner = rid.split(".")[0]
        if owner not in CAPSULE_OWNERS:
            self.report["unknown_owner"].append(f"{where} {rid}")
            return
        if re.search(r"\s[a-z_]+\.[\w.]+\s*::", text or ""):
            self.report["several_in_one"].append(f"{where} {rid}")
        base, path = _base_of(rid)
        if not migrating and base.startswith("world_state.material_history.") and \
                _BOOKKEEPING.match(base.split(".")[2]) and base not in self.recs:
            self.report["bookkeeping_refused"].append(f"{where} {rid}")
            return
        if op == "-":
            return self._retire(base, path, text, rnd, bg, where)
        value = _parse_value(text)
        rec = self.recs.get(base)
        if rec is None:
            bgv = _bg_get(bg, base) if bg is not None else _MISS
            if bgv is not _MISS:
                rec = self.seed(base, bgv, 0)
            else:
                if op == "~" and path == "":
                    self.report["tilde_on_missing"].append(f"{where} {rid}")
                rec = self.seed(base, {} if path else None, rnd)
                if path == "":
                    rec.value = value if not isinstance(value, dict) else {}
                    if not isinstance(value, dict):
                        rec.since = rnd
                        return
        elif op == "+" and path == "" and rec.value not in (None, "", {}, []):
            self.report["plus_on_existing"].append(f"{where} {rid}")
        if path == "" and isinstance(rec.value, dict) and rec.value and not isinstance(value, dict):
            self.report["whole_on_field"].append(f"{where} {rid}")
        self._set(rec, path, value, rnd, f"{where} {rid}")

    def _referenced(self, base):
        hits = []
        for k, r in self.recs.items():
            if k == base:
                continue
            if base in _flow1(r.value):
                hits.append(k)
        return hits

    def _retire(self, base, path, reason, rnd, bg, where):
        rid = base + (f".{path}" if path else "")
        if path:   # a detail inside a record: it no longer holds; the old value is kept
            rec = self.recs.get(base)
            if rec is None and bg is not None and _bg_get(bg, base) is not _MISS:
                rec = self.seed(base, _bg_get(bg, base), 0)
            if rec is None or _get(rec.value, path) is _MISS:
                self.report["retire_nothing"].append(f"{where} {rid}")
                return
            self._set_leaf(rec, path, f"no longer holds — {reason}", rnd)
            return
        refs = self._referenced(base)
        if refs and base in self.recs:
            # RESTRICT: a record something still points to is closed, never removed
            rec = self.recs[base]
            owner = base.split(".")[0]
            target = "state.status" if owner == "rights_obligations" else "status"
            self._set(rec, target, f"closed — {reason}", rnd, f"{where} {rid}")
            self.report["retire_refused"].append(f"{where} {rid} (linked from {refs[0]})")
            return
        if base in self.recs or (bg is not None and _bg_get(bg, base) is not _MISS):
            self.recs.pop(base, None)
            self.retired[base] = reason or "retired"
        else:
            self.report["retire_nothing"].append(f"{where} {rid}")

    def _apply_readable(self, op, rid, text, rnd, where, value=_MISS):
        if value is _MISS:
            value = _parse_value(text)
        keep = not rid.startswith(_NO_HISTORY)
        parts = rid.split(".")
        if op == "-":
            for i in range(len(parts) - 1, 0, -1):
                parent = _get(self.readable, ".".join(parts[:i]))
                if isinstance(parent, list):
                    lst, key = ".".join(parts[:i]), parts[i]
                    gone = [x for x in parent if isinstance(x, dict) and x.get("item_id") == key]
                    if gone:
                        if keep:
                            self.rhist.setdefault(lst, []).insert(
                                0, f"R{rnd}: removed {key} — {text}; was {_flow1(gone[0])}")
                        node = self.readable
                        for p in parts[:i - 1]:
                            node = node.setdefault(p, {})
                        node[parts[i - 1]] = [x for x in parent if x not in gone]
                    return
            old = _get(self.readable, rid)
            if old is _MISS:
                return
            if keep:
                self.rhist.setdefault(rid, []).insert(0, f"R{rnd}: removed — {text}; was {_flow1(old)}")
            node = self.readable
            for p in parts[:-1]:
                node = node.get(p, {}) if isinstance(node, dict) else {}
            if isinstance(node, dict):
                node.pop(parts[-1], None)
            return
        if op == "-":
            return
        # a list item named by id (e.g. player.equipment.drowner_head): added or replaced
        for i in range(len(parts) - 1, 0, -1):
            parent = _get(self.readable, ".".join(parts[:i]))
            if isinstance(parent, list):
                lst, key = ".".join(parts[:i]), parts[i]
                if i < len(parts) - 1:   # a field of one item
                    for x in parent:
                        if isinstance(x, dict) and x.get("item_id") == key:
                            sub = ".".join(parts[i + 1:])
                            old = _get(x, sub)
                            if keep and old is not _MISS and old != value:
                                self.rhist.setdefault(f"{lst}.{key}.{sub}", []).insert(
                                    0, f"before R{rnd}: {_flow1(old)}")
                            node = x
                            for p in parts[i + 1:-1]:
                                node = node.setdefault(p, {})
                            node[parts[-1]] = value
                    return
                old = next((x for x in parent if isinstance(x, dict) and x.get("item_id") == key), None)
                if isinstance(value, dict):
                    value = dict(value)
                    value.setdefault("item_id", key)
                if old == value:
                    return
                new = [value if (isinstance(x, dict) and x.get("item_id") == key) else x
                       for x in parent] if old is not None else parent + [value]
                if keep:
                    self.rhist.setdefault(lst, []).insert(
                        0, f"R{rnd}: {'changed ' + key + ' (was ' + _flow1(old) + ')' if old is not None else 'added ' + key}")
                node = self.readable
                for p in parts[:i - 1]:
                    node = node.setdefault(p, {})
                node[parts[i - 1]] = new
                return
        if isinstance(value, dict):
            for k, v in value.items():
                self._apply_readable(op, f"{rid}.{k}", "", rnd, where, value=v)
            if not value:
                self._put_readable(rid, {}, rnd, keep)
            return
        self._put_readable(rid, value, rnd, keep)

    def _put_readable(self, rid, value, rnd, keep):
        old = _get(self.readable, rid)
        if old is not _MISS and old == value:
            return
        if keep and old is not _MISS and old not in (None, "", [], {}):
            self.rhist.setdefault(rid, []).insert(0, f"before R{rnd}: {_flow1(old)}")
        parts = rid.split(".")
        node = self.readable
        for p in parts[:-1]:
            nxt = node.get(p)
            if not isinstance(nxt, dict):
                nxt = {} if nxt in (None, "", [], {}) else {"text": nxt}
                node[p] = nxt
            node = nxt
        node[parts[-1]] = value

    # -- views ----------------------------------------------------------------
    def flat(self):
        """Records as the older field-path list (for dues, audit and checks): each record
        whole (current values) and each leaf, stamped with its round."""
        out = []
        for base, r in self.recs.items():
            last = max([r.since] + list(r.at.values()))
            out.append({"source": "capsule", "id": base, "entry": f"R{last}: {_flow1(r.value)}"})
            if isinstance(r.value, dict):
                for leaf in _leaves(r.value):
                    if leaf == "":
                        continue
                    v = _get(r.value, leaf)
                    out.append({"source": "capsule", "id": f"{base}.{leaf}",
                                "entry": f"R{r.at.get(leaf, r.since)}: {_flow1(v)}"})
        return out

    def retired_list(self):
        return [{"id": k, "reason": v} for k, v in self.retired.items()]

    def current(self, bg, base):
        """A record's current value: the capsule's, else BACKGROUND's."""
        if base in self.recs:
            return self.recs[base].value
        if base in self.retired:
            return _MISS
        return _bg_get(bg, base) if bg is not None else _MISS


def _first_word(v):
    m = re.match(r"\s*([A-Za-z_]+)", str(v or ""))
    return m.group(1).lower() if m else ""


def _group(owner, value):
    """Which list a record sits in: open before closed (layout only; ids do not change)."""
    labels = _GROUPS.get(owner)
    if not labels or not isinstance(value, dict):
        return None
    st = value.get("state") if isinstance(value.get("state"), dict) else {}
    if owner == "quests":
        return labels[0] if _first_word(value.get("status")) in ("available", "active", "blocked", "") \
            else labels[1]
    if owner == "development_threads":
        return labels[1] if _first_word(value.get("status")) in ("completed", "abandoned") else labels[0]
    if owner == "rights_obligations":
        status = str(st.get("status", value.get("status", "")))
        if re.search(r"\b(running|open|owed|active|due)\b", status, re.I):
            return labels[0]
        if re.search(r"\b(closed|discharged|paid|done|kept|void|failed|lapsed|expired|"
                     r"completed|delivered|handed)\b", status, re.I):
            return labels[1]
        if str(value.get("type", "")).lower() in ("record", "document"):
            return labels[2]
        return labels[0]
    if owner in ("npcs", "factions"):
        s = " ".join(str(st.get(k, "")) for k in ("status", "position"))
        return labels[1] if re.search(r"\b(dead|killed|died|destroyed|departed|gone for good|"
                                      r"left the setting)\b", s, re.I) else labels[0]
    if owner == "active_world_pressures":
        s = " ".join(str(st.get(k, "")) for k in ("status", "stage"))
        return labels[1] if re.search(r"\b(stopped|ended|resolved|closed)\b", s, re.I) else labels[0]
    if owner == "locked_case_truths":
        o = st.get("open")
        return labels[1] if o is False or str(o).lower().startswith("false") else labels[0]
    return None


def _dump_yaml(data, indent=0):
    """Readable YAML: maps as blocks, lists of plain items in flow style."""
    yaml = _yaml()

    class D(yaml.SafeDumper):
        pass

    def rep_list(d, v):
        flow = all(not isinstance(x, (dict, list)) for x in v)
        return d.represent_sequence("tag:yaml.org,2002:seq", v, flow_style=flow)

    def rep_dict(d, v):
        flat = v and all(not isinstance(x, dict) and not (isinstance(x, list) and
                         any(isinstance(y, (dict, list)) for y in x)) for x in v.values())
        flow = bool(flat) and len(_flow1(v)) <= 140 and not any(str(k).startswith("_") for k in v)
        return d.represent_mapping("tag:yaml.org,2002:map", v.items(), flow_style=flow)

    D.add_representer(list, rep_list)
    D.add_representer(dict, rep_dict)
    text = yaml.dump(data, Dumper=D, allow_unicode=True, sort_keys=False, width=10 ** 9,
                     default_flow_style=False)
    if indent:
        text = "".join(" " * indent + ln if ln.strip() else ln
                       for ln in text.splitlines(True))
    return text


def _rec_out(r):
    """A record as written: its current tree, then _since / _at / _was."""
    if not isinstance(r.value, dict):
        v = f"R{max([r.since] + list(r.at.values()))}: {_flow1(r.value)}"
        if r.was:
            return {"value": v, "_was": r.was.get("", [])}
        return v
    out = dict(r.value)
    out["_since"] = r.since
    at = {k: v for k, v in r.at.items() if v != r.since}
    if at:
        out["_at"] = dict(sorted(at.items()))
    if r.was:
        out["_was"] = dict(sorted(r.was.items()))
    return out


def _capsule_text(model, bg, save_round, supersedes):
    cap = {"layout": LAYOUT, "save_round": save_round}
    if bg is not None:
        cap["delta_of"] = bg.get("background_id")
    cap["supersedes_deltas_through"] = supersedes
    by_owner = {}
    for base, r in sorted(model.recs.items(), key=lambda kv: _seg_key(kv[0])):
        owner = base.split(".")[0]
        by_owner.setdefault(owner, []).append((base, r))
    for owner in _SECTION_ORDER + tuple(sorted(set(by_owner) - set(_SECTION_ORDER))):
        items = by_owner.get(owner)
        if not items:
            continue
        sec = {}
        if owner in _GROUPS:
            for lab in _GROUPS[owner]:
                sec[lab] = {}
            for base, r in items:
                g = _group(owner, r.value) or _GROUPS[owner][0]
                sec[g][base.split(".", 1)[1]] = _rec_out(r)
            sec = {k: v for k, v in sec.items() if v}
        elif owner in _DEEP_OWNERS:
            for base, r in items:
                _, mid, key = base.split(".", 2) if base.count(".") >= 2 else (owner, base.split(".")[1], "")
                if key:
                    sec.setdefault(mid, {})[key] = _rec_out(r)
                else:
                    sec[mid] = _rec_out(r)
        else:
            for base, r in items:
                sec[base.split(".", 1)[1]] = _rec_out(r)
        cap[owner] = sec
    if model.retired:
        cap["retired"] = dict(model.retired)
    if model.rhist:
        cap["player_history"] = dict(sorted(model.rhist.items()))
    body = _dump_yaml(cap)
    return "capsule:\n" + "".join("  " + ln + "\n" if ln.strip() else "\n"
                                   for ln in body.rstrip("\n").split("\n"))


def _load_v7(cap):
    """Model from a v7 capsule mapping."""
    m = Model()
    for owner, sec in cap.items():
        if owner in ("layout", "save_round", "delta_of", "supersedes_deltas_through"):
            continue
        if owner == "retired":
            m.retired = {str(k): str(v) for k, v in (sec or {}).items()}
            continue
        if owner == "player_history":
            m.rhist = {str(k): list(v or []) for k, v in (sec or {}).items()}
            continue
        if not isinstance(sec, dict):
            continue
        entries = []
        if owner in _GROUPS:
            for lab, recs in sec.items():
                if lab in _GROUP_LABELS and isinstance(recs, dict):
                    entries += [(f"{owner}.{k}", v) for k, v in recs.items()]
                else:
                    entries.append((f"{owner}.{lab}", recs))
        elif owner in _DEEP_OWNERS:
            for mid, recs in sec.items():
                if isinstance(recs, dict) and "_since" not in recs:
                    entries += [(f"{owner}.{mid}.{k}", v) for k, v in recs.items()]
                else:
                    entries.append((f"{owner}.{mid}", recs))
        else:
            entries = [(f"{owner}.{k}", v) for k, v in sec.items()]
        for base, v in entries:
            r = _Rec()
            if isinstance(v, dict) and "_since" in v:
                v = dict(v)
                r.since = int(v.pop("_since") or 0)
                r.at = {str(k): int(x) for k, x in (v.pop("_at", None) or {}).items()}
                r.was = {str(k): list(x or []) for k, x in (v.pop("_was", None) or {}).items()}
                r.value = v
            else:
                if isinstance(v, dict) and set(v) <= {"value", "_was"} and "value" in v:
                    r.was = {"": list(v.get("_was") or [])}
                    v = v["value"]
                mm = re.match(r"^R(\d+):\s*", str(v)) if not isinstance(v, (dict, list)) else None
                r.since = int(mm.group(1)) if mm else 0
                r.value = _parse_value(str(v)[mm.end():]) if mm else v
            m.recs[base] = r
    return m


def _load_v65(caps, retired, bg):
    """Model from an older flat capsule: every record applied in round order (unstamped
    first), so a field written after its whole record replaces that field, and the older
    value is kept under `was`. Dated notes `a | R12: b` keep `a` as the older value."""
    m = Model()
    rows = []
    for i, r in enumerate(caps):
        t = _text_of(r)
        if t is None:
            m.report["unreadable"].append(r["id"])
            continue
        segs = re.split(r"\s\|\s(?=R\d+:)", t)
        first = segs[0]
        mm = _STAMP.match(first)
        rnd = int(mm.group(1)) if mm else 0
        body = first[mm.end():] if mm else first
        rows.append((rnd, r["id"].count("."), i, r["id"], body))
        for s in segs[1:]:
            mm2 = _STAMP.match(s)
            rows.append((int(mm2.group(1)), r["id"].count("."), i, r["id"], s[mm2.end():]))
    for rnd, _, _, rid, body in sorted(rows):
        base, path = _base_of(rid)
        if base in m.recs or (bg is not None and _bg_get(bg, base) is not _MISS):
            m.apply("~", rid, body, rnd, bg, f"R{rnd}", migrating=True)
        else:
            m.apply("+", rid, body, rnd, bg, f"R{rnd}", migrating=True)
    m.retired.update({r["id"]: r["reason"] or "retired" for r in retired})
    return m


def _capsule_block(path):
    text = open(path, encoding="utf-8").read()
    at = re.search(r"^\s*capsule:\s*$", text, re.M)
    return text[at.start():] if at else ""


def _load_save(path, bg=None):
    """A save's capsule as a Model (v7 or older layout) + its readable tree."""
    try:
        open(path, encoding="utf-8").close()
    except OSError as e:
        raise InputError(f"cannot read {path}: {e}")
    block = _capsule_block(path)
    m = None
    if re.search(r"^\s*layout:\s*v7\s*$", block, re.M):
        try:
            data = _yaml().safe_load(block)
        except Exception as e:
            raise InputError(f"capsule in {path} will not parse: {e}")
        m = _load_v7((data or {}).get("capsule") or {})
    else:
        found, retired = _scan(path, want_retired=True)
        m = _load_v65([r for r in found if r["source"] == "capsule"], retired, bg)
    tree = _readable_tree(path)
    m.readable = {k: v for k, v in tree.items() if k not in ("round", "readable_unparsed")}
    return m


def _cap_meta(path):
    block = _capsule_block(path)
    m = _CAP_INT["supersedes_deltas_through"].search(block) or _CAP_INT["save_round"].search(block)
    return int(m.group(1)) if m else None


def _readable_from_bg(bg):
    keep = {}
    for k in ("player", "enabled_modules", "narrative_theme"):
        if k in bg:
            keep[k] = _deepcopy(bg[k])
    ws = bg.get("world_state") or {}
    keep["world_state"] = {k: _deepcopy(ws[k]) for k in ("location", "time", "environment") if k in ws}
    keep["background_ref"] = {"id": bg.get("background_id")}
    return keep


def _index_status(model, bg, owner, rid):
    v = model.current(bg, f"{owner}.{rid}")
    if v is _MISS or not isinstance(v, dict):
        return None
    if owner == "rights_obligations":
        st = (v.get("state") or {}).get("status") if isinstance(v.get("state"), dict) else v.get("status")
    else:
        st = v.get("status")
    st = str(st or "").strip()
    return re.split(r"\s+[—-]\s+|[,;(]", st)[0].strip() if st else None


def _refresh_index(model, bg):
    """Part A index: GM-written lines; a quest's, right's or thread's status is read from
    its record, so the index can never disagree with the capsule."""
    idx = model.readable.get("index")
    if not isinstance(idx, dict):
        return []
    fixed = []
    for owner in ("quests", "rights_obligations", "development_threads"):
        sec = idx.get(owner)
        if not isinstance(sec, dict):
            continue
        for rid, line in list(sec.items()):
            st = _index_status(model, bg, owner, rid)
            if not st:
                continue
            segs = str(line).split(" — ")
            if len(segs) == 3 and segs[2] == st and segs[1].endswith(st):
                segs = segs[:2]   # repair a status appended twice by an earlier merge
                line = " — ".join(segs)
                sec[rid] = line
            if segs[-1].strip() == st or (len(segs) < 3 and owner == "rights_obligations"
                                          and segs[-1].rstrip().endswith(st)):
                continue
            want = 3 if owner == "rights_obligations" else 2
            head = " — ".join(segs[:-1]) if len(segs) >= want else str(line)
            new = f"{head} — {st}"
            if new != line:
                sec[rid] = new
                fixed.append(f"index.{owner}.{rid}")
    return fixed


def _readable_text(model, title):
    yaml = _yaml()
    r = model.readable
    bgid = (r.get("background_ref") or {}).get("id") if isinstance(r.get("background_ref"), dict) else None
    parts = [f"# SAVE — {title}\n",
             f"NEW ENGINE v{ENGINE_VERSION} · BACKGROUND: {bgid or '?'} (must travel with this save)\n",
             "## Part A — Readable\n"]
    head = {k: r[k] for k in ("background_ref", "language", "profile", "round") if k in r}
    if "world_state" in r:
        head["world_state"] = r["world_state"]
    parts.append("```yaml\n" + _dump_yaml(head) + "```\n")
    if "player" in r:
        parts.append("```yaml\n" + _dump_yaml({"player": r["player"]}) + "```\n")
    mt = {k: r[k] for k in ("enabled_modules", "narrative_theme") if k in r}
    if mt:
        parts.append("```yaml\n" + _dump_yaml(mt) + "```\n")
    if "index" in r:
        parts.append("```yaml\n" + _dump_yaml({"index": r["index"]}) + "```\n")
    return "\n".join(parts)


def do_merge(a):
    """Next save = previous save + GM-Δ chain; behaviour: merge --help."""
    bg = _bg_tree(a.background) if a.background else None
    if a.base:
        model = _load_save(a.base, bg)
        folded = _cap_meta(a.base)
    elif bg is not None:
        model, folded = Model(), None
        model.readable = _readable_from_bg(bg)
    else:
        raise InputError("merge needs --base, or --background for a campaign's first save")

    kept, replays, skipped = [], [], []
    for b in _chain(a.deltas):
        if folded is not None and b["round"] <= folded:
            skipped.append(b["round"]); continue
        if kept and b["round"] <= kept[-1]["round"]:
            void = [k["round"] for k in kept if k["round"] >= b["round"]]
            kept = [k for k in kept if k["round"] < b["round"]]
            replays.append({"replayed_from": b["round"], "void_blocks": void})
        kept.append(b)
    if not kept:
        raise InputError("no GM-Δ blocks after the base save's round in " + a.deltas)
    first = (folded + 1) if folded is not None else kept[0]["round"]
    have = {b["round"] for b in kept}
    gaps = [n for n in range(first, kept[-1]["round"] + 1) if n not in have]
    degraded = []
    applied = 0
    for b in kept:
        for op, rid, entry, lineno in b["entries"]:
            where = f"R{b['round']} line {lineno}"
            if op == "?":
                degraded.append({"at": where, "entry": rid,
                                 "error": "unreadable entry (one id per entry: "
                                          "<op> <owner>.<id>.<field> :: <content>)"})
                continue
            d = _read_entry(entry)
            if not d["ok"]:
                degraded.append({"at": where, "id": rid, "error": d["error"]}); continue
            model.apply(op, rid, d["text"], b["round"], bg, where)
            applied += 1

    save_round = a.save_round if a.save_round is not None else kept[-1]["round"]
    model.readable["round"] = {"last_completed_round": kept[-1]["round"],
                               "saved_completed_round": save_round}
    fixed_index = _refresh_index(model, bg)
    hints = {
        "whole_on_field": "a whole-record line held a plain text: kept under `note`; name the field",
        "plus_on_existing": "the record already existed: applied as a change",
        "tilde_on_missing": "added as new (use +)",
        "unknown_owner": "not an engine owner (§6): file it under its real owner, or player.*",
        "retire_nothing": "nothing to retire",
        "retire_refused": "still linked from another record: closed instead of removed (§8.1 RETIRE)",
        "bookkeeping_refused": "clock, money, location, rolls and notes are not world events: "
                               "player.* or world_state.time lines, or a · note (§6 FILING)",
        "scalar_over_map": "text written onto a record part that holds fields: kept as `note`",
        "map_over_scalar": "fields written under a plain value: the value kept as `text`",
        "several_in_one": "one entry holds several records' facts: one entry per record",
        "unreadable": "unreadable in the previous save",
    }
    out = {"engine_version": ENGINE_VERSION, "layout": LAYOUT, "base": a.base, "deltas": a.deltas,
           "folded_before": folded, "applied_rounds": [kept[0]["round"], kept[-1]["round"]],
           "applied_entries": applied, "records": len(model.recs),
           "retired": sorted(model.retired)}
    w = {k: {"count": len(v), "note": hints[k], "examples": v[:4]}
         for k, v in model.report.items() if v}
    if w:
        out["warnings"] = w
    if fixed_index:
        out["index_status_refreshed"] = fixed_index
    if skipped:
        out["skipped_already_folded"] = sorted(set(skipped))
    if replays:
        out["replays"] = replays
    if gaps:
        out["gaps"] = gaps
        out["gap_note"] = ("these rounds have no GM-Δ block; mark what they committed "
                           "degraded in continuity_status (§8.1)")
    if degraded:
        out["degraded"] = degraded
        out["degraded_note"] = "not applied: mark each id degraded in continuity_status (I12)"
    title = a.title or (f"{bg.get('background_id')} — R{save_round}" if bg is not None
                        else f"R{save_round}")
    text = (_readable_text(model, title) + "\n## Part B — Capsule\n\n"
            + _capsule_text(model, bg, save_round, kept[-1]["round"]))
    out["valid"] = True
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        out["written_to"] = a.out
    else:
        out["save_text"] = text
    return out


def do_migrate(a):
    """An older save (flat records) → the v7 layout, once; nothing dropped."""
    bg = _bg_tree(a.background)
    model = _load_save(a.save, bg)
    moved = [k.split(".")[2] for k in model.recs if k.startswith("world_state.material_history.")
             and _BOOKKEEPING.match(k.split(".")[2])]
    sr = _cap_meta(a.save)
    rd = model.readable.get("round") if isinstance(model.readable.get("round"), dict) else {}
    model.readable["round"] = rd or {"last_completed_round": sr, "saved_completed_round": sr}
    fixed = _refresh_index(model, bg)
    first = open(a.save, encoding="utf-8").readline().strip()
    title = re.sub(r"^#\s*SAVE\s*[—-]\s*", "", first) or bg.get("background_id")
    text = (_readable_text(model, title) + "\n## Part B — Capsule\n\n"
            + _capsule_text(model, bg, sr, sr))
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(text)
    w = {k: {"count": len(v), "examples": v[:4]} for k, v in model.report.items() if v}
    return {"engine_version": ENGINE_VERSION, "from": a.save, "written_to": a.out,
            "records": len(model.recs), "retired": len(model.retired),
            "bookkeeping_kept": {"count": len(moved), "examples": moved[:6],
                                 "note": "per-round bookkeeping kept in material_history as it "
                                         "was; from now on merge refuses such lines"},
            "index_status_refreshed": fixed, "notes": w}


def _capsule_split(path):
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except OSError as e:
        raise InputError(f"cannot read {path}: {e}")
    readable = []
    for n, t in enumerate(lines, 1):
        if re.match(r"^\s*capsule:\s*$", t):
            break
        readable.append((n, t))
    return readable


def _text_of(r):
    d = _read_entry(r["entry"])
    return d.get("text") if d["ok"] else None


# ordered values: a lower rank is a loss (item condition, usage die, skill tier)
_RANK = {"serviceable": 0, "worn": -1, "damaged": -2, "critical": -3,
         "d12": 5, "d10": 4, "d8": 3, "d6": 2, "d4": 1, "empty": 0,
         "T1": 1, "T2": 2, "T3": 3, "T4": 4}
_SKIP = {"hp", "mp", "fatigue", "last_rest", "growth_period", "evidence", "nerve",
         "tension", "status", "item_points"}   # move in normal play


def _lost(a, b, path, out):
    """Engine §16.4: what the player block lost (gone, lower number, lower rank)."""
    if isinstance(a, dict):
        b = b if isinstance(b, dict) else {}
        for k, v in a.items():
            if k in _SKIP or v in (None, "", [], {}):
                continue
            if b.get(k) in (None, "", [], {}):
                out.append(f"{path}.{k} :: gone")
            else:
                _lost(v, b[k], f"{path}.{k}", out)
    elif isinstance(a, list):
        key = lambda x: str(x.get("item_id") or x.get("name") or x.get("condition")) \
            if isinstance(x, dict) else str(x)
        bk = {key(x): x for x in (b if isinstance(b, list) else [])}
        for x in a:
            if key(x) not in bk:
                out.append(f"{path}.{key(x)[:40]} :: gone")
            else:
                _lost(x, bk[key(x)], f"{path}.{key(x)[:40]}", out)
    elif a != b:
        x, y = (_RANK[a], _RANK[b]) if a in _RANK and b in _RANK else (a, b)
        try:
            if float(str(y).replace(",", "")) < float(str(x).replace(",", "")):
                out.append(f"{path} :: {a} → {b}")
        except ValueError:
            if path.endswith("money"):
                out.append(f"{path} :: {a} → {b} (check)")


def _readable_losses(prev_path, new_path):
    p = _readable_tree(prev_path).get("player")
    if not isinstance(p, dict):
        return ["not checked: no player block in the previous save"]
    out = []
    _lost(p, _readable_tree(new_path).get("player"), "player", out)
    return out


_DATE = re.compile(r"(\d{4}-\d{2}-\d{2})(?:[ T](\d{1,2}):(\d{2}))?")
_CLOSED = re.compile(r"\b(closed|done|completed?|paid in full|ended|cancell?ed|void|"
                     r"expired|failed|abandoned|retired|held|nothing owed)\b", re.I)
_EVENT = re.compile(r"\b(if|when|whenever|on|once|until|unless|immediately)\b", re.I)
_WORK = re.compile(r"\b(contract|hire|job|commission|brokered|retainer|paid service|"
                   r"fee|service)\b", re.I)


_DAYN = re.compile(r"\bDay\s+([−-]?\d+)\b(?:[^\d\n;]{0,12}?(\d{1,2}):(\d{2}))?", re.I)


def _anchor(bg, path=None):
    """(ISO start date, its day_index): BACKGROUND's start, else the readable save's
    date. Lets ISO dates and relative `Day N` dues be compared on one scale."""
    import datetime as _dt
    t = (((bg or {}).get("world_state") or {}).get("time") or {})
    pairs = [(str(t.get("date") or ""), t.get("day_index"))]
    if path:
        date = dix = None
        for _, line in _capsule_split(path):
            m = re.search(r"(?:^|[\s{,])date:\s*['\"]?([^'\",}#\n]+)", line)
            if m and date is None: date = m.group(1)
            m = re.search(r"\bday_index:\s*(\d+)", line)
            if m and dix is None: dix = int(m.group(1))
        pairs.append((date or "", dix))
    for d, dix in pairs:
        m = _DATE.search(d)
        if m and dix is not None:
            y, mo, dd = (int(x) for x in m.group(1).split("-"))
            return _dt.date(y, mo, dd), int(dix)
    return None


def _points(text, anchor=None):
    """Every dated point in a text as (key, minutes); date-only = end of day.
    `Day N` keys by day_index; ISO dates key by day_index when an anchor is known, else by
    calendar date. Compare only keys of the same kind."""
    import datetime as _dt
    pts = []
    for d, h, mi in _DATE.findall(text or ""):
        y, m, dd = (int(x) for x in d.split("-"))
        key = (("d", anchor[1] + (_dt.date(y, m, dd) - anchor[0]).days) if anchor
               else ("i", y, m, dd))
        pts.append((key, int(h) * 60 + int(mi) if h else 1439))
    for n, h, mi in _DAYN.findall(text or ""):
        pts.append((("d", int(n.replace("−", "-"))), int(h) * 60 + int(mi) if h else 1439))
    return pts


def _now(path):
    """Current game time from the readable part: (label, (key, minutes)) or None.
    Keyed by day_index whenever the save records one."""
    date = mins = dix = None
    for _, t in _capsule_split(path):
        m = re.search(r"(?:^|[\s{,])date:\s*['\"]?([^'\",}#\n]+)", t)
        if m and date is None: date = m.group(1).strip()
        m = re.search(r"\bclock_minutes:\s*(\d+)", t)
        if m and mins is None: mins = int(m.group(1))
        m = re.search(r"\bday_index:\s*(\d+)", t)
        if m and dix is None: dix = int(m.group(1))
    mins = mins if mins is not None else 0
    if dix is not None:
        return f"{date or 'day ' + str(dix)}", (("d", dix), mins)
    if date and _DATE.search(date):
        return date, (_points(date)[0][0], mins)
    return None


def _flow(v):
    if isinstance(v, (dict, list)):
        import yaml
        return yaml.safe_dump(v, default_flow_style=True, width=10 ** 9,
                              allow_unicode=True).strip()
    return "" if v is None else str(v)


_AUDIT_OWNERS = ("quests", "rights_obligations")


def _world(caps, retired, bg):
    """Current records for the dues check: BACKGROUND under the capsule, minus retired.
    A capsule record replaces BACKGROUND at its path and everything below it."""
    cur = {}
    if bg is not None:
        for owner in ("npcs", "factions"):
            for k, v in (bg.get(owner) or {}).items():
                cur[f"{owner}.{k}"] = _flow(v)
                st = (v or {}).get("state") if isinstance(v, dict) else None
                if isinstance(st, dict):
                    for f in ("due", "plan", "status"):
                        if f in st:
                            cur[f"{owner}.{k}.state.{f}"] = _flow(st[f])
        for k, v in (bg.get("active_world_pressures") or {}).items():
            cur[f"active_world_pressures.{k}"] = _flow(v)
            ck = (v or {}).get("clock") if isinstance(v, dict) else None
            if isinstance(ck, dict):
                cur[f"active_world_pressures.{k}.clock"] = _flow(ck)
                if "due" in ck:
                    cur[f"active_world_pressures.{k}.clock.due"] = _flow(ck["due"])
            tr = (v or {}).get("track") if isinstance(v, dict) else None
            if isinstance(tr, dict):
                for z, t in tr.items():
                    cur[f"active_world_pressures.{k}.track.{z}"] = _flow(t)
                    if isinstance(t, dict) and "due" in t:
                        cur[f"active_world_pressures.{k}.track.{z}.due"] = _flow(t["due"])
        for k, v in (((bg.get("world_state") or {}).get("pending")) or {}).items():
            cur[f"world_state.pending.{k}"] = _flow(v)
            if isinstance(v, dict) and "due" in v:
                cur[f"world_state.pending.{k}.due"] = _flow(v["due"])
        for owner in _AUDIT_OWNERS + ("locked_case_truths",):
            for k, v in (bg.get(owner) or {}).items():
                cur[f"{owner}.{k}"] = _flow(v)
                st = (v or {}).get("state") if isinstance(v, dict) else None
                if isinstance(st, dict) and "status" in st:
                    cur[f"{owner}.{k}.state.status"] = _flow(st["status"])
                if isinstance(v, dict) and "status" in v:
                    cur[f"{owner}.{k}.status"] = _flow(v["status"])
    bg_keys = set(cur)
    for r in sorted(caps, key=lambda r: r["id"].count(".")):
        p = r["id"]
        for k in [k for k in cur if k in bg_keys and k.startswith(p + ".")]:
            del cur[k]; bg_keys.discard(k)
        cur[p] = _text_of(r) or ""
        bg_keys.discard(p)
    gone = [r["id"] for r in retired]
    return {i: t for i, t in cur.items()
            if not any(i == g or i.startswith(g + ".") for g in gone)}


def _last_round(caps, base):
    """Latest round any capsule record at or under `base` was written; 0 = Round 0."""
    n = 0
    for r in caps:
        if r["id"] == base or r["id"].startswith(base + "."):
            m = re.match(r"^R(\d+):", _text_of(r) or "")
            if m:
                n = max(n, int(m.group(1)))
    return n


def _dues(path, caps, retired=(), bg=None, save_round=None):
    """Advisory lists for engine §16.3 DUES and AUDIT; never changes validity."""
    anc = _anchor(bg, path)
    cur = _world(caps, retired, bg)
    for i, t in list(cur.items()):   # a due written inside a whole actor record
        if re.fullmatch(r"(npcs|factions)\.[\w\-]+", i) and f"{i}.state.due" not in cur:
            m = re.search(r"\bdue:\s*([^,}]+)", t)
            if m:
                cur[f"{i}.state.due"] = m.group(1).strip()
    now = _now(path)
    nowk = now[1] if now else None
    same = lambda pts: [p for p in pts if nowk and p[0][0] == nowk[0][0]]
    overdue, unregistered, unclosed, no_quest, pressure_no_due, no_plan = [], [], [], [], [], []
    unread, incidental, aim_open = [], [], []
    for rid, txt in cur.items():
        body = re.sub(r"^R\d+:\s*", "", txt)
        if rid.endswith(".due"):
            pts = _points(body, anc)
            if not pts:
                if not _EVENT.search(body) and not re.search(r"\b(none|routine)\b", body, re.I):
                    unregistered.append(f"{rid} :: {body[:90]}")
            elif nowk and not same(pts):
                unread.append(f"{rid} :: {body[:90]}")
            elif nowk and min(same(pts)) < nowk:
                overdue.append(f"{rid} :: {body[:90]}")
    pressures = {i.split(".")[1] for i in cur if i.startswith("active_world_pressures.")}
    for k in sorted(pressures):
        p = f"active_world_pressures.{k}"
        has_clock = f"{p}.clock" in cur or any(i.startswith(p + ".clock.") for i in cur) \
            or "clock:" in cur.get(p, "")
        if has_clock and f"{p}.clock.due" not in cur and "due:" not in cur.get(f"{p}.clock", "") \
                and "due:" not in cur.get(p, ""):
            pressure_no_due.append(f"{p}.clock")
        zones = {i.split(".")[3] for i in cur
                 if i.startswith(p + ".track.") and len(i.split(".")) >= 4}
        for z in sorted(zones):
            t = f"{p}.track.{z}"
            if f"{t}.due" not in cur and "due:" not in cur.get(t, ""):
                pressure_no_due.append(t)
    refs = " ".join(t for i, t in cur.items()
                    if i.startswith(("quests.", "active_world_pressures.", "locked_case_truths.",
                                     "rights_obligations.")))
    for owner in ("npcs", "factions"):
        actors = {i.split(".")[1] for i in cur if i.startswith(owner + ".")}
        for k in sorted(actors):
            base = f"{owner}.{k}"
            due = cur.get(f"{base}.state.due")
            if due is None:
                if owner == "npcs" or f"{base}.state.plan" in cur or re.search(r"\bplan\b",
                                                                                cur.get(base, "")):
                    no_plan.append(base)
            if owner == "npcs":   # engine §13.1 JOIN AIM: row own needs its own due and a split
                aim = " ".join(t for i, t in cur.items() if i.startswith(f"{base}.state.aim"))
                for whole in (cur.get(base, ""), cur.get(f"{base}.state", "")):
                    m = re.search(r"\baim['\"]?:\s*\{[^}]*\}", whole)
                    if m:
                        aim += " " + m.group(0)
                if re.search(r"\brow['\"]?:\s*['\"]?own\b", aim) or f"{base}.state.aim.row" in cur \
                        and re.search(r"\bown\b", cur[f"{base}.state.aim.row"]):
                    split = re.search(r"\bsplit['\"]?:\s*['\"]?([^,}'\"]+)", aim)
                    split = split.group(1).strip() if split else cur.get(f"{base}.state.aim.split", "")
                    split = re.sub(r"^R\d+:\s*", "", split).strip()
                    if due is None or re.search(r"\b(none|incidental)\b", due) or not split \
                            or re.fullmatch(r"(none|null|~)?", split, re.I):
                        aim_open.append(f"{base} :: aim row own, missing "
                                        + ("due" if due is None or re.search(r"\b(none|incidental)\b", due)
                                           else "split"))
            if due is not None and re.search(r"\bincidental\b", due):
                nm = re.search(r"\bname:\s*([^,}]+)", cur.get(base, ""))
                names = [k] + ([nm.group(1).strip()] if nm else [])
                if any(re.search(r"\b" + re.escape(n) + r"\b", refs) for n in names if n):
                    incidental.append(base)
    quest_text = " ".join(t for i, t in cur.items() if i.startswith("quests."))
    bases = sorted({".".join(i.split(".")[:2]) for i in cur if i.startswith("rights_obligations.")})
    for b in bases:
        whole = cur.get(b, "")
        status = cur.get(f"{b}.state.status")
        if status is None:
            m = re.search(r"status:\s*([^,}]+)", whole)
            status = m.group(1) if m else ""
        if _CLOSED.search(status):
            continue
        name = b.split(".", 1)[1]
        txt = whole + " " + " ".join(t for i, t in cur.items() if i.startswith(b + "."))
        pts = same(_points(txt, anc))
        dated = re.search(r"type:\s*[^,}]*(appointment|promise|hire|contract|commission|"
                          r"brokered|service|meeting|delivery)", whole, re.I)
        if dated and nowk and pts and max(pts) < nowk:
            unclosed.append(f"{b} :: all dates past, status '{status.strip()[:40]}'")
        if _WORK.search(whole[:160]) and name not in quest_text:
            no_quest.append(b)
    out = {"now": (f"{now[0]} {now[1][1] // 60:02d}:{now[1][1] % 60:02d}" if now else
                   "unread: the save records no day_index or ISO date"),
           "overdue": overdue, "unregistered_trigger": unregistered,
           "unread_date": unread, "pressure_without_due": pressure_no_due,
           "actors_without_plan": no_plan, "incidental_but_referenced": incidental,
           "joined_aim_open": aim_open,
           "open_past_all_dates": unclosed, "work_without_quest": no_quest,
           "note": "advisory (engine §16.3 DUES): fire, replan, or close each in the next "
                   "APPLY; incidental_but_referenced: give a real plan or confirm; unread_date: "
                   "a date on another scale (ISO vs Day N with no anchor); work_without_quest lists work-type "
                   "deals no quest names — only work the player does needs one; joined_aim_open: "
                   "an ally keeping its own aim needs its own move with a due and a split "
                   "trigger (engine §13.1 JOIN AIM)"}
    if bg is None:
        out["coverage"] = "capsule only: pass --background to check unchanged BACKGROUND dues"
    if save_round and save_round % 20 == 0:
        stale = []
        def check(base, what):
            last = _last_round(caps, base)
            if save_round - last >= 20:
                stale.append(f"{base} :: {what}, unchanged since R{last}")
        for owner in _AUDIT_OWNERS:
            for k in sorted({i.split(".")[1] for i in cur if i.startswith(owner + ".")}):
                base = f"{owner}.{k}"
                st = cur.get(f"{base}.status") or cur.get(f"{base}.state.status") or ""
                if not st:
                    m = re.search(r"\bstatus:\s*([^,}]+)", cur.get(base, ""))
                    st = m.group(1) if m else ""
                if _CLOSED.search(st) or re.search(r"\b(completed|failed|abandoned)\b", st):
                    continue
                check(base, f"open {owner[:-1] if owner.endswith('s') else owner}")
        for k in sorted({i.split(".")[2] for i in cur if i.startswith("world_state.pending.")}):
            check(f"world_state.pending.{k}", "pending consequence")
        for k in sorted(pressures):
            check(f"active_world_pressures.{k}", "pressure not moved")
        for k in sorted({i.split(".")[1] for i in cur if re.match(
                r"locations\.[\w\-]+\.(surface|undercurrent)", i)}):
            for layer in ("surface", "undercurrent"):
                if any(i.startswith(f"locations.{k}.{layer}") for i in cur):
                    check(f"locations.{k}.{layer}", "zone off baseline, not moved")
        for owner in ("npcs", "factions"):
            for k in sorted({i.split(".")[1] for i in cur if i.startswith(owner + ".")}):
                due = cur.get(f"{owner}.{k}.state.due", "")
                fut = same(_points(due, anc))
                if fut and nowk and max(fut) >= nowk:
                    continue   # a dated future step is a live plan
                if due and not re.search(r"\b(incidental|dead)\b", due) and \
                        not re.search(r"\b(dead|killed|destroyed|died)\b",
                                      cur.get(f"{owner}.{k}.state.status", ""), re.I):
                    check(f"{owner}.{k}", "plan")
        out["audit"] = {"round": save_round, "stale": stale,
                        "note": "engine §16.3 AUDIT: confirm, close, or replan each in the next APPLY"}
    elif save_round:
        out["audit"] = f"next at R{(save_round // 20 + 1) * 20}"
    return out


def _capsule_records(path, bg=None):
    """Older-style view of a save's records (any layout): flat field paths + retired."""
    m = _load_save(path, bg)
    return m.flat(), m.retired_list()


def _live(save, deltas, bg=None):
    """Records now: the save (none before the first save) with every GM-Δ block after it
    applied (a replayed round voids the blocks it replaces)."""
    if save:
        model, folded = _load_save(save, bg), _cap_meta(save)
    else:
        model, folded = Model(), None
    last = None
    if deltas:
        kept = []
        for b in _chain(deltas):
            if folded is not None and b["round"] <= folded:
                continue
            if kept and b["round"] <= kept[-1]["round"]:
                kept = [k for k in kept if k["round"] < b["round"]]
            kept.append(b)
        for b in kept:
            last = b["round"]
            for op, rid, entry, _ in b["entries"]:
                d = _read_entry(entry)
                if op == "?" or not d["ok"]:
                    continue
                model.apply(op, rid, d["text"], b["round"], bg)
    return model.flat(), model.retired_list(), last


def _leafmap(model):
    out = {}
    for base, r in model.recs.items():
        if isinstance(r.value, dict) and r.value:
            for leaf in _leaves(r.value):
                out[f"{base}.{leaf}"] = _get(r.value, leaf)
        else:
            out[base] = r.value
    return out


def do_validate(a):
    bg = _bg_tree(a.background) if a.background else None
    ftext = open(a.file, encoding="utf-8").read()
    if not re.search(r"^\s*capsule:\s*$", ftext, re.M):
        raise InputError("no capsule found in the file")
    v7 = bool(re.search(r"^\s*layout:\s*v7\s*$", _capsule_block(a.file), re.M))
    model = _load_save(a.file, bg)
    dm = re.search(r"^\s*delta_of:\s*([\w\-]+)", ftext, re.M)
    out = {"engine_version": ENGINE_VERSION, "layout": LAYOUT if v7 else "older (flat) — run migrate",
           "read": {"records": len(model.recs), "degraded": model.report["unreadable"]},
           "capsule": {"records": len(model.recs), "retired": sorted(model.retired),
                       "retired_without_reason": [k for k, v in model.retired.items() if not v]}}
    bad = bool(model.report["unreadable"] or out["capsule"]["retired_without_reason"])
    if a.against:
        prev = _load_save(a.against, bg)
        pl, nl = _leafmap(prev), _leafmap(model)
        def gone(i):
            return any(i == r or i.startswith(r + ".") for r in model.retired)
        dropped = sorted(i for i in pl if i not in nl and not gone(i))
        revived = sorted(set(model.retired) & set(model.recs))
        history_lost = []
        for base, r in prev.recs.items():
            nr = model.recs.get(base)
            if nr is None:
                continue
            for leaf, lst in r.was.items():
                if len(nr.was.get(leaf, [])) < len(lst):
                    history_lost.append(f"{base}.{leaf}" if leaf else base)
        changed = sorted(i for i in set(pl) & set(nl) if pl[i] != nl[i])
        out["survival"] = {"against": a.against, "dropped": dropped,
                           "retired_but_present": revived, "history_lost": history_lost,
                           "changed": len(changed),
                           "note": "every value of the previous save is carried, changed (old "
                                   "value under _was) or retired; past values are never dropped"}
        bad = bad or bool(dropped or revived or history_lost)
        out["readable_losses"] = {
            "losses": _readable_losses(a.against, a.file),
            "note": "advisory (engine §16.4): each needs its in-play cause (spent, sold, "
                    "given, healed, broken); none → GM error, restore it before delivering"}
    else:
        out["survival"] = "not checked (no --against)"
    if dm and not a.background:
        out["delta_note"] = ("capsule without --background: records it leaves to the "
                             "BACKGROUND cannot be checked; pass --background")
        bad = True
    lint = _lint(_capsule_split(a.file))
    out["lint"] = {k: v for k, v in lint.items() if v}
    bad = bad or any(lint.values())
    if dm and bg is not None and bg.get("background_id") != dm.group(1):
        out["background_mismatch"] = (f"capsule delta_of {dm.group(1)} ≠ BACKGROUND "
                                      f"{bg.get('background_id')}: wrong BACKGROUND, cannot load")
        bad = True
    out["valid"] = not bad
    srm = _CAP_INT["save_round"].search(ftext)
    out["dues"] = _dues(a.file, model.flat(), model.retired_list(), bg,
                        int(srm.group(1)) if srm else None)
    return out


_PENDING = re.compile(r"\b(not yet (answered|agreed|taken|decided|paid|sent|heard)|"
                      r"has not (answered|agreed|decided)|awaiting an answer|undecided)\b", re.I)
_PLANNISH = re.compile(r"\b(leaves|leaving|will|plans?|heading|going to|expects?|due|until|"
                       r"by Day|next|waits?|meets?|arrives?|rides? (out|to))\b", re.I)


def _day_of(path):
    now = _now(path)
    return now[1][0][1] if now and now[1][0][0] == "d" else None


def do_audit(a):
    """Engine §16.3 save audit: vouching (every change has its event), staleness, links,
    quest closes; lists each gap for the GM to put to the player before the save."""
    bg = _bg_tree(a.background)
    model = _load_save(a.save, bg)
    today = _day_of(a.save)
    gaps = []

    def add(kind, where, what):
        gaps.append({"kind": kind, "where": where, "what": what})

    # 1. vouching: the save equals the previous save + the GM-Δ blocks since it
    if a.against and a.deltas:
        rb_live = _load_save(a.against, bg)
        folded = _cap_meta(a.against)
        for b in _chain(a.deltas):
            if folded is not None and b["round"] <= folded:
                continue
            for op, rid, entry, _ in b["entries"]:
                d = _read_entry(entry)
                if op != "?" and d["ok"]:
                    rb_live.apply(op, rid, d["text"], b["round"], bg)
        want, have = _leafmap(rb_live), _leafmap(model)
        for k in sorted(set(want) | set(have)):
            if want.get(k, _MISS) != have.get(k, _MISS):
                if k not in want:
                    add("no_event", k, "in the save, but no GM-Δ line made it")
                elif k not in have:
                    add("not_reached", k, "a GM-Δ line set it, but it is not in the save")
                else:
                    add("no_event", k, f"save has {_flow1(have[k])[:80]!r}; the GM-Δ lines give "
                                       f"{_flow1(want[k])[:80]!r}")
    # 2. staleness: dated plans and facts whose day has passed
    if today is not None:
        def scan_dated(where, text):
            for mm in _DAYN.finditer(text or ""):
                n = int(mm.group(1).replace("−", "-"))
                if n < today:
                    window = text[max(0, mm.start() - 60):mm.end() + 10]
                    if _PLANNISH.search(window):
                        add("stale_date", where, f"Day {n} has passed (today Day {today}): "
                                                 f"{text[:110]!r}")
                        return
        facts = ((model.readable.get("player") or {}).get("knowledge") or {}).get("facts") or {}
        if isinstance(facts, dict):
            for k, v in facts.items():
                scan_dated(f"player.knowledge.facts.{k}", _flow1(v))
        idx = model.readable.get("index") or {}
        if isinstance(idx, dict):
            for owner, sec in idx.items():
                if isinstance(sec, dict):
                    for k, v in sec.items():
                        scan_dated(f"index.{owner}.{k}", str(v))
        for base, r in model.recs.items():
            if base.startswith(("npcs.", "factions.")) and isinstance(r.value, dict):
                st = r.value.get("state") if isinstance(r.value.get("state"), dict) else {}
                if "plan" in st:
                    scan_dated(f"{base}.state.plan", str(st["plan"]))
    # 3. pending words left on closed records
    for base, r in model.recs.items():
        owner = base.split(".")[0]
        g = _group(owner, r.value)
        if g in ("closed", "resolved", "departed") and isinstance(r.value, dict):
            for leaf in _leaves(r.value):
                v = _flow1(_get(r.value, leaf))
                if _PENDING.search(v):
                    add("pending_on_closed", f"{base}.{leaf}", v[:110])
    # 4. links to records that are gone
    known = set(model.recs) | set(model.retired)
    for owner in _BG_OWNERS:
        for k in ((bg.get(owner) or {}) if isinstance(bg.get(owner), dict) else {}):
            known.add(f"{owner}.{k}")
    for base, r in model.recs.items():
        if not isinstance(r.value, dict):
            continue
        for leaf in _leaves(r.value):
            if leaf.split(".")[-1] not in _REF_FIELDS:
                continue
            for ref in re.findall(r"\b((?:quests|rights_obligations|npcs|factions|"
                                  r"locked_case_truths|active_world_pressures)\.[\w\-]+)",
                                  _flow1(_get(r.value, leaf))):
                if ref in model.retired:
                    add("link_to_retired", f"{base}.{leaf}", f"{ref} was retired "
                        f"({model.retired[ref][:60]}); its record is gone")
                elif ref not in known:
                    add("link_to_missing", f"{base}.{leaf}", f"{ref} does not exist")
    # 5. quest closes (engine §14.2 CLOSE): XP and the rights record
    for base, r in model.recs.items():
        if not base.startswith("quests.") or not isinstance(r.value, dict):
            continue
        st = str(r.value.get("status", ""))
        if _first_word(st) not in ("completed", "failed"):
            continue
        role = str(r.value.get("role", ""))
        if "npc" not in role.lower() and "xp_awarded" not in r.value and \
                not re.search(r"\bXP\b", st):
            add("close_no_xp", base, "closed, no quest XP recorded at the quest (§A, §14.2 CLOSE)")
        src = str(r.value.get("source_ref", ""))
        m = re.search(r"(rights_obligations\.[\w\-]+)", src)
        if m and m.group(1) in model.recs:
            rv = model.recs[m.group(1)].value
            rs = (rv.get("state") or {}) if isinstance(rv, dict) else {}
            rst = str(rs.get("status", ""))
            if _group("rights_obligations", rv) == "open" and not re.search(r"\bowed\b", rst, re.I):
                add("close_rights_open", m.group(1),
                    f"quest {base} is {_first_word(st)}, its contract still reads {rst[:50]!r}")
    # 6. index lines against the records
    idx = model.readable.get("index") or {}
    for owner in ("quests", "rights_obligations", "development_threads"):
        sec = idx.get(owner) if isinstance(idx, dict) else None
        if not isinstance(sec, dict):
            continue
        for rid, line in sec.items():
            st = _index_status(model, bg, owner, rid)
            want = 3 if owner == "rights_obligations" else 2
            segs = str(line).split(" — ")
            if st and len(segs) >= want and segs[-1].strip() != st:
                add("index_differs", f"index.{owner}.{rid}",
                    f"index {str(line).rsplit(' — ', 1)[1][:40]!r} vs record {st!r}")
    # 7. overdue dues
    srm = _CAP_INT["save_round"].search(open(a.save, encoding="utf-8").read())
    dues = _dues(a.save, model.flat(), model.retired_list(), bg,
                 int(srm.group(1)) if srm else None)
    for d in dues.get("overdue", []):
        add("overdue", d.split(" :: ")[0], d.split(" :: ", 1)[-1][:100])
    out = {"engine_version": ENGINE_VERSION, "save": a.save, "today": today,
           "gaps": len(gaps), "by_kind": {}}
    for g in gaps:
        out["by_kind"][g["kind"]] = out["by_kind"].get(g["kind"], 0) + 1
    out["list"] = gaps
    out["note"] = ("engine §16.3 AUDIT: put every gap to the player before the save is written: "
                   "add the GM-Δ line · not an event · still true · mark degraded. The GM's own "
                   "tracing (each round's narration against its GM-Δ) comes first (AI_RULES).")
    if a.brief:
        rows = [f"Audit {a.save}: {len(gaps)} gap(s)"]
        rows += [f"{g['kind'].upper()} {g['where']} :: {g['what']}" for g in gaps]
        return "\n".join(rows)
    return out


def _num(text, key):
    m = re.search(r"\b" + key + r":\s*([−-]?\d+)", text or "")
    return int(m.group(1).replace("−", "-")) if m else None


def _zones(bg, caps):
    """locations → {name, zone, surface, undercurrent} as they stand now."""
    out = {}
    for k, v in ((bg or {}).get("locations") or {}).items():
        v = v if isinstance(v, dict) else {}
        su = v.get("surface") if isinstance(v.get("surface"), dict) else {}
        un = v.get("undercurrent") if isinstance(v.get("undercurrent"), dict) else {}
        out[k] = {"name": str(v.get("name") or k), "zone": v.get("zone"),
                  "surface": su.get("current"), "surface_baseline": su.get("baseline"),
                  "undercurrent": un.get("current"), "cover": v.get("cover"),
                  "hours": un.get("hours"), "sites": un.get("sites")}
    for r in sorted(caps, key=lambda r: r["id"].count(".")):
        parts = r["id"].split(".")
        if parts[0] != "locations" or len(parts) < 2:
            continue
        loc = out.setdefault(parts[1], {"name": parts[1], "zone": None, "surface": None,
                                        "surface_baseline": None, "undercurrent": None,
                                        "cover": None, "hours": None, "sites": None})
        t = _text_of(r) or ""
        rest = parts[2:]
        if not rest:
            m = re.search(r"\bname:\s*([^,}]+)", t)
            if m: loc["name"] = m.group(1).strip()
            m = re.search(r"\bzone:\s*([\w\-]+)", t)
            if m: loc["zone"] = m.group(1)
            for layer in ("surface", "undercurrent"):
                m = re.search(layer + r":\s*\{([^}]*)\}", t)
                if m and _num(m.group(1), "current") is not None:
                    loc[layer] = _num(m.group(1), "current")
                if layer == "surface" and m and _num(m.group(1), "baseline") is not None:
                    loc["surface_baseline"] = _num(m.group(1), "baseline")
        elif rest[0] in ("surface", "undercurrent"):
            v = _num(t, "current") if len(rest) == 1 else (
                _num("current: " + re.sub(r"^R\d+:\s*", "", t), "current")
                if rest[1:] == ["current"] else None)
            if v is not None:
                loc[rest[0]] = v
            if rest == ["surface", "baseline"] or (rest == ["surface"] and _num(t, "baseline") is not None):
                b = _num(t, "baseline") if len(rest) == 1 else \
                    _num("baseline: " + re.sub(r"^R\d+:\s*", "", t), "baseline")
                if b is not None:
                    loc["surface_baseline"] = b
        elif rest == ["cover"]:
            loc["cover"] = re.sub(r"^R\d+:\s*", "", t).strip() or None
        elif rest == ["zone"]:
            loc["zone"] = re.sub(r"^R\d+:\s*", "", t).strip()
    return out


_PLACE_WORDS = {"office", "house", "street", "rooms", "station", "north", "south", "east",
                "west", "building", "store", "market", "village", "district", "quarter",
                "night", "nights", "their", "there", "where", "under", "above", "behind"}


def _where(text, zones):
    """The location a position's free text names: a whole id or name beats a single
    word of one (5+ letters); the longest match wins; none → None."""
    norm = lambda s: re.sub(r"\s+", " ", re.sub(r"[_\-,]", " ", str(s).lower())).strip()
    low = norm(text or "")
    words = set(re.findall(r"[a-z][a-z']{4,}", low))
    best, score = None, 0
    for k, z in zones.items():
        for whole in (norm(k), norm(re.sub(r"\s*\(.*?\)", "", str(z["name"])))):
            if len(whole) > 3 and whole in low and 100 + len(whole) > score:
                best, score = k, 100 + len(whole)
        for w in set(re.findall(r"[a-z][a-z']{4,}", norm(k) + " " + norm(z["name"]))) - _PLACE_WORDS:
            if w in words and len(w) > score:
                best, score = k, len(w)
    return best


def _layers(loc, zones):
    """A location's surface and undercurrent (a building reads its zone's); no
    undercurrent recorded = none (0)."""
    z = zones.get(loc) or {}
    if z.get("zone") and z["zone"] in zones and z["zone"] != loc:
        z = zones[z["zone"]]
    if not z:
        return None, None
    return z.get("surface"), z.get("undercurrent") or 0


def _zone_point(side, surface, under):
    """Engine §13.1 ZONE: points for an actor's plan by its in_disorder."""
    def pt(v, open_):
        if v is None:
            return None
        k = 2 if v <= -3 else 1 if v <= -2 else 0
        if open_:
            k = -2 if v >= 3 else -1 if v >= 2 else k
        return {"thrives": k, "suffers": -k, "neither": 0}.get(side)
    return {"open": pt(surface, True), "hidden": pt(under, False)}


def do_dues(a):
    """Engine §13.2 ADVANCE: every due at or before now, the next ones, and those that
    wait on a trigger, with the zone each plays out in. Reports only; the GM fires each
    as a check (engine §13.2 FIRE) and decides everything else."""
    if a.day < 0 or not 0 <= a.clock <= 1439:
        raise InputError("need --day >= 0 and --clock 0..1439")
    bg = _bg_tree(a.background)
    caps, retired, last = _live(a.save, a.deltas, bg)
    anc = _anchor(bg, a.save)
    cur = _world(caps, retired, bg)
    for i, t in list(cur.items()):
        if re.fullmatch(r"(npcs|factions)\.[\w\-]+", i) and f"{i}.state.due" not in cur:
            m = re.search(r"\bdue:\s*([^,}]+)", t)
            if m:
                cur[f"{i}.state.due"] = m.group(1).strip()
        if re.fullmatch(r"rights_obligations\.[\w\-]+", i) and re.search(r"type:\s*owed", t) \
                and not _CLOSED.search(re.sub(r"type:\s*owed", "", t)):
            m = re.search(r"\bdue:\s*([^,}]+)", t)
            if m:
                cur[f"{i}.due"] = m.group(1).strip()
    zones = _zones(bg, caps)
    now = (("d", a.day), a.clock)
    due_now, upcoming, trigger, unread = [], [], [], []
    for rid, txt in sorted(cur.items()):
        if not rid.endswith(".due"):
            continue
        body = re.sub(r"^R\d+:\s*", "", txt).strip()
        if not body or re.fullmatch(r"(none|incidental|routine)\b.*", body, re.I):
            continue
        base = rid[:-len(".due")]
        owner = base.split(".")[0]
        actor = ".".join(base.split(".")[:2]) if owner in ("npcs", "factions") else None
        item = {"id": rid, "due": body[:240]}
        loc = None
        if actor:
            whole = cur.get(actor, "")
            pos = cur.get(f"{actor}.state.position") or (
                re.search(r"\bposition:\s*([^,}]+)", whole) or [None, ""])[1]
            loc = _where(pos, zones)
            side = re.sub(r"^R\d+:\s*", "", cur.get(f"{actor}.in_disorder", "")).strip() or (
                re.search(r"\bin_disorder:\s*(thrives|suffers|neither)", whole) or [None, None])[1]
            item["in_disorder"] = side or "unset — set once from role and drives (§13.1 ZONE)"
        elif ".track." in rid:
            loc = rid.split(".track.")[1].split(".")[0]
        if loc or actor:
            s, u = _layers(loc, zones) if loc else (None, None)
            item["zone"] = (f"{zones[loc]['name']} ({loc})" if loc in zones else
                            loc or "? — position names no recorded location")
            item["surface"], item["undercurrent"] = s, u
            if actor and item["in_disorder"] in ("thrives", "suffers", "neither"):
                item["zone_point"] = _zone_point(item["in_disorder"], s, u)
                if s is not None and s <= -3 and item["in_disorder"] == "suffers":
                    item["note"] = "surface −3: an institution's response cannot reach the zone"
        pts = [p for p in _points(body, anc) if p[0][0] == "d"]
        if pts:
            # a date-only due (no time given) is due all through its day
            past = [p for p in pts if p <= now or (p[0] == now[0] and p[1] == 1439)]
            fut = sorted(p for p in pts if p not in past)
            if past:
                if fut:
                    item["next"] = (f"day {fut[0][0][1]}" if fut[0][1] == 1439 else
                                    f"day {fut[0][0][1]} {fut[0][1] // 60:02d}:{fut[0][1] % 60:02d}")
                due_now.append((min(past), item))
            else:
                upcoming.append((fut[0], item))
        elif _EVENT.search(body):
            trigger.append(item)
        else:
            unread.append(item)
    # engine §14.2 BLOCKED and CANON BEAT: a blocked quest's trigger, and the `opens` of
    # each canon beat whose quest(s) are still blocked, wait on an event like any trigger
    def _status(qid):
        st = re.sub(r"^R\d+:\s*", "", cur.get(f"quests.{qid}.status", "")).strip()
        if not st:
            m = re.search(r"\bstatus:\s*(\w+)", cur.get(f"quests.{qid}", ""))
            st = m.group(1) if m else ((bg.get("quests") or {}).get(qid) or {}).get("status", "")
        return str(st).strip().lower()
    for qid, qd in sorted((bg.get("quests") or {}).items()):
        if isinstance(qd, dict) and qd.get("trigger") and _status(qid) == "blocked":
            trigger.append({"id": f"quests.{qid}.trigger", "due": str(qd["trigger"])[:240]})
    for beat, bd in (bg.get("canon_course") or {}).items():
        if not (isinstance(bd, dict) and bd.get("opens") and bd.get("quest")):
            continue
        qs = bd["quest"] if isinstance(bd["quest"], list) else [bd["quest"]]
        if qs and all(_status(str(q)) == "blocked" for q in qs):
            trigger.append({"id": f"canon_course.{beat}.opens", "due": str(bd["opens"])[:240]})
    due_now.sort(key=lambda x: x[0])
    upcoming.sort(key=lambda x: x[0])
    stamp = lambda p: (f"day {p[0][1]}" if p[1] == 1439 and p is not now
                       else f"day {p[0][1]} {p[1] // 60:02d}:{p[1] % 60:02d}")
    extra = _since(a, zones) if a.since_day is not None else None
    out = {"engine_version": ENGINE_VERSION, "now": stamp(now),
           "chain_through": last,
           "due_now": [dict(at=stamp(p), **i) for p, i in due_now],
           "next": [dict(at=stamp(p), **i) for p, i in upcoming[:a.ahead]],
           "on_trigger": trigger, "unread": unread,
           "note": "engine §13.2 FIRE: at its due a plan acts if its cause still "
                   "holds → resolve from state (uncertain → §13.1 ZONE, the zone_point for an "
                   "open or hidden act); cause gone → STOPPED or REPLAN; it reaches the PC only "
                   "by real channels (I5). on_trigger: check against what has happened; met → "
                   "it fires now."}
    if extra:
        out.update(extra)
    if not a.brief:
        return out
    def line(i, tag):
        z = ""
        if "zone" in i:
            sv = "?" if i["surface"] is None else f"{i['surface']:+d}" if i["surface"] else "0"
            uv = "" if not i["undercurrent"] else f" under {i['undercurrent']}"
            z = f" · {i['zone']} surface {sv}{uv}"
        if "in_disorder" in i:
            z += f" · {i['in_disorder']}"
        if "zone_point" in i:
            zp = i["zone_point"]
            f = lambda v: "?" if v is None else f"{v:+d}" if v else "0"
            z += f" → open {f(zp['open'])} / hidden {f(zp['hidden'])}"
        if i.get("note"):
            z += f" ({i['note']})"
        nx = f" · next {i['next']}" if i.get("next") else ""
        return f"{tag} {i.get('at', '')} {i['id']} :: {i['due']}{z}{nx}".replace("  ", " ")
    rows = [f"Dues at {out['now']}" + (f" (chain through R{last})" if last else "")]
    rows += [line(i, "DUE") for i in out["due_now"]] or ["DUE none"]
    rows += [line(i, "NEXT") for i in out["next"]]
    rows += [line(i, "TRIGGER") for i in trigger]
    rows += [line(i, "UNREAD") for i in unread]
    if extra:
        rows += [f"MONTH {m['day']} :: {m['check']}" for m in extra.get("months", [])]
        rows += [f"ENCOUNTER {e['at']} :: {e['line']}" for e in extra.get("encounters", [])]
        rows += [f"UNDERCURRENT :: {u}" for u in extra.get("undercurrent", [])]
    rows.append("At its due a plan acts if its cause still holds; TRIGGER: check against "
                "what has happened, met → fires now (engine §13.2 FIRE).")
    return "\n".join(rows)


CHAPTER_OWNERS = ("npcs", "factions", "quests", "development_threads",
                  "active_world_pressures", "locked_case_truths",
                  "rights_obligations", "locations")
_STAMP = re.compile(r"^R(\d+):\s*")


def _set_path(tree, rid, value):
    """Put value at a dotted path, creating maps; a scalar in the way moves under _value."""
    parts = rid.split(".")
    node = tree
    for part in parts[:-1]:
        if isinstance(node, list) and re.fullmatch(r"r0_(\d+)", part) \
                and 0 < int(part[3:]) <= len(node):
            node = node[int(part[3:]) - 1]
            continue
        if not isinstance(node, dict):
            return False
        nxt = node.get(part)
        if not isinstance(nxt, (dict, list)):
            node[part] = {} if nxt is None else {"_value": nxt}
        node = node[part]
    if isinstance(node, list) and re.fullmatch(r"r0_(\d+)", parts[-1]) \
            and 0 < int(parts[-1][3:]) <= len(node):
        node[int(parts[-1][3:]) - 1] = value
        return True
    if isinstance(node, list):   # a list item added by id (e.g. credit.hind_leg)
        if value not in node:
            node.append(value)
        return True
    if not isinstance(node, dict):
        return False
    old = node.get(parts[-1])
    if isinstance(old, dict) and isinstance(value, dict):
        old.update(value)
    elif isinstance(old, dict) and not isinstance(value, dict):
        old["_value"] = value
    else:
        node[parts[-1]] = value
    return True


def _del_path(tree, rid):
    parts = rid.split(".")
    node = tree
    for part in parts[:-1]:
        if not isinstance(node, dict) or part not in node:
            return False
        node = node[part]
    if isinstance(node, dict) and parts[-1] in node:
        del node[parts[-1]]
        return True
    return False


def _record_value(text):
    """A capsule record's content: a lone stamp is dropped and the rest parsed as YAML
    where it is a mapping or list; dated notes (`a | R12: b`) stay one string."""
    body = text or ""
    m = _STAMP.match(body)
    if m and " | R" not in body:
        body = body[m.end():]
        if body.lstrip().startswith(("{", "[")):
            try:
                import yaml
                v = yaml.safe_load(body)
                if isinstance(v, (dict, list)):
                    return v
            except Exception:
                pass
        return f"R{m.group(1)}: {body}"
    return body


def _readable_tree(path):
    """The readable save as a tree: every ```yaml block before the capsule, else the
    whole readable part; a part that will not parse is kept raw."""
    import yaml
    text = "\n".join(t for _, t in _capsule_split(path))
    blocks = re.findall(r"```ya?ml\n(.*?)```", text, re.S) or [text]
    tree, raw = {}, []
    for b in blocks:
        try:
            v = yaml.safe_load(b)
        except Exception:
            raw.append(b)
            continue
        if isinstance(v, dict):
            tree.update(v)
    if raw:
        tree["readable_unparsed"] = "\n".join(raw)
    return tree


def _status_of(v):
    t = json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else str(v)
    m = re.search(r'"?status"?\s*:\s*"?([^",}\]]+)', t)
    st = m.group(1) if m else ""
    if re.search(r"\b(dead|killed|died)\b", t, re.I) and not st:
        return "check: dead?"
    if _CLOSED.search(st) or re.search(r"\b(completed|failed|abandoned|retired)\b", st):
        return "closed"
    return "open" if st else "?"


def do_flatten(a):
    """Engine §16.8 step 2: the previous chapter's whole world as one tree.
    BACKGROUND under the capsule, retired paths removed, readable save on top."""
    import yaml
    bg = _bg_tree(a.background)
    model = _load_save(a.save, bg)
    tree = json.loads(json.dumps(bg, default=str))
    placed, conflicts = 0, list(model.report["unreadable"])
    for base, r in sorted(model.recs.items(), key=lambda kv: _seg_key(kv[0])):
        val = _deepcopy(r.value) if isinstance(r.value, (dict, list)) else r.value
        if _bg_get(tree, base) is not _MISS and isinstance(val, dict):
            _del_path(tree, base)   # the save holds the whole current record
        if _set_path(tree, base, val):
            placed += 1
        else:
            conflicts.append(f"{base} :: path blocked by a list or scalar")
    gone = 0
    for rid in model.retired:
        gone += _del_path(tree, rid)
    readable = _readable_tree(a.save)
    for k, v in readable.items():
        if k in ("world_state",) and isinstance(v, dict):
            tree.setdefault("world_state", {}).update(v)
        elif k not in ("round", "index", "language", "profile", "background_ref"):
            tree[k] = v
    out = {"engine_version": ENGINE_VERSION, "background": bg.get("background_id"),
           "save": a.save, "records_applied": placed, "retired_removed": gone}
    if conflicts:
        out["conflicts"] = conflicts
        out["conflict_note"] = "carry these by hand from the save's capsule"
    checklist = {}
    for owner in CHAPTER_OWNERS:
        recs = tree.get(owner)
        if isinstance(recs, dict) and recs:
            def st(v, owner=owner):
                g = _group(owner, v)
                if g is None:
                    return "open" if owner == "locations" else _status_of(v)
                return "closed" if g in ("closed", "departed", "resolved") else "open"
            checklist[owner] = {k: st(v) for k, v in recs.items()}
    idx = readable.get("index") if isinstance(readable.get("index"), dict) else {}
    known = {o: sorted(k for k in idx[o] if k in ids) for o, ids in checklist.items()
             if isinstance(idx.get(o), dict) and any(k in ids for k in idx[o])}
    group = lambda st: st if st in ("open", "closed") else "uncertain"
    out["summary"] = {o: {g: sum(group(st) == g for st in ids.values())
                          for g in ("open", "closed", "uncertain")}
                      for o, ids in checklist.items()}
    out["known_to_player"] = known
    if a.summary:
        out["uncertain"] = {o: {k: st for k, st in ids.items() if group(st) == "uncertain"}
                            for o, ids in checklist.items()}
    else:
        out["checklist"] = checklist
    out["sort_note"] = ("engine §16.8 SORT: closed → RECORD as a `chN:` line; open → CARRY; "
                        "RETIRE only what §8.1 RETIRE allows; unsure → CARRY; SHOW the RETIRE "
                        "list's known_to_player records before WRITE")

    if a.chapter:
        new = _bg_tree(a.chapter)
        hist = " ".join(str(x) for x in ((new.get("world_state") or {})
                                         .get("material_history") or []))
        unaccounted = []
        for owner, ids in checklist.items():
            have = new.get(owner) or {}
            for k in ids:
                if isinstance(have, dict) and k in have:
                    continue
                name = (tree[owner].get(k) or {}).get("name") \
                    if isinstance(tree[owner].get(k), dict) else None
                words = [k] + ([str(name)] if name else [])
                if any(re.search(re.escape(w), hist, re.I) for w in words):
                    continue
                unaccounted.append(f"{owner}.{k} ({ids[k]})")
        out["chapter_check"] = {
            "new_background": new.get("background_id"),
            "neither_carried_nor_recorded": unaccounted,
            "chapter_field": new.get("chapter") or "missing: add chapter {campaign, n, previous, end}",
            "note": "each listed id must be a retirement §8.1 allows; else carry it or add a chN: line"}
        out["valid"] = not unaccounted and bool(new.get("chapter"))

    flat = yaml.safe_dump(tree, allow_unicode=True, sort_keys=False, width=110)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(f"# FLAT WORLD — {bg.get('background_id')} + {a.save} (engine §16.8)\n"
                    "# working file for the chapter rebase; never loaded as a save\n" + flat)
        out["written_to"] = a.out
    elif not a.chapter and not a.summary:
        out["flat_yaml"] = flat
    return out


SURFACE_NAMES = {3: "Sanctuary", 2: "Secure", 1: "Calm", 0: "Ordinary", -1: "Uneasy",
                 -2: "Unstable", -3: "Collapsed"}
NERVE_NAMES = {3: "unshakeable", 2: "hardened", 1: "steady", 0: "ordinary", -1: "shaken",
               -2: "fraying", -3: "broken"}
# surface: occurs on 1d10 >= x, hostile on 1d10 <= y, size-die modifier (engine §13.3 SURFACE)
SURFACE_ROLL = {2: (10, 0, 0), 1: (10, 1, 0), 0: (9, 2, 0), -1: (8, 4, 0), -2: (7, 6, 1),
                -3: (6, 10, 2)}
DEPTH_OCCURS = {-1: 9, -2: 8, -3: 7}


def _size_place(n):
    return "low" if n <= 5 else "middle" if n <= 8 else "top" if n == 9 else "top + rare"


def _roll_surface(v):
    """Engine §13.3 SURFACE: one daypart's roll for a zone at surface v."""
    if not -3 <= v <= 3:
        raise InputError("surface must be -3..+3")
    name = SURFACE_NAMES[v]
    if v == 3:
        return ({"layer": "surface", "surface": v, "state": name, "occurs": False,
                 "note": "Sanctuary: no roll"}, f"Surface +3 ({name}) — no roll")
    occ_at, hostile_at, size_mod = SURFACE_ROLL[v]
    o = roll_spec("1d10")["dice"][0]
    out = {"layer": "surface", "surface": v, "state": name, "occurs_die": o,
           "occurs": o >= occ_at}
    line = f"Surface {v:+d} ({name}) — 1d10 {o}" if v else f"Surface 0 ({name}) — 1d10 {o}"
    if o >= occ_at:
        k = roll_spec("1d10")["dice"][0]
        kind = "hostile" if k <= hostile_at else "ordinary"
        sz = roll_spec("1d10")["dice"][0]
        place = "low" if v == 2 else _size_place(min(10, sz + size_mod))
        out.update({"kind_die": k, "kind": kind, "size_die": sz,
                    "size_modifier": size_mod, "band_place": place})
        line += (f" → encounter · kind 1d10 {k} → {kind} · size 1d10 {sz}"
                 f"{f' {size_mod:+d}' if size_mod else ''} → {place} of band")
    else:
        line += " → nothing"
    return out, line


def _roll_depth(d):
    """Engine §13.3 UNDERCURRENT: one contact roll at depth d."""
    if d not in DEPTH_OCCURS:
        raise InputError("depth must be -1, -2 or -3 (none never rolls)")
    o = roll_spec("1d10")["dice"][0]
    out = {"layer": "undercurrent", "depth": d, "occurs_die": o,
           "occurs": o >= DEPTH_OCCURS[d]}
    line = f"Undercurrent {d} — 1d10 {o}"
    if o >= DEPTH_OCCURS[d]:
        r = roll_spec("1d10")["dice"][0]
        t = r + abs(d)
        res = "sign" if t <= 6 else "brush" if t <= 9 else "incident" if t <= 11 else "hostile"
        out.update({"result_die": r, "result_total": t, "result": res,
                    "horror_check": res != "sign"})
        line += f" → 1d10 {r} +{abs(d)} = {t} → {res}"
        if res != "sign":
            line += " (horror check, §13.10)"
    else:
        line += " → nothing"
    return out, line


def do_encounter(a):
    """Engine §13.3: one zone's roll for one daypart. The GM picks the pool entry;
    this only rolls and reports."""
    if (a.surface is None) == (a.depth is None):
        raise InputError("pass exactly one of --surface (−3..+3) or --depth (−1..−3)")
    out, line = _roll_surface(a.surface) if a.surface is not None else _roll_depth(a.depth)
    if a.brief or a.lite:
        return line
    return {"engine_version": ENGINE_VERSION, **out}


DAYPARTS = ((0, "night"), (360, "morning"), (720, "afternoon"), (1080, "evening"))
MONTH_DAYS = 30


def _daypart_of(clock):
    return [n for start, n in DAYPARTS if clock >= start][-1]


def _since(a, zones):
    """Engine §13.2 ADVANCE for the stretch since --since-day/--since-clock: month
    rollovers (§13.4 monthly marks) and the PC zone's surface rolls, one per daypart
    begun in the stretch (--arrived: also the daypart the PC arrived in)."""
    sc = a.since_clock if a.since_clock is not None else 0
    if not 0 <= sc <= 1439:
        raise InputError("--since-clock must be 0..1439")
    t0, t1 = a.since_day * 1440 + sc, a.day * 1440 + a.clock
    if t0 > t1:
        raise InputError("--since is after now")
    res = {"since": f"day {a.since_day} {sc // 60:02d}:{sc % 60:02d}"}
    months = []
    for m in range(a.since_day // MONTH_DAYS + 1, a.day // MONTH_DAYS + 1):
        drift = sorted(f"{z['name']} ({k}) {z['surface']:+d}→{z['surface_baseline']:+d}"
                       for k, z in zones.items()
                       if isinstance(z.get("surface"), int) and isinstance(z.get("surface_baseline"), int)
                       and z["surface"] != z["surface_baseline"])
        bleed = sorted(f"{z['name']} ({k})" for k, z in zones.items()
                       if isinstance(z.get("undercurrent"), int) and z["undercurrent"] <= -2
                       and not z.get("cover"))
        months.append({"day": m * MONTH_DAYS,
                       "check": ("§13.4 monthly marks — drift 1 toward baseline where no "
                                 f"pressure touched the zone: {', '.join(drift) or 'none off baseline'}"
                                 f" · no-cover bleed, surface −1: {', '.join(bleed) or 'none'}")})
    res["months"] = months
    if a.pc_zone:
        if a.pc_zone not in zones:
            raise InputError(f"--pc-zone {a.pc_zone} is not a recorded location")
        z = a.pc_zone
        if zones[z].get("zone") and zones[z]["zone"] in zones:
            z = zones[z]["zone"]
        s_val, u_val = zones[z].get("surface"), zones[z].get("undercurrent") or 0
        parts = []
        if a.arrived:
            parts.append((a.since_day, _daypart_of(sc)))
        for day in range(a.since_day, a.day + 1):
            for start, name in DAYPARTS:
                if t0 < day * 1440 + start <= t1:
                    parts.append((day, name))
        enc = []
        for day, name in parts:
            at = f"day {day} {name}"
            if not isinstance(s_val, int):
                enc.append({"at": at, "zone": z, "line": f"{zones[z]['name']}: no surface "
                            "recorded — derive and commit it (§13.4), then roll"})
                continue
            o, ln = _roll_surface(s_val)
            enc.append({"at": at, "zone": z, **o, "line": f"{zones[z]['name']} — {ln}"})
        res["encounters"] = enc
        if u_val:
            res["undercurrent"] = [f"{zones[z]['name']} depth {u_val}, hours: "
                                   f"{zones[z].get('hours') or '?'}, sites: "
                                   f"{', '.join(zones[z].get('sites') or []) or '?'} — on contact "
                                   f"roll `encounter --depth {u_val}` (§13.3)"]
    return res


STEP_MARKS = {1: 3, 2: 5, 3: 6}   # boundary by its outer value (engine §13.4 TENSION)


def do_stability(a):
    """Engine §13.4 STABILITY: apply marks to one surface, undercurrent or nerve.
    The GM decides which marks an event earns (a pressure track's advance is one,
    engine §13.5); this does the arithmetic. Marks past a boundary stay in tension.
    A zone layer steps at most once a week (--stepped, --day); nerve has no cap."""
    lo, hi = (-3, 0) if a.layer == "undercurrent" else (-3, 3)
    for name, v in (("current", a.current), ("baseline", a.baseline)):
        if not lo <= v <= hi:
            raise InputError(f"{name} must be {lo}..{hi} for {a.layer}")
    zone = a.layer != "nerve"
    if zone and a.stepped is not None and a.day is None:
        raise InputError("--stepped needs --day (today's day_index)")
    t0 = a.tension
    t = t0 + a.marks
    cur, note, moved = a.current, None, []
    week_held = zone and a.stepped is not None and a.day - a.stepped < 7
    while t != 0:
        d = 1 if t > 0 else -1
        target = cur + d
        if not lo <= target <= hi:
            note = "at the end of the scale; tension holds"
            t = d * min(abs(t), STEP_MARKS[3])
            break
        need = STEP_MARKS[max(abs(cur), abs(target))]
        if abs(t) < need:
            break
        if d > 0 and target > a.baseline and not a.lasting:
            note = ("an improving act stops at baseline; a lasting cause moves baseline "
                    "instead (pass --lasting)")
            t = need
            break
        if zone and (week_held or moved):
            note = (f"zone layer already stepped this week (day {a.stepped}); marks wait in "
                    "tension" if week_held else "one step per zone layer per week; the rest "
                    "wait in tension")
            break
        cur, t = target, t - d * need
        moved.append(d)
    step = sum(moved)
    names = SURFACE_NAMES if a.layer == "surface" else NERVE_NAMES if a.layer == "nerve" else None
    label = (lambda v: names[v]) if names else (lambda v: "none" if v == 0 else f"depth {v}")
    sg = lambda v: f"{v:+d}" if v else "0"
    out = {"engine_version": ENGINE_VERSION, "layer": a.layer, "before": a.current,
           "after": cur, "state": label(cur), "tension": t, "stepped": bool(moved)}
    if zone and moved:
        out["record_stepped"] = a.day if a.day is not None else "today's day_index"
    if a.lasting and step > 0 and cur > a.baseline:
        out["baseline"] = cur
        out["baseline_note"] = "lasting cause: baseline moves with it"
    if note:
        out["note"] = note
    if a.layer == "nerve" and step:
        if step < 0 and cur in (-1, -2):
            out["condition_due"] = "add a lasting mind condition fitting what broke them (§10.5)"
        elif step < 0 and cur == -3:
            out["condition_due"] = "breakdown: a severe mind condition (§13.10 STEPS)"
        elif step > 0 and a.current in (-1, -2, -3):
            out["condition_due"] = "the condition of the step left may go (§13.10 STEPS)"
    if zone and moved:
        out["on_step"] = "check every pressure track on this zone and layer for an on_step at this value (§13.5)"
    if a.brief:
        mv = f"{sg(a.current)} → {sg(cur)} ({label(cur)})" if moved else f"{sg(cur)} ({label(cur)})"
        line = f"{a.layer.capitalize()} {mv} · tension {sg(t0)} {a.marks:+d} → {sg(t)}"
        if zone and moved:
            line += f" · record stepped: {out['record_stepped']}"
        if note:
            line += f" · {note}"
        if "condition_due" in out:
            line += f" · {out['condition_due']}"
        return line
    return out


SIZE_MULT = {"small": 0.5, "normal": 1, "large": 2, "huge": 4}


def do_vitals(a):
    """Maximums only. Whether an actor has MP at all is a Ledger decision."""
    if a.v < 1:
        raise InputError("V must be >= 1")
    if a.size not in SIZE_MULT:
        raise InputError("size must be small, normal, large or huge")
    hp = math.ceil((8 + 2 * a.v) * SIZE_MULT[a.size])
    out = {"engine_version": ENGINE_VERSION, "v": a.v, "size": a.size, "max_hp": hp}
    if a.mp_tier is not None:
        t = a.mp_tier.upper()
        if t not in TIER_BONUS:
            raise InputError("mp tier must be T1..T4")
        out["max_mp"] = 2 * a.v + 4 * TIER_BONUS[t]
    return out


def do_harm(a):
    """Apply one or more hits. Each hit loses its damage minus soak (minimum 0)."""
    if a.max < 1 or not 0 <= a.hp <= a.max:
        raise InputError("need 0 <= hp <= max and max >= 1")
    if (a.dice is None) == (a.amount is None):
        raise InputError("pass exactly one of --dice or --amount")
    if a.soak < 0 or a.hits < 1:
        raise InputError("soak must be >= 0 and hits >= 1")
    if a.amount is not None and a.amount < 0:
        raise InputError("amount must be >= 0")
    hp, hits, lasting, state = a.hp, [], False, "standing" if a.hp > 0 else "down"
    for _ in range(a.hits):
        if a.dice is not None:
            r = roll_spec(a.dice); raw, dice = r["sum"], r["dice"]
        else:
            raw, dice = a.amount, None
        dmg = max(0, raw - a.soak)
        before = hp
        if dmg and state == "down":
            state = "dead"
        hp = max(0, hp - dmg)
        if dmg * 2 >= a.max or (before > 0 and hp == 0):
            lasting = lasting or dmg > 0
        if hp == 0 and state == "standing":
            state = "down"
        hits.append({"dice": dice, "raw": raw, "soak": a.soak, "damage": dmg})
        if state == "dead":
            break
    if a.brief:
        who = f"{a.who} " if a.who else ""
        parts = []
        for h in hits:
            roll = (f"{a.dice} ({'+'.join(map(str, h['dice']))})" if h["dice"] is not None
                    else f"{h['raw']}")
            parts.append(f"{roll} − soak {h['soak']} = {h['damage']}")
        tag = {"down": " — down", "dead": " — dead"}.get(state, "")
        line = f"Damage: {' · '.join(parts)} | {who}HP {a.hp} → {hp}{tag}"
        if lasting and state != "dead":
            line += "\nLasting condition: add one to condition.conditions as {condition, source: body, home, effect} (§10.5)"
        return line
    return {"engine_version": ENGINE_VERSION, "hits": hits, "hp_before": a.hp,
            "hp": hp, "max_hp": a.max, "state": state, "lasting_condition": lasting}


def do_heal(a):
    if a.max < 1 or not 0 <= a.current <= a.max:
        raise InputError("need 0 <= current <= max and max >= 1")
    modes = [a.dice is not None, a.amount is not None, a.quarter, a.full]
    if sum(modes) != 1:
        raise InputError("pass exactly one of --dice, --amount, --quarter, --full")
    if a.full:
        gain, dice = a.max, None
    elif a.quarter:
        gain, dice = max(1, a.max // 4), None
    elif a.dice is not None:
        r = roll_spec(a.dice); gain, dice = r["sum"], r["dice"]
    else:
        if a.amount < 0:
            raise InputError("amount must be >= 0")
        gain, dice = a.amount, None
    new = min(a.max, a.current + gain)
    return {"engine_version": ENGINE_VERSION, "dice": dice, "restored": new - a.current,
            "current": new, "max": a.max}


def do_cast(a):
    t = a.tier.upper()
    if t not in TIER_BONUS:
        raise InputError("tier must be T1..T4")
    if a.mp < 0:
        raise InputError("mp must be >= 0")
    cost = 3 * TIER_BONUS[t]
    if a.mp < cost:
        return {"engine_version": ENGINE_VERSION, "cost": cost, "mp": a.mp, "cast": False,
                "note": "not enough MP — the power cannot be cast"}
    return {"engine_version": ENGINE_VERSION, "cost": cost, "mp": a.mp - cost, "cast": True}


def do_time(a):
    if a.day < 0:
        raise InputError("day_index must be >= 0")
    if not 0 <= a.clock <= 1439:
        raise InputError("clock_minutes must be 0..1439")
    if a.add < 0:
        raise InputError("added time must be >= 0")
    total = a.clock + a.add
    return {"engine_version": ENGINE_VERSION, "day_index": a.day + total // 1440,
            "clock_minutes": total % 1440,
            "hhmm": f"{(total % 1440)//60:02d}:{(total % 1440)%60:02d}",
            "days_rolled": total // 1440}


def main():
    ap = argparse.ArgumentParser(description="Stateless mechanics helper for NEW ENGINE v7")
    sp = ap.add_subparsers(dest="cmd", required=True)

    p = sp.add_parser("roll", help="roll NdM")
    p.add_argument("spec")

    p = sp.add_parser("check", help="2d10 + capability + tool vs a 1-20 difficulty",
                      formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""\
Numeric Challenge (--cmp + --challenge): base is always 10. Otherwise --capmod
and --base (the task's own 1-20 difficulty). Condition flags +1/+2/-1, each
category once. --brief: the roll lines, copied verbatim. --odds: the chance
only, no roll (engine §10.4).""")
    p.add_argument("--cmp", type=int, help="actor capability, with a numeric challenge")
    p.add_argument("--challenge", type=int, help="the task or opponent's challenge")
    p.add_argument("--capmod", type=int, help="absolute capability grade: -4,-2,0,+2,+4")
    p.add_argument("--base", type=int,
                   help="omit with a numeric challenge (always 10); otherwise required: "
                        "the task's own 1-20 difficulty")
    p.add_argument("--fit", type=int, default=0, help="tool fit -2..+2")
    p.add_argument("--condition", type=int, default=0, help="tool condition 0,-1,-2")
    p.add_argument("--forcemod", type=int, help="battle roll: ForceMod -3..+3 = own force "
                   "tier minus the enemy's, in ToolMod's place (engine §E)")
    for n in CONDITION_CATEGORIES:
        p.add_argument(f"--{n}", type=int, default=0,
                       help="+1 adverse, +2 severely adverse, -1 favourable")
    p.add_argument("--brief", action="store_true", help="print the §2.2 roll lines")
    p.add_argument("--lite", action="store_true", help="print the one-line lite roll line (§2.2 PROFILE)")
    p.add_argument("--basis", help="with --brief: short Difficulty basis")
    p.add_argument("--stakes", help="with --brief: <cost>/<reach>")
    p.add_argument("--tool-source", help="with --brief: what the nonzero ToolMod comes from")
    p.add_argument("--label", help="with --brief: whose roll, for a roll not the player's; "
                                   "with --odds: the action")
    p.add_argument("--odds", action="store_true",
                   help="print the chance of success only; roll nothing (engine §10.4)")
    p.add_argument("--on-failure", help="with --odds --brief: the cost on failure")

    p = sp.add_parser("xp", help="derive an award, or apply a known amount")
    p.add_argument("--level", type=int, required=True)
    p.add_argument("--xp", type=int, required=True)
    p.add_argument("--r", type=int, help="challenge reference")
    p.add_argument("--p", type=int, help="participant overall level")
    p.add_argument("--scope", choices=sorted(SCOPE))
    p.add_argument("--amount", type=int, help="apply an already-decided amount")

    p = sp.add_parser("accrue", help="evidence from one qualifying roll (no tier change)")
    p.add_argument("--cls", required=True)
    p.add_argument("--tier", required=True)
    p.add_argument("--challenge", type=int)
    p.add_argument("--personal-skill-level", type=int)
    p.add_argument("--difficulty", type=int, required=True, help="1..20")
    p.add_argument("--success", action="store_true")
    p.add_argument("--credited", type=int, default=0,
                   help="times this skill is already in growth_period.credited this period")

    p = sp.add_parser("boundary", help="resolve tiers and class at a growth boundary")
    p.add_argument("--cls", required=True)
    p.add_argument("--tier", required=True)
    p.add_argument("--evidence", type=int, required=True,
                   help="the skill's one evidence counter (engine §11)")
    p.add_argument("--class-source", action="store_true",
                   help="a valid class source was materially involved")

    p = sp.add_parser("merge", help="next save: previous save + GM-Δ chain (both parts)",
                      formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""\
Reads every GM-Δ block after the base save's round, in order, and writes the whole
save: Part A (readable) and Part B (capsule).
  +/~ <owner>.<id>[.<field>...]  applied INTO that record's tree: a map merges field by
                      field, a list item named by id is added, a value replaces;
                      the old value is kept under the record's _was (newest first)
                      and the round under _at; nothing is ever dropped
  -  <owner>.<id>     retired (moved to capsule.retired with its reason); a record
                      another record still links to is closed, never removed
  -  <owner>.<id>.<field>   that detail no longer holds (old value kept)
  player, world_state.time/location/environment, enabled_modules, narrative_theme,
  language, profile, index: written into Part A; player changes keep their past
  values in capsule.player_history
The capsule is sectioned by owner, open first: quests open/closed, rights open/
closed/records, npcs and factions present/departed, pressures running/resolved,
cases open/resolved, threads open/closed. Part A index: a quest's, right's or
thread's status is read from its record. Clock, money, location, rolls and notes
are refused as world_state.material_history (they are player.* or world_state.time
lines, or · notes). A replayed round voids the blocks it replaces; a round with no
block is a gap; an unreadable entry is degraded. A save in the older flat layout is
read as it is and written in the new one.""")
    p.add_argument("--base", help="the previous save; omit only with --background for a "
                   "campaign's first save")
    p.add_argument("--background", help="the campaign's BACKGROUND (records it holds and the "
                   "PC never touched stay there)")
    p.add_argument("--deltas", required=True,
                   help="file holding this chat's GM-Δ blocks, in order")
    p.add_argument("--out", help="write the whole save here")
    p.add_argument("--title", help="the save's title line (default: background id and round)")
    p.add_argument("--save-round", type=int, help="default: the last GM-Δ round")

    p = sp.add_parser("migrate", help="an older (flat) save → the sectioned layout, once",
                      formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""\
Applies the old records in round order: a field written after its whole record
replaces that field and the older value goes under _was. Per-round bookkeeping
kept as world_state.material_history (clock, money, location, notes) moves to
continuity_status.migrated_bookkeeping, kept for review. Part A index statuses
are read from the records. Nothing is dropped.""")
    p.add_argument("--save", required=True, help="the older save")
    p.add_argument("--background", required=True, help="its BACKGROUND")
    p.add_argument("--out", required=True, help="the migrated save")

    p = sp.add_parser("audit", help="save audit: each gap to put to the player (engine §16.3)",
                      formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""\
Run at save, after the GM's tracing (each round's narration against its GM-Δ lines).
  --against + --deltas  vouching: the save must equal the previous save + the GM-Δ
                        blocks since it; a value with no line behind it, or a line
                        that did not reach the save, is listed
  staleness             a plan, fact or index line naming a passed day as still to come;
                        pending words left on a closed record
  links                 a source_ref or ref pointing at a retired or missing record
  quest closes          completed/failed with no quest XP, or with its contract open
  index                 an index status that differs from its record
  dues                  overdue dues
Nothing is changed: the GM puts each gap to the player (add the line · not an event ·
still true · mark degraded).""")
    p.add_argument("--save", required=True, help="the save just built")
    p.add_argument("--background", required=True, help="its BACKGROUND")
    p.add_argument("--against", help="the previous save (for vouching)")
    p.add_argument("--deltas", help="the GM-Δ blocks since the previous save (for vouching)")
    p.add_argument("--brief", action="store_true", help="one line per gap")

    p = sp.add_parser("ask", help="open question: 2d10 + likelihood -> four answers")
    p.add_argument("--likelihood", type=int, required=True, help="-3..+3, each point a recorded fact; at most two facts per column, separated by ';'")
    p.add_argument("--for", dest="for_", help="with --brief: the facts for")
    p.add_argument("--against", help="with --brief: the facts against")
    p.add_argument("--label", help="with --brief: who or what answers")
    p.add_argument("--brief", action="store_true", help="print the §2.2 answer line")
    p.add_argument("--lite", action="store_true", help="print the one-line lite answer line (§2.2 PROFILE)")

    p = sp.add_parser("points", help="item points: spend, buy back with money, or resupply (engine §D)",
                      formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""\
Engine §D. Max from --rank (outcast 20 · commoner 40 · working_adult 60 ·
well_off 90 · elite 120) or --max. --spend N takes N if current allows, else
the spend fails and costs 0. Points never come back from rest: --buy N --price P
adds N (never above max) at P money each (BACKGROUND item_point_price) where
supplies are sold; --supplied refills to max at a place that supplies the PC
(home base, an ally's hold, a quartermaster). The GM decides whether the place
sells or supplies; this does the arithmetic.""")
    p.add_argument("--current", type=int, help="current points (default: full)")
    p.add_argument("--rank", help="social rank, sets max")
    p.add_argument("--max", type=int, help="max, when given directly")
    p.add_argument("--spend", type=int, help="cost to take")
    p.add_argument("--buy", type=int, help="points bought back with money")
    p.add_argument("--price", type=int, help="money per point (BACKGROUND item_point_price)")
    p.add_argument("--supplied", action="store_true", help="at a place that supplies the PC: to max")
    p.add_argument("--label", help="with --brief: what was bought")
    p.add_argument("--brief", action="store_true", help="one line to copy into the turn")

    p = sp.add_parser("validate", help="read check + capsule survival + readable lint",
                      formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""\
Every record reads; no duplicate ids; every retirement has a reason. --against:
each previous capsule id carried or retired, else invalid (silent loss); shrunk
records listed; readable_losses lists what the player block lost (advisory: each
needs its in-play cause). Readable lint: duplicate keys, enum values, actor
identity fields, lasting condition home + effect. valid: true = well-formed, no capsule id
dropped; not proof every change was recorded.""")
    p.add_argument("--file", required=True, help="the save to check")
    p.add_argument("--against", help="the previous save; every capsule id must be carried or retired")
    p.add_argument("--background", help="the BACKGROUND a delta capsule is relative to")

    p = sp.add_parser("flatten", help="chapter rebase: a chapter's whole world as one tree",
                      formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""\
Engine §16.8 step 2: the final save's capsule over its BACKGROUND (later stamps
win, retired paths removed), readable save on top, as one YAML tree; checklist
of every record by owner (open / closed / ?); summary counts; known_to_player =
records in the readable index (the only ones SHOW may list). --summary: uncertain
records instead of the checklist. --chapter <new BACKGROUND>: lists records
neither carried nor named in material_history (`chN:`); valid: true when none
remain and the chapter field is present.""")
    p.add_argument("--background", required=True, help="the chapter's BACKGROUND")
    p.add_argument("--save", required=True, help="the chapter's final save")
    p.add_argument("--out", help="write the flat world YAML here")
    p.add_argument("--chapter", help="the next chapter's BACKGROUND, to check carry/record")
    p.add_argument("--summary", action="store_true",
                   help="counts and uncertain records instead of the full checklist")

    p = sp.add_parser("dues", help="what is due now, next, and on a trigger (engine §13.2)",
                      formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""\
Engine §13.2 ADVANCE. Reads the BACKGROUND, the newest save (omit before the first
save) and, optionally, a file of the GM-Δ blocks since it, and lists every plan, pressure,
pending consequence and owed entry due at or before --day/--clock, the next few,
and those waiting on a trigger. Each actor's due shows its zone (from its position;
? when the position names no recorded location), the zone's surface and
undercurrent, its in_disorder and the §13.1 ZONE point for an open or a hidden act.
--since-day/--since-clock: the stretch since the last call — month rollovers
(every 30 days of day_index: §13.4 monthly marks) and, with --pc-zone, one surface
roll per daypart begun in it (night 00–06, morning 06–12, afternoon 12–18, evening
18–24; --arrived adds the daypart the PC arrived in). Rolls are GM-side: narrate only
what the PC meets. Each due is a check, never a delivery (engine §13.2 FIRE).""")
    p.add_argument("--background", required=True, help="the campaign's BACKGROUND")
    p.add_argument("--save", help="the newest save; omit before the first save")
    p.add_argument("--deltas", help="optional: file of every GM-Δ block since that save")
    p.add_argument("--day", type=int, required=True, help="world_state.time.day_index now")
    p.add_argument("--clock", type=int, required=True, help="clock_minutes now, 0..1439")
    p.add_argument("--ahead", type=int, default=5, help="how many upcoming dues to list")
    p.add_argument("--since-day", type=int, help="day_index at the last dues call")
    p.add_argument("--since-clock", type=int, help="clock_minutes at the last dues call")
    p.add_argument("--pc-zone", help="location id the PC spent the stretch in")
    p.add_argument("--arrived", action="store_true",
                   help="the PC entered --pc-zone at --since: roll that daypart too")
    p.add_argument("--brief", action="store_true", help="one line per due")

    p = sp.add_parser("time", help="clock and day rollover")
    p.add_argument("--day", type=int, required=True)
    p.add_argument("--clock", type=int, required=True)
    p.add_argument("--add", type=int, required=True)

    p = sp.add_parser("vitals", help="derived max HP and MP")
    p.add_argument("--v", type=int, required=True, help="overall level, or vitality value")
    p.add_argument("--size", default="normal", help="small | normal | large | huge")
    p.add_argument("--mp-tier", help="tier of the best MP-drawing skill, T1..T4")

    p = sp.add_parser("harm", help="apply damage hits to HP")
    p.add_argument("--hp", type=int, required=True)
    p.add_argument("--max", type=int, required=True)
    p.add_argument("--dice", help="damage dice per hit, e.g. 1d8")
    p.add_argument("--amount", type=int, help="fixed damage per hit")
    p.add_argument("--soak", type=int, default=0)
    p.add_argument("--hits", type=int, default=1)
    p.add_argument("--brief", action="store_true", help="print the §2.2 damage line")
    p.add_argument("--who", help="with --brief: whose HP")

    p = sp.add_parser("heal", help="restore HP or MP up to the maximum")
    p.add_argument("--current", type=int, required=True)
    p.add_argument("--max", type=int, required=True)
    p.add_argument("--dice")
    p.add_argument("--amount", type=int)
    p.add_argument("--quarter", action="store_true")
    p.add_argument("--full", action="store_true")

    p = sp.add_parser("encounter", help="one zone's surface or undercurrent roll for a daypart",
                      formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""\
Engine §13.3. --surface N (−3..+3): occurs, kind (hostile | ordinary), size die and
where in the challenge band it lands. --depth N (−1..−3): occurs, then sign · brush ·
incident · hostile; anything past sign brings a horror check. The GM picks the
pool entry.""")
    p.add_argument("--surface", type=int, help="zone surface, -3..+3")
    p.add_argument("--depth", type=int, help="zone undercurrent, -1..-3")
    p.add_argument("--brief", action="store_true", help="one line to copy into the turn")
    p.add_argument("--lite", action="store_true", help="same one line")

    p = sp.add_parser("stability", help="apply marks to a surface, undercurrent or nerve",
                      formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""\
Engine §13.4 STABILITY. Tension + marks; reaching the boundary's marks (0↔±1 3 ·
±1↔±2 5 · ±2↔±3 6) moves current one step and resets tension. Upward past
baseline needs --lasting (it then moves baseline too). Marks past a boundary stay
in tension. A zone layer steps once a week: pass --stepped (the day it last
stepped) and --day; record the day it reports. Nerve has no weekly cap.
A pressure track's advance is one mark, signed by its direction (engine §13.5).""")
    p.add_argument("--layer", required=True, choices=("surface", "undercurrent", "nerve"))
    p.add_argument("--current", type=int, required=True)
    p.add_argument("--baseline", type=int, required=True)
    p.add_argument("--tension", type=int, default=0)
    p.add_argument("--marks", type=int, required=True, help="signed total of this event's marks")
    p.add_argument("--lasting", action="store_true", help="a lasting cause: may pass baseline")
    p.add_argument("--stepped", type=int, help="zone layer: day_index it last stepped")
    p.add_argument("--day", type=int, help="zone layer: today's day_index")
    p.add_argument("--brief", action="store_true", help="one line to copy into the turn")

    p = sp.add_parser("cast", help="pay an MP-drawing power's cost")
    p.add_argument("--mp", type=int, required=True)
    p.add_argument("--tier", required=True)

    a = ap.parse_args()
    try:
        if a.cmd == "roll":
            out = {"engine_version": ENGINE_VERSION, **roll_spec(a.spec)}
        elif a.cmd == "check":
            out = do_check(a)
        elif a.cmd == "xp":
            out = do_xp(a)
        elif a.cmd == "accrue":
            out = do_accrue(a)
        elif a.cmd == "boundary":
            out = do_boundary(a)
        elif a.cmd == "ask":
            out = do_ask(a)
        elif a.cmd == "points":
            out = do_points(a)
        elif a.cmd == "merge":
            out = do_merge(a)
        elif a.cmd == "validate":
            out = do_validate(a)
        elif a.cmd == "migrate":
            out = do_migrate(a)
        elif a.cmd == "audit":
            out = do_audit(a)
        elif a.cmd == "time":
            out = do_time(a)
        elif a.cmd == "dues":
            out = do_dues(a)
        elif a.cmd == "flatten":
            out = do_flatten(a)
        elif a.cmd == "vitals":
            out = do_vitals(a)
        elif a.cmd == "harm":
            out = do_harm(a)
        elif a.cmd == "heal":
            out = do_heal(a)
        elif a.cmd == "encounter":
            out = do_encounter(a)
        elif a.cmd == "stability":
            out = do_stability(a)
        else:
            out = do_cast(a)
    except InputError as e:
        fail(str(e))
    print(out if isinstance(out, str) else json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()

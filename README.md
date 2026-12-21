# AI-GM-Engine — AI Game Master for solo RPG and text adventure / AI 跑团引擎

**Turn any chat AI into a Game Master (AI GM) that keeps track of things.**
Play a solo RPG or a text adventure in a plain chat window with ChatGPT,
Claude, DeepSeek or any chat AI that can run code. A rule set plus a
Python helper gives you real dice, written-down state and a world that
moves on its own. No app, no account, no install. If a phone or a PC can
reach a chat AI, it can run the game.

**AI 跑团引擎：** 让任何聊天 AI 变成能记住游戏状态的 AI GM（AI 主持人）。
在普通聊天窗口里玩单人跑团、文字冒险，ChatGPT、Claude、DeepSeek 都能用。
规则加一个 Python 辅助程序：真骰子、记录在案的状态、会自己运转的世界。
英文设计，可以全程用简体或繁体中文游玩。

**Play it / download:** https://west132.itch.io/ai-gm-engine ·
**Support:** GitHub Sponsors (link in the repo sidebar)

**[English ↓](#english) · [中文说明 ↓](#中文说明)**

> **The AI never invents the numbers.** Every roll, every calculation and
> every record merge goes through the Python helper. The AI narrates what
> the dice and the written state say — it does not decide them.

**Status:** v7 · 5 engine files · 8 written backgrounds · runs in a plain
chat on any AI that can run code (real campaigns tested on DeepSeek,
ChatGPT, Claude and Muse) · free under MIT.

---

## English

## Not an answer machine

In a fixed-story game, the GM hands out answers from a script: the story
exists before you sit down, and your job is to walk through it. This engine
is the opposite.

There is no script. A background fixes what is true at the start — the
people, the places, the pressures — and leaves how it ends open. The world
then runs on three rules, and if any other rule conflicts with them, the
other rule loses:

- **The world doesn't revolve around the player.** Things can be found,
  avoided, changed, missed, or lost for good. Nothing is guaranteed to
  reach you, and no storyline is protected.
- **Cause comes first.** Any hidden cause is decided before anything
  depends on it. The GM never makes up a reason after you've already
  found the clue.
- **Narration can't change the state.** The text describes what's already
  true. Saying something doesn't make it true.

So the clerk is still the same clerk after hundreds of rounds, the knife
is still in your pack, and the world keeps moving while you rest, travel,
or ignore it.

## Worlds that are true underneath

What sets the backgrounds apart is how they're built.
`BACKGROUND_TEMPLATE_v7.md` is a design method, not a form to fill in:

- **The truth is set first.** What really happened, what each NPC knows
  and wrongly believes, where every clue came from and what it does *not*
  prove, and what each person does if you never show up.
- **Your theory can be wrong, and that's a real outcome.** No NPC turns up
  to explain the answer, and the world never rearranges itself to fit your
  guess. Act on a false belief and you get its real consequences.
- **Misdirection uses only true clues.** There's no planted fake evidence
  and no final reveal. Real facts from separate events can still add up to
  a wrong explanation.
- **NPCs have their own lives.** Most aren't hiding a crime. They hide
  things for ordinary reasons: shame, love, money, fear. Some are
  wrongdoers, some are victims, and some just take their chance.
- **Fights, romance and factions have more than one side.** Winning the
  fight isn't winning the situation, two people can be living different
  love stories, and a faction's members don't all want what its leader
  wants.
- **No two mysteries have the same shape.** Dice pick which design
  principles a new world is built around, so it doesn't fall back on the
  same conspiracy every time.

You can ask the AI to build new worlds the same way.

## What you can do

- **Play in a plain chat.** Attach the files, say the starting words,
  play. The same set runs on any chat AI that can run code — on a phone
  or a PC, anything with a network connection to the AI.
- **Play a finished world, or bring your own.** 8 written backgrounds
  ship in the box; a template and a checking routine help you build more.
- **Trust the dice.** Rolls and arithmetic are computed by the helper,
  in the open. The GM cannot bend them to fit the story.
- **Leave and come back.** The GM saves every 10 rounds — a readable
  save plus a hidden capsule. A new chat with the save and its background
  continues exactly where you stopped.
- **Play long.** State is written down, not remembered by the model, so
  campaigns run to hundreds of rounds without the world quietly changing.
- **Play in your language.** English-designed; campaigns run in English
  or Chinese (Simplified or Traditional) — see Language support below.
- **Spend item points** when the story skipped the shopping: the rope
  was in your pack all along.
- **Fight real battles.** Armies are raised from a kingdom's population
  and rule, in unit types and tiers, on up to three fronts — the right
  troops on the right ground beat a bigger army.

## Play on the go

No console or gaming PC in reach? If your phone has a network connection
and a chat AI, you have the game: on a train, in a hotel room at night,
in a waiting room. Start once, then reopen the same chat the next evening
and carry on. The chat itself carries the campaign from night to night.
It needs a live connection to the AI, so it won't work on a plane or
anywhere offline.

## What it does not do

- **It does not invent numbers.** No roll, price, or outcome is made up
  in prose; the helper computes, the AI reports.
- **It does not decide for your character.** Your character's words and
  choices are yours. The GM runs everyone else.
- **It does not protect a storyline.** There is no plot armour — for
  you, for NPCs, or for the quest you liked.
- **It is not an app.** There is nothing to install and no server. It is
  a way to use a chat AI you already have — which also means it needs
  one that can run code.

## Who it is for

Players who want a solo campaign with real rules and a world that
pushes back, and who already use a chat AI.

**Good fit when**

- You want dice and state you can check, not a story that agrees with you.
- You want to play for tens or hundreds of rounds in one world.
- You want your own setting run properly, not just described.
- You play in Chinese and are tired of names and terms drifting between
  sessions — the backgrounds fix them.

**Not a fit when**

- You want a finished app with buttons — this is files and a chat window.
- Your model cannot run code; the dice need the helper.
- You want a fixed story with a guaranteed ending. This engine won't
  promise you one.

## What a session looks like

Round 0 of *Ashfall Hunter*, played exactly as the quick start below
describes (opening shortened):

> **6 October 2026, evening, 19:40 · Hale Workshop, Morrow Ward.**
> Steady rain. You were closing the workshop for the night. Nadia Voss
> is at the counter with a folder, her brother's badge, and a map. He
> vanished during a night maintenance call on 4 October. She plays you
> his voicemail, left 01:12 on 5 October: the lights went off after
> sign-out, someone is sending crews down when nobody should be there —
> and do not call his work. She has come to hire you to find him. You
> have not accepted, refused, or named a price.

Nothing in that scene is scripted past the background's opening state.
What Rin charges, where she looks first, and whether Eli is alive are
decided in play — by the player, the dice, and causes already fixed in
the background where the player can't see them.

## Starting a game

You need a model that can run code, because the dice and math go through
the Python helper.

1. Open a new chat.
2. Attach `NEW_ENGINE_v7.md`, `AI_RULES_v7.md`, `SAVE_TEMPLATE_v7.md`,
   `engine_math_v7.py` and **one** background from `written_background/`.
   If you're using a Project, put the files in the project's knowledge
   instead of the chat. The helper only needs to be there for the AI to
   run; it doesn't need to read it. The background template is only for
   making your own world, and the changelog only for old saves.
3. Send:

   > Load the engine files, start <background name>.

Only attach one background. The engine is about 97 KB and each background
is 95–140 KB, so this already takes a big bite out of the context window.
Bigger context models handle it better.

### Written backgrounds

- Ashfall Hunter
- Assassin's Creed Syndicate: London 1868
- Crusader Kings: Britain 867
- Cyberpunk RED: South Night City
- Monster Hunter: The Kagari Basin
- SCP: Omega-99
- The Witcher: Griffin Graduate (Toussaint)
- Skyrim: Dragonborn (use the v7 file; the v6.5 one is the old version)

Most backgrounds include Chinese translations, but the main text is
still in English. The Chinese fixes names and terms, so they don't come
out translated differently each time.

### Making your own world

Play one of the written backgrounds first so you know what a finished
one looks like. Then attach `BACKGROUND_TEMPLATE_v7.md` with the engine
files, tell the AI the basics (genre, tone, who you play, what the story
is about), and ask it to check its own design at least twice before you
start.

### Continuing a campaign

New chat, then attach:

- the engine files (skip if they're already in your Project)
- your save file
- the background that save belongs to

Send:

> Continue from this save.

The background is required. A save only holds what has changed since
Round 0.

If the save or background is from an older version, also attach
`CHANGELOG_NEW_ENGINE.md`. The GM uses it to bring the old file up to
date before play starts.

---

## During play

- **Saving.** The GM saves every 10 rounds and whenever you ask. It
  just does it, it won't ask first. If a save fails you can pick `retry`
  or `continue unsaved`. Unsaved gives you one more round, then it tries
  again.
- **Chapters.** If the background has chapter breaks, you'll get a
  choice: **continue as is** or **extend** into a new chapter. If you
  extend, the GM shows you what's being retired before it writes
  anything.
- **Full or lite.** At Round 0 the GM asks whether you want full or lite
  output. Lite is shorter prose, nothing else changes: same state, same
  rolls, same saves. You can switch later.
- **Item points.** If the GM skipped ahead and you didn't get the chance
  to buy rope or tip the doorman, spend item points: the rope was in
  your pack all along, or you tipped him last night. Your pool depends
  on who your character is (an ordinary working adult has 60). It never
  refills by resting: you buy points back with money where supplies are
  sold, or get topped up at a place that supplies you (your home base,
  an ally's hold). Nothing above Tier 2.
- **Battles.** When armies meet, it's not just numbers. Each unit has a
  type (spears, heavy foot, horse, archers and so on), a tier T1–T4
  (raw levy up to elite guard) and how it was raised (called-up levy,
  full-time army, hired, sworn). A battle runs in phases (scouting,
  missiles, the clash, the chase), on up to three fronts, and the right
  troops on the right ground beat a bigger army. How many troops a
  kingdom can raise comes from its population and how it's ruled, so an
  army never grows just because the GM wants a harder fight.
- **Out of character.** Start a message with `ps` to talk to the GM
  instead of acting in the game.

## FAQ

**Who rolls the dice?**
The Python helper, `engine_math_v7.py`, run by the AI. Every number in
the game — rolls, damage, money, XP, merges, checks — comes from it.

**Which AI can run it?**
Any chat model that can run code and hold the files in context. Real
campaigns have been run on DeepSeek, ChatGPT, Claude and Muse (see
Tested on). Bigger context windows run it better.

**What device do I need?**
Any phone or PC with a network connection. If it can reach the chat AI,
it can run the game — nothing is installed and nothing runs on the
device itself.

**Is it free?**
Yes — MIT. Fork it, change it, sell what you make with it. Your worlds
belong to you. If you want to support the work, GitHub Sponsors is open.

**Can I write my own background?**
Yes. Play a written one first, then use `BACKGROUND_TEMPLATE_v7.md` and
have the AI check its own design at least twice before Round 0.

**Is this a campaign or a character prompt?**
Neither. It's the layer underneath: you bring a world, the engine runs
it.

---

## Files

All files share one version number. Don't mix versions.

| File | Purpose |
|---|---|
| `NEW_ENGINE_v7.md` | The rules. Part 0 runs every turn, Part 1 sections open when something triggers them, Part 2 modules are on unless a background turns one off. |
| `BACKGROUND_TEMPLATE_v7.md` | Template for a world: setting, character, and everything that exists before Round 1. |
| `SAVE_TEMPLATE_v7.md` | Save format: a readable save plus a hidden capsule. |
| `AI_RULES_v7.md` | How the AI should run the engine in a chat. No game rules here, just discipline. |
| `engine_math_v7.py` | Dice, arithmetic, record merge and checks. It calculates; it never decides. |
| `CHANGELOG_NEW_ENGINE.md` | What changed over time, and how old saves and backgrounds are brought forward. Only needed for older files. |
| `written_background/` | Ready-to-play worlds (list above). |

---

## Reviewing the rules instead of playing

If you want an AI to review the spec, say so up front:

> Don't play. Review this as a spec.

The rules file opens with "I SIMULATE THE WORLD…", and without that line
some models just start playing. It's not an engine rule, just a tip.

---

## Tested on

| Model | Setting |
|---|---|
| DeepSeek | Deep Thinking |
| ChatGPT | 5.6, High |
| Claude | Opus 5.5, Medium |
| Muse | Wonder |

These are the ones I've run real campaigns on. Other models should work.

Use your strongest model for the first session, chapter rebases (§16.8),
and fixing GM mistakes (§16.7). A smaller one is fine for normal play
after that.

---
## Language support

AI-GM-Engine supports playing in Chinese as well as English.

You can play in:
- Simplified Chinese
- English

The engine rules and technical files are currently written in English.
However, the AI can run the campaign, narrate events, handle dialogue,
and communicate with the player in Chinese.

To play in Chinese, add this instruction when starting a game:

> Run the entire campaign in Simplified Chinese. All narration, dialogue, descriptions, notifications, and player-facing output must be in Simplified Chinese. Keep the engine rules and internal state consistent. Do not translate proper nouns or technical terms inconsistently.

For Traditional Chinese, replace Simplified Chinese with Traditional Chinese.

## License

MIT. Fork it, change it, sell what you make with it. Your worlds belong
to you.

---


## 中文说明

### 这是什么

AI-GM-Engine 是一个 AI 跑团引擎：一套规则加一个小型 Python 辅助程序，让聊天 AI 变成能牢牢记住游戏状态的 AI GM（AI 主持人）。适合单人跑团（solo RPG）和文字冒险（text adventure），在普通聊天窗口里就能玩，不用装 App，不用注册账号。手机或电脑只要能用聊天 AI，就能跑。

> **数字永远不由 AI 编。** 每次掷骰、每笔计算、每次记录合并都交给 Python 辅助程序。AI 只负责把骰子和记录的结果讲出来，不负责决定结果。

**现状：** v7 · 5 个引擎文件 · 8 个写好的背景 · 任何能运行代码的聊天 AI 都能跑（实际战役测试过 DeepSeek、ChatGPT、Claude 和 Muse）· MIT 协议，免费。

### 不是答案机器

固定剧本的游戏里，GM 照着剧本发答案：故事在你坐下之前就写好了，你只是走一遍。这个引擎正好相反。

没有剧本。背景只定下开局时的事实：有哪些人、哪些地方、哪些压力，结局留空。之后世界按三条规则运转，其他规则和它们冲突时，以这三条为准：

- **世界不围着玩家转。** 东西可能被找到、躲开、改变、错过，或者永远失去。没有什么保证会送到你面前，也没有哪条故事线受保护。
- **先有原因。** 任何隐藏的原因，都在有东西依赖它之前就定好。GM 不会等你找到线索之后再补一个理由。
- **叙述不能改变状态。** 文字只描述已经成立的事。说出来不等于就成真。

所以玩上几百回合，店员还是原来那个店员，刀也还在你包里；你休息、赶路或者不理它的时候，世界照样在动。

### 世界底下有真相

这些背景不一样的地方在于做法。`BACKGROUND_TEMPLATE_v7.md` 是一套设计方法，不是一张填空表：

- **真相先定好。** 到底发生了什么，每个 NPC 知道什么、误以为什么，每条线索从哪来、又证明不了什么，你要是一直不出现，每个人会怎么做。
- **你的推理可以是错的，这也算一种结局。** 不会有 NPC 跳出来讲答案，世界也不会为了迎合你的猜测重新安排。按错误的判断行动，就承担它真实的后果。
- **误导只用真线索。** 没有栽赃的假证据，也没有最后的大揭秘。几件互不相干的事留下的真实线索，凑在一起也可能指向错误的解释。
- **NPC 有自己的生活。** 大多数人没藏着什么罪行，藏东西的原因很普通：面子、感情、钱、害怕。有人是真凶，有人是受害者，有人只是趁机捞一把。
- **战斗、感情和势力都不止一面。** 打赢一仗不等于赢下局面；两个人可能各自谈着不同的恋爱；势力里的人想要的，不一定是首领想要的。
- **每个谜题的形状都不一样。** 新世界围绕哪些设计原则来建，由骰子决定，所以不会每次都落回同一种阴谋套路。

你也可以让 AI 用同一套方法做新世界。

### 你可以做什么

- **在普通聊天里玩。** 上传文件，发一句开局指令，就开始。同一套文件在任何能运行代码的聊天 AI 上都能跑，手机电脑都行。
- **玩现成的世界，或者带自己的世界来。** 附带 8 个写好的背景；还有模板和检查流程，帮你做新的。
- **骰子可以信。** 掷骰和计算由辅助程序公开完成，GM 不能为了剧情去改。
- **随时离开再回来。** GM 每 10 回合存档一次，包括一份可读存档和一个隐藏数据包。开新对话，上传存档和对应背景，就从停下的地方接着玩。
- **长期游玩。** 状态是写下来的，不靠模型记忆，所以战役能跑几百回合，世界也不会悄悄变样。
- **用你的语言玩。** 英文设计，战役可以用英文或中文（简体、繁体）进行，见下面“用中文玩”。
- **花物品点数补准备。** 剧情跳过了买东西的环节？绳子其实一直在你包里。
- **打真正的仗。** 军队按一个国家的人口和统治程度征召，分兵种和等级，最多三条战线；对的兵种放在对的地形上，能打赢人更多的军队。

### 出门在外也能玩

手边没有游戏机或电脑？只要手机能联网、有聊天 AI，就能玩：高铁上、酒店的晚上、候车室里。开一次局，第二天晚上打开同一个对话接着玩，对话本身就带着整个战役。必须连得上 AI，所以飞机上或任何没网络的地方玩不了。

### 它不做什么

- **不编数字。** 掷骰、价格、结果都不会在文字里随口编出来；辅助程序计算，AI 汇报。
- **不替你的角色做决定。** 你的角色说什么、选什么，由你决定。GM 只扮演其他所有人。
- **不保护故事线。** 没有主角光环：对你、对 NPC、对你喜欢的任务都一样。
- **不是 App。** 不用安装，没有服务器。它是用你已经在用的聊天 AI 来玩的方法，所以那个 AI 必须能运行代码。

### 适合谁

想要单人跑团、有真规则、世界会反过来给你压力，而且已经在用聊天 AI 的玩家。

**适合：**

- 你想要能核对的骰子和状态，而不是一个顺着你说的故事。
- 你想在同一个世界里玩几十、几百回合。
- 你想让自己的设定真正跑起来，而不只是被描述一遍。
- 你用中文玩，受够了名字和名词每次翻译都不一样：背景已经把它们固定下来。

**不适合：**

- 你想要一个有按钮的成品 App：这里只有文件和聊天窗口。
- 你的模型不能运行代码：骰子需要辅助程序。
- 你想要固定剧情和保证的结局：这个引擎不会给你这个承诺。

### 一局游戏是什么样子

《Ashfall Hunter》的第 0 回合，按下面的开始步骤实际游玩（开场有删减）：

> **2026 年 10 月 6 日，傍晚 19:40 · Morrow 区，Hale 工坊。**
> 雨一直下。你正准备收工关门。Nadia Voss 站在柜台前，带着一个文件夹、她哥哥的工牌和一张地图。他 10 月 4 日夜里出去做维修，之后就失踪了。她放了他 10 月 5 日 01:12 留的语音：签退之后灯全灭了，有人在不该有人的时候派工人下去，还有，别打电话给他单位。她是来雇你找他的。你还没答应，也没拒绝，也没开价。

这一幕除了背景的开局状态，没有任何内容是写好的。Rin 开价多少、先去哪里找、Eli 是不是还活着，都在游戏中决定：由玩家、骰子，以及背景里早已定好、玩家看不到的原因来决定。

### 开始游戏

模型必须能运行代码，因为掷骰和计算都交给 Python 辅助程序。

1. 开一个新对话。
2. 上传 `NEW_ENGINE_v7.md`、`AI_RULES_v7.md`、`SAVE_TEMPLATE_v7.md`、`engine_math_v7.py`，加上 `written_background/` 里的**一个**背景。用 Project 的话，把文件放进 Project 知识库，不要放在对话里。辅助程序只要上传给 AI 运行就行，不用让它读。背景模板只有自己做世界时才用，更新日志只有读旧存档时才用。
3. 发送：

   > Load the engine files, start <背景名称>.

背景只上传一个。引擎约 97 KB，每个背景 95–140 KB，光这些就占掉不少上下文。上下文越大的模型跑得越稳。

#### 写好的背景

- Ashfall Hunter
- Assassin's Creed Syndicate：伦敦 1868
- Crusader Kings：不列颠 867
- Cyberpunk RED：South Night City
- 怪物猎人：Kagari Basin
- SCP：Omega-99
- 巫师：狮鹫学派毕业生（陶森特）
- 天际：龙裔（用 v7 文件，v6.5 是旧版）

大多数背景附有中文翻译，但正文还是英文。中文固定了人名和名词，所以不会每次翻译都不一样。

#### 做你自己的世界

先玩一个写好的背景，看看完成的背景是什么样子。然后把 `BACKGROUND_TEMPLATE_v7.md` 和引擎文件一起上传，告诉 AI 基本设定（类型、基调、你扮演谁、故事讲什么），并让它在开局前至少自查两遍设计。

### 继续战役

开一个新对话，上传：

- 引擎文件（已经在 Project 里的可以跳过）
- 你的存档
- 这个存档对应的背景

发送：

> Continue from this save.

背景一定要上传，因为存档只记录第 0 回合之后的变化。存档或背景是旧版本的话，再加上 `CHANGELOG_NEW_ENGINE.md`，GM 会在开局前把旧文件升级到当前版本。

### 游戏中

- **存档。** GM 每 10 回合自动存档，你要求时也会存，不会先问你。存档失败时可以选 `retry`（重试）或 `continue unsaved`（不存档继续）。选不存档的话，可以再玩一回合，之后会重新尝试存档。
- **章节。** 背景如果分了章节，到时你可以选**照原样继续**，或**延伸**成新章节。选延伸的话，GM 会先列出哪些内容要收尾，再开始写新章节。
- **完整或精简。** 第 0 回合 GM 会问你要完整（full）还是精简（lite）输出。精简只是文字短一些，其他完全一样：状态、掷骰、存档都不变。之后随时可以切换。
- **物品点数（Item points）。** GM 跳过一段时间，你没来得及买绳子或给门卫塞小费？花物品点数补上就行：绳子本来就在你包里，或者小费昨晚已经给了。点数上限看你的角色身份（普通上班族 60 点）。休息**不会**回复点数：只能在卖补给的地方花钱买回来，或者在给你补给的地方补满（你的据点、盟友的地盘）。最高只能到 Tier 2。
- **军队作战。** 两军交战不只是比人数。每个部队有兵种（长矛、重步兵、骑兵、弓手等）、等级 T1–T4（从刚征来的农兵到精锐卫队），还有来源（征召兵、常备军、雇佣兵、宣誓亲兵）。战斗分阶段进行（侦察、远程、正面交锋、追击），最多分三条战线；对的兵种放在对的地形上，能打赢人更多的军队。一个国家能拉出多少兵，由它的人口和统治程度决定，GM 不会为了让仗更难打就凭空把敌军变大。
- **场外发言。** 消息开头加 `ps`，就是在跟 GM 说话，不算游戏里的行动。

### 常见问题

**谁来掷骰？**
Python 辅助程序 `engine_math_v7.py`，由 AI 运行。游戏里的每个数字（掷骰、伤害、金钱、经验、合并、检查）都来自它。

**哪些 AI 能跑？**
任何能运行代码、能装下这些文件的聊天模型。实际战役跑过 DeepSeek、ChatGPT、Claude 和 Muse（见“测试过的模型”）。上下文越大，跑得越好。

**需要什么设备？**
任何能联网的手机或电脑。能用聊天 AI 就能玩，设备上不用安装、也不运行任何东西。

**免费吗？**
免费，MIT 协议。可以 fork、修改，用它做的东西可以卖。你的世界归你。想支持的话，可以用 GitHub Sponsors。

**能自己写背景吗？**
能。先玩一个写好的，再用 `BACKGROUND_TEMPLATE_v7.md`，开局前让 AI 至少自查两遍设计。

**这是一个战役，还是一段角色提示词？**
都不是。它是底下那一层：你提供世界，引擎负责运行。

### 文件

所有文件共用同一个版本号，不要混用版本。

| 文件 | 用途 |
|---|---|
| `NEW_ENGINE_v7.md` | 规则本体。Part 0 每回合都运行，Part 1 的章节在触发时打开，Part 2 的模块默认开启，除非背景关掉。 |
| `BACKGROUND_TEMPLATE_v7.md` | 世界模板：设定、角色，以及第 1 回合之前就存在的一切。 |
| `SAVE_TEMPLATE_v7.md` | 存档格式：一份可读存档加一个隐藏数据包。 |
| `AI_RULES_v7.md` | AI 在聊天里怎么运行引擎。这里没有游戏规则，只有纪律。 |
| `engine_math_v7.py` | 掷骰、计算、记录合并和检查。它只计算，从不做决定。 |
| `CHANGELOG_NEW_ENGINE.md` | 历次更新内容，以及旧存档和旧背景怎么升级。只有旧文件才需要。 |
| `written_background/` | 可以直接玩的世界（列表见上）。 |

### 只审规则、不玩

想让 AI 审阅规则而不是开始游戏，要先说清楚：

> Don't play. Review this as a spec.

规则文件开头是“I SIMULATE THE WORLD…”，不加这句话的话，有些模型会直接开始玩。这不是引擎规则，只是个小提示。

### 测试过的模型

| 模型 | 设置 |
|---|---|
| DeepSeek | 深度思考 |
| ChatGPT | 5.6，High |
| Claude | Opus 5.5，Medium |
| Muse | Wonder |

这些是我实际跑过战役的模型，其他模型应该也能用。

第一局、章节重整（§16.8）和修正 GM 错误（§16.7）时，用你最强的模型。之后正常游玩，用小一点的模型也可以。

### 用中文玩

引擎规则和技术文件是英文的，但 AI 可以全程用中文跑团、叙述和对话。开局时加上这句：

> 整个战役使用简体中文进行。所有叙述、对话、描写、提示和面向玩家的输出都必须使用简体中文。保持引擎规则和内部状态一致。专有名词和术语的翻译要前后一致。

想玩繁体中文，把“简体中文”换成“繁體中文”就行。

### 许可

MIT。可以 fork、修改，用它做的东西可以卖。你的世界归你。

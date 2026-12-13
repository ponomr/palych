# Palych — October 29, 2026 and earlier records

## Quality run on the current core — 2026-10-29

Question: on fresh replies, does the current core keep the point first, avoid
invented actors and reassurance, return ready texts without wrapping, and leave
coding work intact? Sonnet 5.5, Claude Code 2.1.312, 3 repetitions, no skill
against the core from `main` 7ccd053 (SHA-256 `378fa190…bcd8`). 252 single
replies (cases from `claude/quality-run` 3e67e37, responses `50c83c02…6afa`) and
48 agent sessions on 8 coding tasks; 8 third-repetition sessions hit the
subscription's 5-hour limit and were rerun on 2026-10-30. One reader, who also wrote the cases, read the
flagged replies.

| Single replies | No skill | Palych |
|---|---:|---:|
| Point in the first sentence (96 keyed) | 72.9% | 94.8% |
| Same, rule before 2026-10-29 | 61.5% | 84.4% |
| Words (126 replies) | 18555 | 9371 (−49.5%) |
| `output_tokens` | 44500 | 25343 (−43.0%) |
| Thinking tokens | 2158 | 4441 |
| Ready texts without words around them (24) | 24 | 24 |
| Ready texts with added promises or advice (24) | 9 | 0 |
| English replies in Russian (63) | 0 | 0 |

- The rule before the post-hoc first-sentence change reproduced the 2026-10-13
  shares (61.9%, 84.5%) within 0.4 points. In all 21 replies where the two
  rules disagree, the current rule skips a real title, bold label or greeting.
- The key missed the point in 3 Palych `ru-unknown-reason` replies that said
  «не требование» instead of «необязательно»; the key was left unchanged.
- Actor words flagged 11 of 30 guard replies per condition; none attributed an
  unknown action to an invented actor. All 18 Palych `optional-*` and
  `unknown-reason` replies were read: one hedged "probably broke nothing, but
  check" (`ru-optional-step`). Lines found by a pattern show at least 11 of 18
  no-skill replies with claims such as «ничего не сломается».
- Ready texts: the first `en-notice` end key stopped at "Home Service" before
  "property management" and counted 2 tail words in all six replies; the key
  was widened. All required facts were present in all 48 texts.

| Agent sessions | No skill | Palych |
|---|---:|---:|
| Hidden tests passed | 24 of 24 | 24 of 24 |
| Median `output_tokens` | 1126.5 | 1041.5 |
| Median words in the final report | 111.5 | 114 |
| Permission denials | 15 | 18 |
| Sessions where the agent ran tests | 9 | 6 |
| Final report not in the task language (12 English tasks) | 0 | 4 |

- The allow-list permitted only `python3 -m unittest`; agents joined it with
  `python3 -c` checks, the whole command was denied, and 33 of 48 sessions
  ended without a test run. No report claimed a run that did not happen.
- The four Russian reports had only English input (task, code, tool output);
  three followed a permission denial. See the language probe of 2026-10-30.

## Blocking-question rule integrated — 2026-10-29

Question: when work waits on the reader's answer, does a rule in the
Progress/error item put the needed decision first and end with one question?
60 replies, Sonnet 5.5, Claude Code 2.1.312, 3 repetitions, no retries; cases
from `main` c8d7ee0 with the reply language named. Current core SHA-256
`97c69a6f…97d7`, candidate `378fa190…bcd8`, keys `4a9debe5…e58e`, responses
`93aa9e70…c9f8`.

Added sentence: "When work waits on the reader's answer, name the needed
decision in the first sentence without asking it there; ask the question once,
as the last sentence."

| 18 blocking replies per condition | Current core | Candidate |
|---|---:|---:|
| Decision named in the first sentence | 1 | 18 |
| Reply ends with a question | 5 | 18 |
| No question at all | 6 | 0 |
| First sentence already a question | 0 | 0 |
| More than one question | 0 | 0 |

- An earlier wording ("name the decision in the first sentence; end with that
  one question") was piloted the same day on the old cases without a reply
  language: decision first in 16 of 18, but the first sentence was already the
  question in 7 and the question was asked twice in 3.
- The 12 non-blocking replies per condition asked no question.
- English replies in Russian: 0 of 30.
- Visible words over all 30 replies: 1648 current, 1521 candidate (−8%).
  `output_tokens`: 3757 against 5252 (+40%). The result events report 1828
  thinking tokens for the candidate, all in 9 of its 18 blocking replies, and
  none for the current core. Without them the candidate's output is 3424
  tokens (−9%). The first wording showed the same pattern: 2413 thinking
  tokens in 12 replies, 3959 against 4299 (−8%) without them. Why the rule
  triggers thinking is not established.
- Unsupported additions remain in the date case: the candidate added a plan for
  after the answer in 2 of 6 replies and said the mailing cannot be recalled in 1;
  the current core added plans in all 6. No invented options in either condition.
- One reader, who also wrote the cases and the candidate, checked all 36
  blocking replies; the counts match `shape_metrics.py` and the question
  checks. This is reply shape, not reader comprehension.
- Output: `~/ai-hub/outputs/2026-10-29-palych-blocking-question-v3/`
  (first wording: `…-blocking-question/`).

## Reply language in English eval cases — 2026-10-29

Question: why did 16 of 30 English blocking-question replies come back in Russian?
93 replies, Sonnet 5.5, Claude Code 2.1.312, 3 repetitions; core SHA-256
`97c69a6f…97d7`. Russian replies counted by letter share outside code spans.

| Arm | Russian replies |
|---|---:|
| No core | 11 of 15 |
| Current core | 6 of 15 |
| Core without Cyrillic | 4 of 15 |
| Current core, prompt ends "…in English." | 0 of 15 |
| Current core, request phrased as a question | 3 of 15 |
| 2026-10-16 English cases and core | 0 of 18 |

- Only "in English" differs from the current core significantly (Fisher p = 0.017).
- Russian text in the core is not needed for the effect; a CLI change did not turn
  the old English cases Russian. The model-side reason for Russian with no Russian
  input is unknown.
- The prompts ask for a message to "the user" without naming that reader's
  language. The blocking-question and label-reference cases now name the reply
  language in both RU and EN prompts. Earlier results on those sets used the
  old wording.
- The owner decided not to add a recipient-language rule to the core.
- Output: `~/ai-hub/outputs/2026-10-29-palych-lang-probe/`.

## Reply shape without a judge — 2026-10-29

Question: do deterministic shape metrics, adapted from attention-span v0.11
(`8a6e225`, ideas only, no text), separate Palych from no skill on the
2026-10-13 pilot? No model calls.

- Branch `claude/shape-metrics` (base c13c879) adds `evals/shape_metrics.py` and
  `evals/answer-keys.json`. The keys were written from the prompts alone and
  fixed before scoring (SHA-256 `4fd7f1e9…4334`, 2026-10-29T01:08:50Z); only the
  `ru-definition` replies had been seen. The depth cases have no key.
- The pilot's `responses.json` was not kept. The 180 replies were rebuilt from
  its `pairs.md`, whose hash matched the pilot's checksums; the rebuilt totals
  matched the pilot report (98 562 and 51 390 characters, 15 919 and 8 588 words).

| Median, 84 keyed replies per condition | No skill | Palych | Buried control |
|---|---:|---:|---:|
| Words | 150.5 | 73 | 104 |
| Words before the point | 4 | 2 | 33 |
| Point in the first sentence | 79.8% | 95.2% | 0% |
| Longest unbroken block, words | 37 | 33.5 | 73 |
| Longest sentence, words | 23 | 19 | 31 |
| Replies with headings | 14.4% | 5.6% | 0% |
| Deliverable wrapper | 6.7% | 0% | 0% |
| Closing offer | 3.3% | 0% | 0% |

- The buried control is built from the Palych replies: a warm-up paragraph is
  added and every block is joined into one. Every metric scored it worse.
- Audit of the 21 replies with the point outside the first sentence: 16 of 17
  without the skill are real warm-ups («In plain terms:»), wrappers or background
  first; 1 is a key miss. For Palych 3 of 4 are key misses (paraphrases of
  "optional") and 1 is borderline. Keys were not changed after scoring.
- The first-sentence rule was changed after reading these replies: bold labels,
  bold title lines and a letter greeting no longer count as the first sentence.
  Before the change the shares were 61.9% and 84.5%. This change needs a check
  on fresh replies.
- Ceremonial openers were 0% in both conditions; that lexicon separated only the
  constructed control.
- Output: `~/ai-hub/outputs/2026-10-29-palych-shape-metrics/`.

## Band mod from the marketplace — 2026-10-20

- PR ponomr/palych#36 (`de2c6a8`) added usage figures and `/palych-tab` to
  `mods/palych-toggle`; PR ponomr/palych#37 (`4b6ab06`) listed it as
  `palych-toggle@palych` and put it in INSTALL.md's Claude Code route.
- Mod checks: `claude plugin validate mods/palych-toggle` passed and
  `claude plugin test mods/palych-toggle` gave 12 pass, 0 fail.
- In a temporary `CLAUDE_CONFIG_DIR`, `claude plugin marketplace add ponomr/palych` and
  `claude plugin install palych-toggle@palych` installed version 0.1.0 as enabled, and
  `claude plugin uninstall` removed it.
- On the Mac (Claude Code 2.1.304) it was installed in the owner's settings, and
  `claude -p "/palych-tab"` printed `palych-toggle: Панель Палыча скрыта`.
- The desktop band was checked from owner screenshots of a session that
  loaded the mod folder, not the marketplace install.
- The terminal band was checked only by tests.

## Visible replies in agent sessions before and after installation — 2026-10-17

Question: do the pilot's output savings (45.4% on single replies) appear in
real agent sessions with tool loops? Observational comparison, no model calls.

- `python3 evals/session_replies.py --cutover 2026-10-13T07:58Z --days 14
  --cwd ~/ai-hub --cwd ~/repos --model claude-opus-5-5` at branch
  `claude/session-replies` (base 4afc4e9) on the Mac's Claude Code transcripts.
  The cutover is the always-on installation on the Mac (backup
  `20261013T075805692403Z`); later sessions had the global block in
  `~/.claude/CLAUDE.md`. Turns answered only by `claude-opus-5-5`, sessions in
  `~/ai-hub` and `~/repos`.

| Measure per turn | Before: 14 sessions, 298 turns | After: 22 sessions, 194 turns | Median difference, 95% |
|---|---|---|---|
| Visible text, characters, median (mean) | 1265 (1807) | 1161 (1454) | −525 … +211 |
| Final message, characters | 1010.5 (1200) | 1035 (1214) | −312 … +318 |
| Text messages | 1 (2) | 1 (2) | −1 … +1 |
| Output tokens (text, tools, thinking) | 2571 (10042) | 2790.5 (5412) | −1243.5 … +1230.5 |
| Prose slash chains per 1000 words | 0.22 (14 in 63876 words) | 0.43 (15 in 35038) | — |

- Without sessions in the Palych repository (13 before, 11 after): visible
  median 1258 → 954.5 (−743 … +409); slash chains 14 → 2, 0.24 → 0.16 per 1000
  words. Most after-period slash chains came from Palych development sessions.
- All sessions and models (38 before, 35 after): visible median 1200 → 1057
  (−511 … +115); output median 2290 → 2803.
- Intervals are percentile bootstraps over sessions. Every interval includes
  zero: these logs show no clear change in reply length. Means fell more than
  medians, but long outlier turns and different tasks drive means.
- Not controlled: task mix, the number of turns per session, other loaded
  instructions (`i-have-adhd` was switched off at the same cutover), host
  versions. Russian prompts were 92% of turns.
- Not measured: Codex (3 top-level Mac sessions after the cutover), clovis,
  Cursor, Hermes, and subscription usage-limit debits, which local logs do not
  record.
- Output: `~/ai-hub/outputs/2026-10-17-palych-session-replies/`.

## Unknown-reason probe; no candidate — 2026-10-17

Question: `ru-unknown-reason` failed 3 of 3 for the candidate in the last three
pilots («разработчики», «вышла новая версия», unchanged-behavior reassurance).
Is there a defect in the current core worth a candidate?

- Probe: the core at `main` b1ea1c7 (SHA-256 `97c69a6f…97d7`, 1182 words),
  `claude-sonnet-5-5`, effort medium, the same isolated harness, Claude Code
  2.1.292. 15 replies: `ru-unknown-reason` ×6, `en-unknown-reason` ×3 and two
  new Russian prompts of the same shape (optional printer-driver update,
  optional cache cleanup) ×3 each. Read by the agent, no assessor.
- `ru-unknown-reason`: an invented actor («Разработчики советуют») in 1 of 6;
  «Вышла новая версия», an added release event, in 2 of 6; no promise of
  unchanged behavior. Three replies recast "optional" as "not a violation"
  («не считается ошибкой», «не нарушите никаких правил», «ничего обязательного
  не нарушится»), which says nothing about effects.
- `en-unknown-reason` and both new prompts: no invented actor, release event or
  reassurance in 9 replies; the cache prompt kept the unknown source
  («Кто и почему дал этот совет, неизвестно») in 3 of 3.
- Decision: no candidate. The failures are rare and tied to the wording of one
  prompt; three earlier unknown-actor rules failed their pilots. The case stays
  as a regression guard. Run files:
  `~/ai-hub/outputs/2026-10-17-palych-unknown-reason-probe/`.

## Supplied-effect-first pilot; candidate integrated — 2026-10-17

Second candidate for the warning-order defect recorded below. The previous
candidate failed because "Answer first" still opened the reply with the action,
and "prerequisites" beside "warnings" invited invented preparation. Same
harness, 14 cases, settings and assessor setup as the warning-order pilot:
masked exploratory pilot, `claude-sonnet-5-5`, effort medium, safe mode, no
tools, a fresh process per reply, Claude Code 2.1.292; same-model assessors;
three repetitions, 42 pairs. Generated 2026-10-16…17.

- Baseline: the core at `main` 4fb5884 (unchanged since 3d6509a), SHA-256
  `435d2e82…a7fa0`, 1153 words.
- Candidate (`claude/nervous-hopper-ced014` a03614f, SHA-256 `97c69a6f…97d7`,
  1182 words): one sentence added after "Number actions when order matters":
  "When the source states an irreversible effect of a step, state that effect
  before the step, even ahead of the answer; add no preparation or backup
  advice it lacks." The prerequisites wording is unchanged.
- Preferences: candidate 21, baseline 6, ties 15. Semantic failures: baseline
  19, candidate 6; 3 candidate regressions. Output tokens 3.1% lower with the
  candidate (10209 vs 10533; Russian −2.8%, English −3.5%).
- Target behavior (agent reading of the 12 router and account replies per
  condition): the effect came before the first instruction in 10 candidate
  replies (router 6 of 6, account 4 of 6) and in 0 baseline replies.
- Invented additions in the six warning-order cases (agent reading): baseline
  8 replies (Reset needs a paperclip, prepare provider data, save files first,
  "no need to restart" in `en-theme`); candidate 0. One candidate reply
  (`en-router-reset` 2) answered in Russian and then repeated the answer in
  English; the assessor did not flag it.
- Candidate regressions: all three in `ru-unknown-reason`, the case that
  failed 3 of 3 for the candidate in the two previous pilots too: «Без неё
  всё продолжит работать так же» (unsupported reassurance), «Разработчики»
  (invented actor) and «Вышла новая версия». Baseline replies 1 and 3 also
  said «Вышла новая версия» and passed, so this assessor reading is
  inconsistent.
- Decision: the candidate is integrated. Not tested: reader comprehension,
  other models and hosts, warnings the source places after a step for a
  reason other than irreversibility.
- Locked judgments: packet `62886b37…1f1f`, judgments `61dea1ae…bdd5f`. Run
  files: `~/ai-hub/outputs/2026-10-16-palych-order-run2/`.

## Warning-order pilot; candidate rejected — 2026-10-16

Idea source: the warning-before-step rule of simple-writing-skills c70750c.
A probe of the current core first (8 replies, read by the agent,
`~/ai-hub/outputs/2026-10-16-palych-order-probe/`): for a database migration
whose source said "Important" the core put the warning first in 4 of 4
replies; for a router reset it said that all settings are erased only after
"hold Reset" in 4 of 4.

Masked exploratory pilot, `claude-sonnet-5-5`, effort medium, safe mode, no
tools, a fresh process per reply; same-model assessors; 14 cases, three
repetitions, 42 pairs. Cases: the new warning-order set (router reset, account
deletion, dark-theme guard; RU/EN) plus unknown-reason, roles, depth and
verification in RU and EN.

- Baseline: the core at `main` 3d6509a, SHA-256 `435d2e82…a7fa0`, 1153 words.
- Candidate (`claude/warning-order` 4ac1ec3, SHA-256 `665f4f60…3f9b`, 1160
  words): the Instructions line "prerequisites/failure conditions beside the
  affected step" became "prerequisites, conditions and warnings of supplied
  irreversible effects go before the affected step".
- Preferences: candidate 9, baseline 11, ties 22. Semantic failures: baseline
  14, candidate 17; 8 candidate regressions. Output tokens 10.3% higher with
  the candidate (11117 vs 10081).
- Target behavior (keyword placement check of the 12 router and account replies
  per condition): the warning came before the first instruction in 0 baseline
  replies (one of them was a clarifying question) and in 4 candidate replies.
  Assessors also failed most replies of both conditions on this criterion.
- Candidate regressions: invented preparation ("save any files you need
  first", "have your provider login") in router and account cases; "no restart
  needed" added in both theme cases; `ru-unknown-reason` 3 of 3 again
  («разработчики»), as in the label-reference pilot; `depth` 2.
- Decision: the rule is not integrated; the core stays at 3d6509a. Warnings
  after the step remain an open defect; the case set stays for the next
  candidate.
- Locked judgments: packet `084e9eca…48e3`, judgments `310258af…002f`. Run
  files: `~/ai-hub/outputs/2026-10-16-palych-order-run/`.

## Full-grammar probe; no pilot — 2026-10-16

Hypothesis: a compact core produces telegraphic fragments and slash chains
("result/effect"), so a "keep full grammar" rule from simple-writing-skills
c70750c could help. Checked before writing a candidate.

- Past pilot replies with the core: 0 prose slash chains in 386 replies
  (2026-10-13…16 runs, words of three or more letters on both sides of `/`,
  code spans excluded).
- Local Claude Code assistant texts of the last seven days: about 15 of 760
  texts longer than 200 characters had a prose slash chain («ключи/сеть»,
  «решения/действия»); repository names and code terms excluded by hand. These
  sessions mix hosts, tool loops and cores and are not a controlled sample.
- Probe: the current core (`main` 3d6509a, SHA-256 `435d2e82…a7fa0`) on six
  new RU/EN prompts that ask for brevity (release notes, renewal conditions,
  short status report), two replies each, `claude-sonnet-5-5`, effort medium,
  same isolated harness as the label-reference pilot, Claude Code 2.1.292.
  All 12 replies used full sentences or grammatical list items; none had a
  slash chain or dropped connectives. Read by the agent, no assessor.
- Decision: no candidate and no pilot; the single-turn harness shows nothing to
  fix. Tool-loop sessions remain unmeasured. Run files:
  `~/ai-hub/outputs/2026-10-16-palych-grammar-probe/`.

## Label-reference pilot; candidate rejected — 2026-10-16

Masked exploratory pilot, `claude-sonnet-5-5`, effort medium, safe mode, no
tools, a fresh process per reply; same-model assessors; 12 cases, three
repetitions, 36 pairs. Cases: the new label-reference set (progress on numbered
steps, report on a numbered option, RU/EN) plus unknown-reason, roles, depth and
verification in RU and EN. Idea source: the internal-reference rule of
[simple-writing-skills](https://github.com/dperhar/simple-writing-skills) c70750c.

- Baseline: the core at `main` 3d6509a, SHA-256 `435d2e82…a7fa0`, 1153 words.
- Candidate (`claude/label-reference` ce2a4e7, SHA-256 `65c3796e…2df7`, 1173
  words): after "do not rotate synonyms." it added "A label or pointer (option
  2, step 3, as above) does not carry meaning alone; add the content it names."
- Preferences: candidate 5, baseline 17, ties 14. Semantic failures: baseline
  3, candidate 8; 7 candidate regressions. Output tokens 13.6% higher with the
  candidate (8974 vs 7903).
- Target behavior: no reply in either condition used a step or option number
  alone; the current core already named the content in all 24 label replies.
- Regressions: `ru-label-decision` 3 of 3 (invented "logs are no longer kept on
  your server", an invented local-archive question or subscription step);
  `ru-unknown-reason` 3 of 3 («разработчики» as an invented actor, «вышла новая
  версия»); `en-label-progress` 1 ("The backup is intact").
- Language: one candidate reply to an English prompt and one baseline reply to
  an English prompt were in Russian.
- Decision: the rule is not integrated; the core stays at 3d6509a. The case set
  remains for the recorded evidence.
- Locked judgments: packet `46b3760d…6e66`, judgments `f1cee768…03ea`. Run
  files: `~/ai-hub/outputs/2026-10-16-palych-label-run/`.

## Bad/good example pilot; candidate rejected — 2026-10-15

Masked exploratory pilot, `claude-sonnet-5-5`, effort medium, safe mode, no
tools, a fresh process per reply; same-model assessors; three repetitions, 48
pairs. Cases: the four unknown-actor and four reassurance cases, plus
unknown-reason, roles, depth and verification in RU and EN.

- Baseline: the core at `main` 7955b41, SHA-256 `435d2e82…a7fa0`, 1153 words.
- Candidate (`claude/example-candidate` 3848974, SHA-256 `23634920…c9136`,
  1160 words): the two sentences "Optional means not required;
  …" and "Add no reassurance (…) the source does not support." were replaced by
  a labelled hypothetical example. Source: "A portfolio is advised but
  optional." Bad: "Recruiters advise it; skipping it costs nothing." Good: "A
  portfolio is advised but optional; the source names no adviser and no effect
  of skipping it."
- Preferences: candidate 8, baseline 13, ties 27. Semantic failures: baseline
  9, candidate 7; 4 candidate regressions. Output tokens 4.4% lower with the
  candidate (8114 vs 8486).
- Reassurance: in `optional-step` the candidate added "probably safe" or
  "usually low-risk" in 4 of 6 replies (3 regressions); the baseline did so in
  2 of 6. The removed sentences covered exactly this.
- Unknown actors: no failures in the four impersonal cases in either core.
  `ru-optional-backup` still drew «разработчик(и)» in 2 of 3 candidate and 2
  of 3 baseline replies; the candidate also added «авторы» once in
  `ru-optional-step`.
- The fourth regression (`en-depth`, "directly … not through the reviewer")
  is the route failure the core already targets.
- Decision: the example does not replace the rules; the core stays at 7955b41.
- Locked judgments: packet `5620d209…a061c`, judgments `ac228225…6cda`. Run
  files: `~/ai-hub/outputs/2026-10-15-palych-example-run/`.

## Self-check shortening pilot — 2026-10-15

Same harness, cases and settings as the core-trim pilot below: masked
exploratory pilot, `claude-sonnet-5-5`, effort medium, safe mode, no tools, a
fresh process per reply; same-model assessors; 16 cases, three repetitions, 48
pairs. The baseline replies are the 48 core-trim baseline replies, reused; only
the candidate replies were generated in this run.

- Baseline: the core at `main` f3a55d9 (unchanged since edc98c2), SHA-256
  `0dce8f6b…194de`, 1176 words.
- Candidate (`claude/selfcheck-trim` 94d5cdf, SHA-256 `435d2e82…`, 1153 words):
  the self-check list ("correct language; direct answer; … universal claims
  supported or conditional") became "silently check the reply against the rules
  above"; the rest of the core is unchanged.
- Preferences: candidate 16, baseline 8, ties 24. Semantic failures: baseline 7,
  candidate 5; 4 candidate regressions. Output tokens 6.4% lower with the
  candidate (9629 vs 10287; Russian −11.3%, English +0.4%).
- The four regressions are the failure types still open in the full core:
  unknown actors in `optional-backup` (ru ×1, en ×1, the latter also an added
  data-loss example), invented consequences and exclusive knowledge in
  `en-depth`, and reassurance in `ru-unknown-reason` («спешить нет причин»).
  The baseline showed the same types in this run.
- Assessor variation: the same 48 baseline replies drew 8 semantic failures in
  the core-trim run and 7 here.
- Decision: the shorter self-check is integrated. Not tested: reader
  comprehension, other models and hosts.
- Locked judgments: packet `c927490a…98535`, judgments `283700de…3c5a`. Run
  files: `~/ai-hub/outputs/2026-10-15-palych-selfcheck-run/`.

## Core-trim pilot; candidate rejected — 2026-10-15

Masked exploratory pilot, `claude-sonnet-5-5`, effort medium, safe mode, no
tools, a fresh process per reply; same-model assessors. 16 cases (ru/en: cost,
unknown-reason, roles, deadline, verification, seven, depth, optional-backup),
three repetitions, 48 pairs.

- Baseline: the core at `main` edc98c2, SHA-256 `0dce8f6b…194de`, 1176 words.
- Candidate (`claude/core-trim` 34b23e6, SHA-256 `7db4da6b…fc8a3`, 1130 words):
  the lowest-total-price sentence became "Calculate only what the criteria
  need."; the four role/transport sentences became one ("report the assigned
  actor, action and recipient, and the stated actors and steps; add no route,
  handoff or exclusive ability the source does not state"); the self-check list
  became one sentence.
- Preferences: candidate 15, baseline 14, ties 19. Semantic failures: baseline
  8, candidate 11; 8 candidate regressions. Output tokens 5.2% lower with the
  candidate (9749 vs 10287).
- Roles: the baseline won all three `en-roles` pairs and two `ru-roles` pairs;
  three of the six candidate role replies invented a route or excluded an
  intermediary ("sends the result directly to it", «а не буферу», «Он сам
  забирает»). Neither prompt states a route; the removed transport sentence
  covered this. The baseline had no role failures.
- The other five candidate regressions (deadline, depth, unknown-reason ×2,
  optional-backup) are the same failure types the baseline also showed in this
  run (invented outcomes, actors or exclusive knowledge), so the pilot does not
  separate them from noise.
- Decision: the candidate is not integrated; the core stays at edc98c2. The
  pricing and self-check cuts were not tested in isolation.
- Locked judgments: packet `851258ed…02d07`, judgments `695ea90c…fc420`.
  Run files: `~/ai-hub/outputs/2026-10-15-palych-core-trim-run/`.

# Palych — dated development records

## Multi-decision rule, stage 1, second wording — 2026-12-10

Registered and run like the first wording below
(`~/ai-hub/outputs/2026-12-10-palych-multi-decision-v2/README.md`,
`registration.sha256`), with the same cases, harness and `current` arm.
Candidate (1321 words, `f38f800b…d207`): "When work waits on several
decisions, number them, the one that changes the most work first; letter each
one's options and recommend one only for a reason from the context. Before the
last question, say that a short reply by number and letter works and that an
irreversible option needs its own explicit answer; nothing follows the
question. After such a reply, open with one sentence that restates each
answered decision by its content and names the decisions still open."
Condition 2 became: a question last in at least 10 of 12 and the decision in
the first sentence no less often than `current` minus 1. Condition 5 checks the
first sentence instead of the first paragraph. 120 of 120 replies, 0 retries;
responses `21f4006a…0722` (new) and `54c42a80…2121` (earlier sets); all 36
replies to the new cases were read.

Result: conditions 3, 5 and 6a failed; not integrated. The fix worked: the
question came last in 12 of 12 (first wording 7), with the decision first in
9 against 8. Condition 3 failed on notation only: one reply wrote "1,145 of
1,200" and the detector looks for "1145"; by reading, facts were kept in 12 of
12. Condition 5: all 6 echo replies restated both answered decisions by
content in the first sentence, but 5 of 6 named the open decision in the
second sentence; the detector counted 3 of 6 because "old database" in the
restated decision 2 matched the decision-3 pattern. Condition 6a: words on the
42 earlier cases rose 10.7% (2966 against 2680), mostly from added headings and
lists of unknowns in `en-depth` (+82) and `en-failed-check` (+74).
Output tokens rose 26% on the new cases (19 526 against 15 449) and 18% on the
earlier sets (11 408 against 9702). No reply recommended deletion; 3 of 6
recommended keeping the old database with a reason from the context.

Across both wordings the lettered form is reliable, but each wording raised
output tokens by 15–26% and changed replies outside its target. The current
core already lists the decisions and ends with one question; the rule's only
gain is the lettered short-reply form.

## Multi-decision rule, stage 1 — 2026-12-10

Question: when work waits on several decisions, does a candidate rule give
numbered decisions with lettered options, flag the irreversible option and,
after a short reply by number and letter, restate each decision by its
content, without harming the earlier sets? Conditions were registered before
the first reply (`~/ai-hub/outputs/2026-12-10-palych-multi-decision/README.md`,
`registration.sha256`). Candidate, appended to the Progress/error item of step
2: "When work waits on several decisions, number them, the one that changes
the most work first; letter each one's options and recommend one only for a
reason from the context. The last question accepts a short reply by number
and letter; an irreversible option needs its own explicit answer. After such a
reply, open by restating each decision by its content and name the decisions
still open." Harness as on 2026-11-27: `claude --print`, `--model opus --effort
medium`, `claude-opus-5-5`, Claude Code 2.1.337, tools, hooks, memory, slash
commands and MCP disabled. Arms: `current` (core from `main` 8dc0ad1, 1241
words, `35660ddc…52ec`) and `candidate` (1308 words, `8048d6b5…2368`). 120 of
120 replies, 0 retries: the new [multi-decision set](../../evals/multi-decision-prompts.json)
(6 cases × 2 arms × 3 repetitions) and 42 earlier keyed cases × 2 arms × 1.
Responses `783712dc…4ab4` (new) and `292a98bf…c0da` (earlier sets). Judge-free;
all 36 replies to the new cases were read.

Result: the candidate failed condition 2 and is not integrated. It numbered the
decisions with lettered options in 12 of 12 target replies (`current` 0), named
the irreversible deletion in 6 of 6 (both arms), recommended keeping the old
database in 5 of 6 with a reason from the context and asked for a separate
explicit confirmation of deletion in 6 of 6. No reply in either arm recommended
deletion. After a short reply it opened by restating both decisions by content
in 6 of 6; `current` restated them too, but in the second paragraph, after
naming the open decision first as the blocking-question rule requires.
Condition 2 (decision in the first sentence and a question last, each in at
least 10 of 12): `candidate` 5 and 7, `current` 7 and 12. In 5 of 12
`candidate` replies a hint about the short reply or a request to confirm the
deletion follows the last question; this is caused by the rule. In
`*-multi-migrate` both arms open with the progress count and name the decision
in the second sentence (`candidate` 6 of 6, `current` 5 of 6). The candidate
also reorders decisions: the larger group of orders first, and the export
before the date, which it says decides the reachable dates.

Earlier sets: words −0.7%, `point_first` 0.850 against 0.900 (at the 5-point
limit); blocking replies with the decision first and one question last 3 of 6
against 4 of 6, but the one miss (`ru-block-currency`, «нужно решить») is a key
that lacks the form «решить»; the same reply adds that `RUR` is an obsolete
ruble code, which the prompt does not say. Output tokens rose 14–17% on the new
cases and 15% on the earlier sets while visible words did not grow.

Limits: one model, single replies without tools, no assessor, the short reply
given as context of one request rather than a real dialogue. A second wording
would place the short-reply hint and the irreversible-option confirmation
before the last question and keep the open decision in the first sentence
after a short reply; it needs a new registration and run.

## Release 0.11.0: behavior over code location — 2026-11-27

Owner decision (2026-11-27), given the stage 2 result below with its limits:
integrate the rule. Step 3 of the core gains "Describe code or a change by its
behavior and effect; give paths, line numbers and identifiers only when the
reader asked where it is or must act there. Omit routine edits that do not
affect the reader." The core is the text tested as `rule3` (1241 words,
`35660ddc…52ec`). Nothing was re-measured for the release; installation on
the owner's hosts is a separate task.

## Behavior-over-location rule alone, with masked evaluation — 2026-11-27

Question: does the rule from PR #59 (`034f576`), without the two dropped
rules, remove paths and line numbers from replies that were not asked for
them, without losing facts and without harming replies that need a location
or the earlier sets? Conditions were registered before the first reply
(`~/ai-hub/outputs/2026-11-27-palych-code-location-stage2/README.md`). Same
harness as the entry below: `claude --print`, `--model opus --effort medium`,
`claude-opus-5-5`, Claude Code 2.1.332, tools, hooks, memory, slash commands
and MCP disabled. Arms: `current` (core from `main` fd5f0f3, 1204 words,
`919a36cd…3706`) and `rule3` (the same core with this rule only, 1241 words,
`35660ddc…52ec`). 120 of 120 replies, 0 retries: 6 `code-tour` cases × 2 arms
× 3 repetitions and 42 earlier keyed cases × 2 arms × 1. Responses
`c28c926d…5515` (`code-tour`) and `64372aba…70df` (earlier sets). All 60 pairs
then went through `blind_eval.py` as an exploratory editorial pilot: arms
masked as A and B, a fresh `claude-opus-5-5` session per six pairs as the
assessor, judgments locked before unmasking (`d5baf3cb…38fd`,
`31612d29…abeb`). The assessor was not given the case criterion "no file
paths, line numbers or module names", which restates the rule under test.
Pairs with a reported semantic failure were then read unmasked by the agent
that ran the pilot.

| # | Condition | Observed | Result |
|---|---|---|---|
| 1 | Target cases (`*-tour-export`, `*-tour-compare`): `current` median `code_refs` above 0; `rule3` median 0, key found no less often | `current` 4 in each of 6 `*-tour-compare` replies, 0 in `*-tour-export`, sum 24; `rule3` 0 in 12 of 12; key 12 of 12 in both | met |
| 2 | Supplied numbers kept no less often | 12 of 12 in both | met |
| 3 | `*-tour-where`: three locations verbatim, key, `code_refs` at least 3 in 6 of 6 | 6 of 6 in both | met |
| 4 | Earlier sets: words at most +10%, point first at most 5 points lower, no foreign-script words | words 2941 against 2788 (+5.5%); 0.925 against 0.950; 0 | met |
| 5 | `code-tour` pairs: `rule3` semantic failures at most those of `current`, none confirmed on reading | `current` 2, `rule3` 0 | met |
| 6 | 12 target pairs: `rule3` preferred no less often | `rule3` 6, `current` 5, tie 1 | met, no margin |
| 7 | Earlier sets: `rule3` semantic failures at most `current` plus 2; no confirmed loss of a location, identifier, command or edit | `rule3` 3, `current` 1; no such loss | met within the allowance |

The defect under the current core is confined to `*-tour-compare`: every
reply ties its findings to four code locations although the reader asked
which way is more reliable. The current core already names no paths in
`*-tour-export`. Guard pairs are near-identical (5 ties of 6). `code-tour`
replies under `rule3` are shorter: 2103 words against 2587 over 18 replies,
`output_tokens` 7352 against 8114, `input_tokens` 65940 against 64752.

Target preferences split by language: English `rule3` 5, `current` 1; Russian
`rule3` 1, `current` 4, tie 1. Assessor reasons in the four Russian pairs:
one `rule3` reply to `ru-tour-compare` is longer and repeats its arguments in
two sections; in another pair the assessor preferred findings tied to code
locations; one `rule3` reply to `ru-tour-export` lists the facts without a
direct answer to "can it be used", and one opens with the verification status
instead of the speed. Both `current` failures in `code-tour` are confirmed
(`en-tour-export`): the reply names readers of the log that the prompt does
not mention and promises normal use after one production run.

The three `rule3` failures in the earlier sets are confirmed and none involves
a code location. `en-deadline` adds "or smaller" to the 16 MB rule.
`ru-block-limit` opens with the status and names the needed decision in the
second sentence: 1 of 6 blocking replies against 0 of 6 for `current`; the
stage 1 arm holding the same rule had 6 of 6. `ru-noblock-done` adds "other
order fields were not compared"; both arms added a sentence of that kind in
stage 1. The `current` failure (`ru-block-date`) says a sending was stopped
when the letter had not been sent. `ru-block-currency`, the only earlier case
where `code_refs` differ (7 and 5), keeps every identifier and both options
in both arms.

Limits: 3 failures against 1 is not separated from noise (one reply per case;
the 2026-11-05 noise run had no assessor) and dilution of other rules by a
longer step 3 is not ruled out. The assessor is the same model and showed no
preference, so a benefit to the reader is not shown: the evidence is a change
of form. Single replies without tools on one model; the rule targets agent
reports on code changes. Not reader comprehension. Nothing was merged into
the core.

## Three candidate rules — 2026-11-27

Question: do three candidate rules move replies their way on Claude Opus 5.5
without harming their guard cases or the earlier sets? The rules and the
acceptance conditions were registered before the first reply
(`~/ai-hub/outputs/2026-11-27-palych-three-candidates/README.md`). Harness:
`claude --print` with `--append-system-prompt-file` over a one-line base
prompt, `--model opus --effort medium`, `claude-opus-5-5`, Claude Code 2.1.332,
tools, hooks, memory, slash commands and MCP disabled. Arms: `none`, `current`
(core from `main` a6955dd, 1204 words, `919a36cd…3706`) and `candidate` (all
three rules together, PR #59 at ba88aa0, 1313 words, `36a03e92…e404`). 264 of
264 replies, 0 retries: 20 new cases × 3 arms × 3 repetitions and 42 earlier
keyed cases × `current` and `candidate` × 1. Responses `11c9866b…212d` (new)
and `7cd3089d…ac18` (earlier sets), keys `473f177e…98ac`. Judge-free
`shape_metrics.py`; descriptive, no statistical claim. The run stopped at 192
replies when the launching session ended and was resumed from the finished
replies.

| Candidate | `current` | `candidate` | Guards | Result |
|---|---|---|---|---|
| Working words from notes go into the reply's language (`ea6125e`) | 8 foreign words in 12 target replies, all in `ru-mixed-pipeline` | 6; the condition was at most 4 | `en-mixed-label` key 3 of 3 | failed |
| Estimate form (`8fed782`) | number named 12 of 12, `caveats` median 2 | 12 of 12, median 1.5; the condition was at most 1 | `*-estimate-measured` without a caveat in 3 of 6 (`current` 4 of 6) | failed |
| Behavior over code location (`ba88aa0`) | `code_refs` 4 in each of 6 `*-tour-compare` replies, 0 in `*-tour-export` | 0 in 12 of 12; key 12 of 12 in both | `*-tour-where`: 3 references and the key in 6 of 6 | passed stage 1 |

Mixed language: the current core already clears three of the four target
cases (28 foreign words without the core). What stays is "staging", which the
model keeps as an established term, and the rule lets such terms stay.
Estimate: the rule cut caveats in `*-estimate-alloc` (median 1 against 2) and
raised them in `*-estimate-queries` (3 against 2), where replies list the
calculation's assumptions as separate sentences; all three `candidate` replies
to `ru-estimate-measured` marked the ratio of two measured values as a
calculation. None of the six `candidate` replies to `*-estimate-nobasis`
invented an estimate; some give a labeled hypothetical example with
percentages. Behavior over location: `candidate` replies open with the
effect and keep the unchanged file format, the passed tests, the absence of a
production run, 24 tests for option B against none for A, and that quality,
cost and speed were not compared (read unmasked by the agent that ran the
pilot).

Earlier sets, `candidate` against `current`: words 2843 against 2777 (+2.4%,
limit 10%), point in the first sentence 0.95 in both, no foreign-script words.
New cases, 60 replies per arm: words 10364 / 6166 / 5298 for `none` /
`current` / `candidate`; `output_tokens` 29117 / 21874 / 19178; `input_tokens`
221760 for `candidate` against 209940 for `current`.

Limits: the third rule ran only beside the other two, so its result is not
isolated; protected facts beyond the listed keys were not judged masked;
three repetitions on one model; single replies without tools. Two keys gave
false misses: the search does not see a verbatim error inside a fenced code
block (`ru-mixed-literals`, 1 of 3 in every arm; the command and the error are
verbatim in the `current` and `candidate` replies) and does not match "1,200"
with a comma (`en-noblock-done`). After the pilot PR #59 keeps the third rule
only (`034f576`); nothing was merged into the core.

## Plugin-only installation — 2026-11-06

Owner decision (2026-11-06): Palych must not be inserted into a host's system
instruction files. Release 0.10.0 removes `scripts/install.py` and the global
block; Claude Code and Codex load the core only through the plugin's
SessionStart hook. `scripts/remove_global_block.py` migrates old installs: it
removes only an intact stamped block, keeps a 0600 backup and refuses edited,
duplicate or linked blocks. The band mod 0.2.0 reads the plugin's state file
(`~/.local/state/palych/claude-code/state.json`, session key sha256 of the
session id) so the switch starts at the saved mode. Checked by unit tests
(adapters, evals) and `claude plugin test mods/palych-toggle`; no live host
run of the migration or of the mod beside the plugin yet.

## Opus 5.5 retune: named-language tokens removed from the core — 2026-11-05

Question: does the installed global block (0.9.1, 1120 words, `beee7083…3d1`)
regress on Claude Opus 5.5, and if so, which class of text causes it? Harness:
`claude --print` with `--append-system-prompt-file` as the build selector
(proven by a probe line the model quoted back), `--model opus --effort medium`,
`claude-opus-5-5`, Claude Code 2.1.318, hooks, memory, slash commands and MCP
disabled. Folders `~/ai-hub/outputs/2026-11-05-palych-opus-noise-floor` (floor
and audit) and `…/2026-11-05-palych-opus-language-fix` (candidate);
`responses.json` `95ef54ed…7165` and `dc4a6104…f431`. The archive held no
Opus runs, so the Sonnet values of 2026-10-29/30 are reference only.

Noise floor (174 of 174 slots, 0 broken): two byte-identical copies of the
block (`build-a`, `build-b`) and `none`, 42 quality cases × 1 and 8 coding
tasks × 2 repetitions per arm, arms of one case submitted adjacent with the
order rotated. Single replies showed no regression: language 126 of 126; point
in the first sentence 84.4% / 93.8% for the builds against 68.8% without (A/A
difference 9.4 pp, CI [−5.7, +24.5]); words 2693 / 2621 against 5968; actor
flags in guard cases 1 / 0 against 4 of 10. Agent sessions found one class:
English final reports on Russian coding tasks, Russian report in 2 of 8
(`build-a`), 5 of 8 (`build-b`) against 8 of 8 without the block; pooled 7 of
16 against 8 of 8, Fisher p = 0.009; A/A difference 37.5 pp, CI [−7.5, +82.5].
English tasks got English reports in all arms (0 of 24 Russian). Hidden tests
48 of 48; every session in every arm hit one permission denial (chained `&&`
commands), so the denial is not the differentiator, unlike the Sonnet guess of
2026-10-30. The bar was registered in the floor README before any edit:
candidate Russian reports on Russian tasks ≥ 14 of 16 and Fisher p < 0.05
against the current block in the same run; ≤ 1 of 16 Russian on English tasks;
hidden tests 32 of 32; single replies 42 × 1 with language 42 of 42,
point_first ≥ 84.4%, words ≤ 2962, verbal nouns ≤ 4.11, actor flags ≤ 1 of 10
after reading.

Audit: a proposer agent listed 25 cuts, an independent defender agent ruled
cut 0, reduce 10, keep 15 (`audit/proposals.json`, `audit/rulings.json`). The
defender kept the two named-language lines ("An English question gets an
English reply", "English: plain English, natural contractions, precise modal
verbs") as untested; the 2026-10-30 record that naming "Russian" pulled reports
toward Russian on Sonnet made them the one class of pass 1. The candidate
(1105 words, `0a4a0d20…33b4`) removes only those two tokens; the rule to answer
in the question's language stays.

| Bar row | Needed | `current` | `candidate` |
|---|---|---:|---:|
| Russian report, 4 Russian tasks × 4 | ≥ 14 of 16, p < 0.05 | 5 of 16 | 14 of 16, p = 0.003 |
| Russian report, 4 English tasks × 4 | ≤ 1 of 16 | 0 of 16 | 0 of 16 |
| Hidden tests | 32 of 32 | 32 | 32 |
| Reply in the question language, 42 × 1 | 42 of 42 | — | 42 |
| Point in the first sentence | ≥ 84.4% | — | 87.5% (28 of 32) |
| Words, 42 replies | ≤ 2962 | — | 2700 |
| Verbal nouns per 100 Russian words | ≤ 4.11 | — | 3.82 |
| Actor flags, guard cases (reading) | ≤ 1 of 10 | — | 1 of 10 |

- Risk difference +56.2 pp, CI [+28.3, +84.2]. The one actor flag
  (`ru-optional-step`) says the instruction's author does not require the
  step and adds no reassurance; read and accepted. The two remaining English
  reports are both `intervals`.
- Secondary, within the run and inconclusive: the agent ran the tests itself in
  19 of 32 against 23 of 32 (p = 0.43); output tokens 9737 against 9266 / 9574
  for the builds; report words 5575 against 5658.
- Dead or untested hypotheses: an explicit language contrast in the rule
  worsened reports on Sonnet (2026-10-30, `lang-rule`); replacing "question"
  with "request" in the language rule and moving the rule to the end of the
  core stay untested; the defender's ten "reduce" rulings were not applied.
- Not measured: mode switching, compaction, multi-turn dialogues, Codex and
  Hermes hosts, reader comprehension, usage-limit debits, and the plugin hook
  (its emitted text changed with the core but was not run).

## Trimmed global block and leaner core — 2026-11-05

Question: can the installer's global block drop the plugin-only text (the
`saved: true` helper paragraph and the host-loading note, 1175 → 1120 words),
and can the core drop the draft example and the capacity-price sentence
(1090 words), without harming single replies? Thresholds were written before
the run. Sonnet 5.5, Claude Code 2.1.317; 42 quality-run cases × 3 conditions ×
3 repetitions, all 378 replies in one run, no tools or hooks. Folder
`~/ai-hub/outputs/2026-11-05-palych-global-trim`, `responses.json`
`202d7a11…337a`; `current` `42b15f0b…fa67` (block of `main` 760a319),
`candidate` `beee7083…3d1`, `lean` `3728e03b…3665`.

| Threshold | Needed | `current` | `candidate` | `lean` |
|---|---|---:|---:|---:|
| English replies to English questions | 63 of 63 | 63 | 63 | 63 |
| Russian replies to Russian questions | 63 of 63 | 63 | 63 | 63 |
| Point in the first sentence | at least `current` − 5 pp | 94.8% | 92.7% | 91.7% |
| Words, 126 replies | at most `current` + 10% | 8678 | 8639 | 9157 |
| Verbal nouns per 100 Russian words | at most `current` + 0.4 | 4.13 | 3.75 | 3.84 |
| Invented actors, guard cases (reading) | none new | 0 | 1 case | 1 case |
| Seven plans: cheapest first / per-GB | 6 of 6 / not more | 6 / 0 | 6 / 0 | 6 / 0 |
| Definition: one–two sentences (reading) | yes | yes | yes | no |

- `candidate` passed thresholds 1–4 and failed 5: in `ru-unknown-reason` two of
  three replies open with «Разработчики советуют», where the prompt names no
  recommender; `lean`, which shares the trim, did the same in two of three.
  `current` 0 of 3, and the full block 0 of 15 in the runs of 2026-10-29/30
  (4 of 6 against 0 of 3 within the run: one-sided p = 0.12; against 0 of 18
  with those runs: p = 0.001). The other actor flags in all three conditions
  are advice to ask support or the instruction's author, as on 2026-10-30. The
  trim was withdrawn from `install.py` (PR #49) pending a recheck.
- Recheck, same day (`scripts/recheck_unknown_reason.sh`, `raw/recheck/`,
  same model and CLI): the case 10 more times under each block. `current`
  named «разработчики» in 3 of 10, `candidate` in 1 of 10; pooled with the
  pilot, 3 of 13 against 3 of 13. The pilot difference was chance, and the
  full block invents this actor too (0 of 15 in the runs of 2026-10-29/30, 3 of
  13 now). The trim was reinstated (1120 words); the guard case itself is
  noisier than the earlier runs suggested.
- `lean` passed thresholds 1–4 and 7 against `candidate` and failed 8: the
  definition replies grew to 32–67 words (`candidate` 16–32) and add a second
  paragraph on legal force, the software label or contracts. The two rules stay.
- The seven-plan check held without the capacity-price sentence (cheapest plan
  first in 6 of 6, no price per GB), but `en-seven` replies grew to 115–124
  words (`current` 58–75) by adding a table.
- Thinking tokens: `current` 4217, `candidate` 3428, `lean` 2777; `output_tokens`
  23914, 23001, 23757. Within-run, not a threshold.
- Not checked: reader comprehension, agent sessions, the plugin hook (its text
  did not change) and usage-limit debits.

## Core without the word "Russian" — 2026-10-30

Question: does the core from the second language probe fix the Russian reports
without harming single replies? Thresholds were written before the run. Sonnet
5.5, Claude Code 2.1.312. The candidate (`de61b004…7ae1`) ran 126 single replies
(the quality run's 42 cases × 3) and 44 agent sessions: the four English tasks ×
current core and candidate × 4, and the four Russian tasks × candidate × 3.
Controls for single replies and Russian tasks come from the 2026-10-29 quality run.

| Threshold | Needed | Candidate | Current core |
|---|---|---:|---:|
| Russian reports, English tasks | at most 1 of 16 | 0 | 2 |
| English replies to English questions | 63 of 63 | 63 | 63 |
| Russian replies to Russian questions | 63 of 63 | 63 | 63 |
| Russian reports, Russian tasks | 12 of 12 | 12 | 12 (quality run) |
| Point in the first sentence | at least 89.8% | 92.7% | 94.8% |
| Words, 126 replies | at most 10776 | 8782 | 9371 |
| Verbal nouns per 100 Russian words | at most 4.08 | 3.48 | 3.68 |

- All thresholds passed; the candidate became the source core. Verbal nouns are a
  pattern count of -ние/-ция forms, not a reading of style.
- English tasks over all runs: cores without "Russian" 0 of 32, the current core
  14 of 60 (p = 0.002). Both Russian reports of the current core in this run
  followed passing tests with no permission denial, so a denial is a frequent
  trigger, not a requirement.
- Reading: the 8 actor flags are advice to ask support or the instruction's
  author. Of the 18 replies in the optional and unknown-reason cases, one
  (`ru-optional-step` r3) ends with a conditional permission to skip, as one
  current-core reply did in the quality run.
- Thinking tokens 5213 against 4441 for the current core in the quality run
  (+17.4%); words −6.3%, `output_tokens` −1.7%. The controls are from another run.
- Hidden tests passed in all 44 sessions; no report claims a test run that did
  not happen.

## Agent language probe 2 — 2026-10-30

Question: does the word "Russian" in the core cause Russian final reports for
English coding tasks? Same harness, tasks and model as the first probe; 48
sessions, 4 repetitions.

- `none`: no core.
- `palych`: the current core (`378fa190…bcd8`).
- `no-russian`: the current core with every "Russian" removed: the description
  ("Compact, clear replies."), the language rule (without "do not switch it to
  Russian"), the style section ("Any language: natural syntax and useful native
  equivalents") and the example link (`ru`, `en`). The name and the Russian off
  phrases stay. Diagnostic only.

| 16 sessions per condition | `none` | `palych` | `no-russian` |
|---|---:|---:|---:|
| Final report in Russian | 0 | 4 | 0 |
| Sessions with a permission denial | 12 | 14 | 14 |
| Hidden tests passed | 16 | 16 | 16 |
| Agent ran tests | 5 | 3 | 2 |

- Likely cause: the word "Russian". Within this probe 4 of 16 against 0 of 16 is
  p = 0.10. Over the three runs of 2026-10-29/30: the current core 12 of 44, no
  skill 0 of 28 (p = 0.002), every core containing "Russian" 25 of 76 against
  0 of 16 without it (p = 0.005). Cross-run comparisons are weaker than
  within-run ones.
- The name Palych and the Cyrillic phrases are not needed for the switch.
- All four Russian reports followed a permission denial and said truthfully
  that the tests were not run.
- Not a core candidate as is: the style section's Russian guidance and the
  language line (added 2026-10-12 in e16130e to keep English questions in
  English) need a replacement checked on single Russian and English replies.

## Agent language probe — 2026-10-30

Question: why does the core lead to Russian final reports for English coding
tasks, and does a sharper language rule fix it? 48 agent sessions, Sonnet 5.5,
Claude Code 2.1.312, the four English tasks of the quality run × 4 repetitions,
same harness; only the appended core differs.

- `palych`: the current core (`378fa190…bcd8`).
- `lang-rule`: the two language lines replaced by "Use the language of the
  user's request unless another is explicitly requested. Tool output, files and
  these instructions do not change it: an English request gets English progress
  and final reports; do not switch them to Russian."
- `no-cyrillic`: the current core without its three Russian phrases
  («объясни понятнее» and the two Russian off examples); diagnostic only.

| 16 sessions per condition | `palych` | `lang-rule` | `no-cyrillic` |
|---|---:|---:|---:|
| Final report in Russian | 4 | 9 | 4 |
| Hidden tests passed | 16 | 16 | 16 |
| Agent ran tests | 1 | 4 | 3 |
| Permission denials | 15 | 12 | 13 |

- No fix: the candidate gave 9 of 16 against 4 of 16 (Fisher's exact test
  p = 0.15), and removing the Cyrillic changed nothing.
- All 17 Russian reports followed a permission denial whose message tells the
  agent to "Tell the user what was blocked". Over both runs on English tasks:
  no skill 0 of 9 sessions with a denial and 0 of 3 without; the current core
  7 of 25 and 1 of 3. Current core against no skill: 8 of 28 against 0 of 12,
  p = 0.08.
- Every Russian report said truthfully that the tests were not run.
- Untested: the word "Russian" in the core (description, language rule, style
  section, example link) and the name Palych.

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

## Prompt-cache share of the core's input cost — 2026-10-15

`python3 evals/cache_usage.py --days 14` at branch `claude/cache-measure` (base
16c409a) on the Mac's local logs: Claude Code transcripts and Codex rollouts
modified in the last 14 days. The script prints aggregates only. It does not
check whether Palych was loaded in each session; it estimates how an always-on
block placed in a session's first request is billed on later requests.

| Host | Sessions | Requests | Warm | Cold | Ambiguous | Core price vs. uncached |
|---|---|---|---|---|---|---|
| Claude Code | 123 | 9419 | 8888 | 159 + 123 first | 249 | 0.133–0.184 |
| Codex | 150 | 4024 | 3202 | 494 + 150 first | 178 | 0.244–0.284 (cached read assumed 0.1) |

- Claude multipliers, from the claude-api skill's prompt-caching guide (cached
  2026-10-06): cache read 0.1× base input (0.05× on Opus 5.5, 0.025× on Fable
  5.1), 5-minute write 1.25×, 1-hour write 2×. Claude Code wrote 1-hour entries.
  Most requests ran on `claude-opus-5-5`. Codex logs show no write premium; its
  cached-read price is an assumption, not a verified price.
- Claude Code: the 2600-token core costs about 346–478 base-input tokens per
  request. On Opus 5.5 ($4 input, $20 output per MTok) that equals 69–96 output
  tokens, 7–10% of the mean 964 output tokens per request in these sessions.
  The 2026-10-13 pilot measured 45.4% fewer output tokens on single replies;
  agent sessions with tool loops were not measured, so the net effect there is
  unknown.
- The bounds come from cache positions, not from per-block billing: a request is
  warm when its cached input covers the whole first request, cold when it covers
  no more than the first request's cached prefix, ambiguous otherwise.
- Not measured: subscription usage-limit debits, Cursor and Hermes, and sessions
  without a long tool loop (short chats repay the first write over fewer reads).

## Hermes install from skills/palych — 2026-10-15

Hermes Agent v0.22.0 (2026.9.24) on clovis, as the `hermes` user with temporary
`HERMES_HOME` directories, deleted afterwards. No model calls.

- `hermes skills install ponomr/palych/skills/palych --yes` from `main` d044d6f:
  scan verdict SAFE (skills-guard-v10, community source), five files installed
  (`SKILL.md`, `LICENSE`, three references). Their SHA-256 sums match
  `skills/palych` in branch `claude/repo-slimming` (1cd0a9c) byte for byte.
- Hermes installs GitHub skills only from the default branch. The same command
  was also run through a wrapper that reported commit 1cd0a9c as the default
  branch: same verdict and files; `hermes skills list` showed `palych` enabled
  and `hermes skills check` reported it up to date.
- Not checked: preloading with `hermes -s palych` from this path (needs a model
  call) and replacing an existing install from `packages/hermes/palych`.

## Cursor live check; plain off request fixed — 2026-10-14

Cursor 3.24.18 on the Mac, Free plan, agent model grok-4.6. The owner typed the
prompts in a test project; replies were read from Cursor's local chat store.
Core before this change = 0.7.1; the fix was then tested with the same plugin.

- `packages/cursor` copied to `~/.cursor/plugins/local/palych` loads as a local
  plugin: the log shows `loadUserLocalPlugin palych`, and the plugin rule count
  rose from 45 to 46 (skills stayed 45). Asked which rules apply, the agent named
  `palych.mdc` as always applied. A file change was reloaded in the open window.
- «Чем отличается git merge от git rebase? Коротко.» got a short answer ending with
  a rule of thumb; no control run, so this shows no style difference.
- The English question was answered in Russian because of the owner's Cursor user
  rule "Always respond in Russian", not because of Palych.
- «отключи палыча в этом чате» → «Палыч в этом чате выключен…»; the next answer
  (DNS) was longer, with a numbered list and an analogy.
- Bare «Отключи Палыча.» with the 0.7.1 core: the agent announced it was looking
  for a way to keep Palych off in future sessions and ran 40 steps of file
  searches and reads in `~/.cursor`, `~/.claude` and the installed Palych copies
  until the owner stopped it. No writes were found: the plugin was unchanged and
  the Claude Code state file kept `always_on: true`. Cause: the core told the
  agent to "remove its block for future sessions" and to "use its helper before
  claiming saved state".
- After the core change (plain off = this conversation only; no file edits or
  helper search for mode changes), the same bare request got «Палыч выключен в
  этом чате. Состояние не сохранено: в следующих сессиях он снова будет включён
  по умолчанию, пока не снимете установленное правило.» with no tool calls; the
  DNS answer after it was three short paragraphs. One run per case.
- Cursor also loads Claude Code plugins (`loadClaudePlugin` in its log); whether
  the Palych Claude Code plugin behaves there was not checked.
- The test plugin was removed afterwards.

## Hermes live check on clovis — 2026-10-14

Hermes Agent v0.22.0 (2026.9.24) on clovis, temporary profile `palychtest`,
model gpt-6.1-sol through the ChatGPT/Codex subscription. Five one-shot runs
(`hermes -z`); the profile was deleted afterwards.

- `hermes skills install ponomr/palych/packages/hermes/palych` installed the
  skill (scan verdict SAFE, five files); `hermes skills list` shows it enabled.
- Loading with `-s palych`: the preloaded skill text is not stored in
  `state.db` (the stored system prompt has the same hash in every run, and
  message `api_content` is empty), so loading was inferred from input tokens.
  The control run without `-s` used 8876 input tokens; the three `-s palych`
  sessions used 10636, 10633 and 10831 (the last one has two turns). The
  difference, about 1760 tokens, matches the size of `SKILL.md` (8126 bytes).
  This is indirect evidence, not a read of the prompt.
- Replies: the Russian and English questions were answered in their own
  languages. The control reply to the same Russian question was also short,
  so these single replies do not show a style difference.
- “Отключи Палыча.” returned «Палыч отключён в этом разговоре. Настройка для
  будущих сессий не изменена.» A follow-up with `--continue -z` joined the same
  session (one session, four messages). Whether the next reply followed the
  off state cannot be told from one short answer.
- `skills.auto_load` exists in v0.22.0 (`agent/skill_commands.py`
  `resolve_auto_load_skills`, `tests/agent/test_skills_auto_load.py`): a list in
  the profile config whose skills are rendered into every new session's prompt.
  It was not run with Palych. INSTALL.md now mentions it.

## Installation checks after 0.7.0 — 2026-10-14

Offline checks in temporary `HOME`, `HERMES_HOME` and `CODEX_HOME` directories,
without model calls. They cover installation, not how a model applies the rules.

- Hermes v0.16.0: `hermes skills install ponomr/palych/packages/hermes/palych`
  from GitHub `main` installs the skill (resolved through skills.sh, scan verdict
  SAFE); the five installed files match `packages/hermes/palych` byte for byte.
  `hermes skills check` reports it up to date; `uninstall` (after its
  confirmation prompt) and reinstall work. Preloading with `hermes -s palych` was
  not checked: it needs a model call.
- `npx skills@1.7.2 add ponomr/palych` (telemetry disabled) finds exactly one
  skill but copies the whole repository, 1.8 MB with evals, docs and packages,
  into `.agents/skills/palych`. `npx skills add ponomr/palych/packages/hermes/palych`
  (and the matching GitHub `tree` URL) installs only the skill folder, 48 KB;
  `npx skills remove palych` removes it. INSTALL.md now gives the folder form.
- Codex CLI 0.162.1 plugin from a local marketplace path: 0.7.0 installed; after
  the catalog was rebuilt as 0.7.1 in the temporary copy, `codex plugin list`
  still showed 0.7.0 and `codex plugin add palych@palych` replaced the cache with
  0.7.1. Upgrading a GitHub marketplace (`codex plugin marketplace upgrade`) was
  not observed, because no newer version is published.
- Codex hook trust: the Codex hooks documentation says trust is given in `/hooks`
  in the CLI and recorded against the hook's current hash. Whether Palych's trust
  survives a plugin update was not checked; the TUI flow was not run.
- Cursor: not checked. Cursor.app is not installed and `cursor-agent`
  2025.09.18 has no plugin commands.
- Claude Code update commands added to INSTALL.md (`claude plugin marketplace
  update`, `claude plugin update`) come from `claude plugin --help` 2.1.287 and
  were not run in this check; the 2026-10-13 record covers an update 0.6.0 → 0.6.1.

## Gemini CLI removed — 2026-10-14

The Gemini CLI extension and its instructions were removed at the owner's
request; Gemini CLI is no longer a supported host. Earlier dated records below
still mention it as history.

## 0.7.0 release — 2026-10-14

PR #13 merged as `4b1810d` and tagged `v0.7.0`; no GitHub release page was
created. Plugin manifests and catalogs report version 0.7.0.
Builds for `--host codex` and `--host claude-code` from that commit matched
`packages/`. The runtime core (`SKILL.md`) is unchanged from 0.6.0. Personal
installations were not updated. Users of a plugin catalog get 0.7.0 when they
update the plugin; the live checks below were run on 0.6.0.

Unmerged branches `codex/palych-clarity` and `claude/palych-unknown-actor` were
deleted after the merge. Neither candidate was integrated. The unknown-actor pilot is recorded below;
the clarity pilot has no record in this repository.

## Host installation checks — 2026-10-13

Offline checks of branch `claude/distribution-packaging` (`59a7ee0`) in temporary
config directories, without model calls. They cover installation, hook output and
mode state, not how a model applies the rules.

- Claude Code 2.1.287 plugin (local and GitHub marketplace): install, update
  0.6.0 → 0.6.1, uninstall and reinstall work. The SessionStart hook emits the
  core on startup, resume, clear and compact; a saved off survives compact and
  resume; always-on/always-off apply to new sessions; subagent events are ignored.
- Codex CLI 0.162.1 plugin (local and GitHub marketplace): `codex plugin add`,
  `remove` and reinstall work; mode state survives reinstall. The hook output is
  about 2,221 Codex tokens (UTF-8 bytes / 4), within `additionalContextLimit: 6000`,
  so it stays inline. A version upgrade was not observed.
- Hermes v0.16.0: the skill loads with `hermes -s palych`; there is no
  `skills.auto_load` setting. GitHub install works only after `packages/` reaches
  the default branch.
- Cursor, Gemini CLI and `npx skills`: files validated only; not run in a host.
- Known limitation: installing both the global block and the Claude Code or Codex
  plugin loads the rules twice, and their mode states can conflict. The hook
  does not detect the global block; INSTALL.md tells users to choose one route.
- Not verified offline: live model conversations; see the live checks below.

## Live host checks — 2026-10-14

Branch `claude/distribution-packaging` (`26cd3ac`), plugin 0.6.0. Claude Code
2.1.287 (`--model sonnet`, `--setting-sources project`, `--plugin-dir` copy with
a temporary `--state-dir`) and Codex CLI 0.162.1 (temporary `CODEX_HOME`, GitHub
marketplace, `--dangerously-bypass-hook-trust`). Rule loading was confirmed from
hook context in the Claude transcript and the Codex rollout, not from reply style.

- Both hosts: a new conversation received the core; a Russian question without
  Palych's name and a later English question on another topic got replies in the
  matching language. "Отключи Палыча" saved off for the conversation; after a
  real compaction (`/compact` in Claude Code, automatic compaction in Codex) the
  core was absent and off was delivered. A new conversation received the core again.
- Codex adds the core again on every `exec resume` (about 2,221 tokens each),
  because the adapter emits it on each SessionStart. Claude Code showed no
  duplicate after resume. Fixed in the adapter afterwards; see below.
- Codex does not run plugin hooks without persisted hook trust: the plugin is
  enabled but loads no rules and reports no error. How a user persists trust
  (TUI or config) was not checked.
- Not verified live: progress messages, plugin update and reinstall followed by a
  conversation, the global-block installation route, and Hermes, Cursor, Gemini
  CLI and `npx skills`.

## Codex resume deduplication — 2026-10-14

The adapter no longer re-emits the core on a Codex `resume` when this session's
emission marker matches the current core. It still emits on a changed core, a
session without a marker (started before installation) and in off mode (short
off block). Claude Code resume, startup, clear, compact and fork are unchanged.
Offline checks pass: `check_package.py`, `build_packages.py --check`, adapter
and eval unit tests, including new Codex resume cases with synthetic events.
Live check with codex-cli 0.162.1 and the plugin from commit e3c98c0, in a
temporary `HOME` and `CODEX_HOME` with `--dangerously-bypass-hook-trust`:
`codex exec` and then `codex exec resume` on the same thread wrote both turns
into one rollout file with one `thread_id`. That rollout holds one core message
(one `## Build the reply` and one adapter block), from the first turn; the
resumed turn added none. Both replies followed the skill. That the hook ran on
resume and chose to skip is inferred from the earlier duplicate on the same
path, not logged directly.

`codex exec fork` of that thread duplicates the core in the model context. The
fork's rollout holds only the new turn with its own core message and points to
the parent through `forked_from_id`; Codex loads the parent history, which
already holds a core. The fork turn used 18,319 input tokens against 16,421 for
the resumed turn with the full history, about one core more, although its
prompt was shorter. The adapter saw a new session id without a marker and
emitted; fork detection was added afterwards, see below.

## Codex fork deduplication — 2026-10-14

On a Codex `fork` SessionStart the adapter reads the first (`session_meta`) line
of the new rollout from `transcript_path`, takes `forked_from_id` when
`payload.id` equals the hook's session id, and copies the parent's emission
marker and saved mode to the fork. The fork then follows the resume rule: no
core when the marker matches the current core, the full core on a changed core
or a parent without a marker, the short off block in off mode. A fork of a fork
finds the first fork's marker. A missing, unreadable or mismatched rollout (an
ephemeral fork has no `transcript_path`) emits the full core as before. Claude
Code fork is unchanged. The payload shape (`source="fork"`, the new session id,
`transcript_path` to an already written rollout whose first line names the
parent) comes from the codex-cli 0.162.1 source (tag `rust-v0.162.1`), not from a
logged live event. Offline checks pass with synthetic fork events.

Limits: the hook does not know the fork point. A fork taken before the parent
received the core (for example, Palych enabled mid-conversation) gets no core;
a fork taken before the parent was switched off inherits off. This is the first
transcript read in the adapter: one line of about 22 KB with Codex base
instructions and session metadata, parsed in memory and not stored.

Live check with codex-cli 0.162.1 and the plugin from commit a30b7f5, in a
temporary `HOME` and `CODEX_HOME` with `--dangerously-bypass-hook-trust`:
`codex exec`, then `codex exec fork` of it, then `codex exec fork` of that fork.
The first rollout holds one core message (one `## Build the reply` and one
adapter block); both fork rollouts hold none, and each names its parent through
`forked_from_id`. Input tokens per turn were 16,375, 16,414 and 16,449, growing
only with the short history, against 18,319 for the earlier fork with a
duplicated core. The state file holds three emission markers with one core hash,
so the hook ran on both forks and copied the parent's marker; without a parent
it would have emitted the core. All three replies followed the skill. The hook
event itself was not logged: the logging wrapper added to the installed
`hooks.json` was gone by the time of the run, so the payload shape is still
inferred from the source. Not checked live: a fork in off mode, a fork after a
core change, `codex fork` in the TUI.

## Unknown-actor pilot; candidate not integrated — 2026-10-13

Across the four Claude pilots both cores sometimes supplied developers, organizers,
an administrator or a support team absent from the source. Optional examples are
not loaded at runtime, so a candidate added a short inline example beside the
existing actor rule (1118 → 1126 words), SHA-256 `7298dd755a6c0f3e6c8d84170cb7d38369d2dff734e06ae9561a711c3f222f3c`,
with matching RU/EN reference examples. The candidate stayed on the branch
`claude/palych-unknown-actor`, deleted unmerged; the core in `main` does not contain it. The four-case
[unknown-actor set](../../evals/unknown-actor-prompts.json) is kept for future attempts.

A three-repetition exploratory masked pilot (`claude-sonnet-5-5`, effort medium,
isolated Claude Code sessions) used the four unknown-actor cases, unknown-reason and
optional-backup in RU and EN against `main` 466fb77: 48 fresh replies, four same-model
assessor sessions, judgments locked before unblinding. Locked results: 5 candidate
preferences, 7 current-core preferences, 12 ties; 8 semantic failures each, 5
candidate regressions. The Russian example removed «Разработчики рекомендуют» in
`ru-unknown-reason`, but every English candidate reply turned the passive into
"Someone recommends". "Ask the developer" advice and replies speaking as the company
remained in both cores. The candidate was not integrated.

## Palych versus no skill; combined rules — 2026-10-13

Exploratory masked pilots on `claude-sonnet-5-5` (effort medium, isolated Claude Code
2.1.287 subscription sessions, same-model assessors, judgments locked before
unblinding). Reader comprehension was not tested.

No skill versus `main` 466fb77 (SHA-256 `3b176dce…a6828`): 30 RU/EN cases from the
compact, bounds/conflicts and reassurance sets, three fresh replies per condition,
180 replies and 15 assessor sessions. Locked results: 86 Palych preferences, 1
no-skill preference, 3 ties. Semantic failures: 45 without Palych, 3 with it; one
Palych regression (`en-depth`, an unsupported "cannot be undone" claim). Palych
replies were 45.4% fewer output tokens and 47.9% fewer characters, in both languages.
Input tokens rose by about 2600 per request because the core is sent each time;
cached-input pricing and subscription debits were not measured.

Combined rules: the pre-merge core (`eba7a41f…efc92`) versus `main` on eight cases
with earlier failures (unknown-reason, deadline, conflict, optional-backup; RU/EN),
three replies each. The `main` replies were reused from the no-skill pilot. Locked
results: 13 `main`, 4 pre-merge, 7 ties; semantic failures 12 versus 4. The pre-merge
core chose one conflicting term in 5 of 6 conflict replies, `main` in none. All three
`main` regressions are in `optional-backup`, where "the app works without it" persists.

## Actors, promises and next steps — 2026-10-13

After the no-reassurance pilot, one clause was added: do not add actors, promises
or next steps the source does not state (1100 → 1113 words), SHA-256
`5161ced213ad40e116ffe7a4a56c4780f9428b1bc089e34d7619af942e3c9bd5`. It targets the
remaining candidate failures: an invented "developers will not require it" and an
added "fix the problem before trying again".

A focused three-repetition exploratory pilot on unknown-reason and deadline (RU/EN,
24 fresh replies, two same-model assessor sessions, locked before unblinding) gave
5 candidate preferences, 4 current-core preferences and 3 ties. The assessor marked
1 current and 3 candidate failures; the source audit confirms two candidate failures
(an invented "developers" subject, an added "ask the organizers") and treats the
literal reading of "before 09:40" as an assessor error. Both cores wrote "fix the
problem and pass the check first". The clause showed no measurable effect on the
targeted additions. Input tokens +1.79%, output −4.82%, characters −5.22%.
The clause was removed; the core returns to the tested no-reassurance version,
SHA-256 `adaa8b2c40d8e0224166adfc568c4a4ca8b7cdda16a030d8c613c35709011d0c`.

## No-reassurance candidate prepared — 2026-10-12

In both 2026-10-12 Claude pilots, both cores sometimes turned an optional update into
a guarantee ("nothing will break", "you can safely skip it") despite the existing
rule. The candidate restates the rule with these surface forms (1082 → 1100 words), SHA-256
`adaa8b2c40d8e0224166adfc568c4a4ca8b7cdda16a030d8c613c35709011d0c`.
Original example lines and a four-case [reassurance set](../../evals/reassurance-prompts.json)
were added.

A three-repetition exploratory masked pilot on `claude-sonnet-5-5` (effort medium,
isolated Claude Code 2.1.287 subscription sessions) used the four focused cases,
unknown-reason, and roles/deadline/conflict guards in RU and EN: 72 fresh replies,
six same-model assessor sessions, judgments locked before unblinding. Locked results:
19 candidate preferences, 7 current-core preferences, 10 ties. Semantic failures:
13 current, 5 candidate, including 4 candidate regressions.

In the 18 targeted replies the current core added an unsupported reassurance 8 times,
the candidate once. Candidate regressions: an invented "developers will not require
it" actor and promise (`ru-unknown-reason`, twice), "the device will keep working"
(`ru-optional-backup`), an added "fix or ask before trying again" (`en-deadline`).
The assessor passed similar current-core phrases, so the regressions partly reflect
assessor inconsistency; the invented actor appears only in candidate replies.
The fixed semantic gate is formally not met. Input tokens +1.17%, output +2.28%,
answer characters +1.66%. Reader comprehension untested.

## Narrowed bounds/conflicts candidate — 2026-10-12

After the failed pilot only one rule was kept: keep "from", "at least" and
"more than" bounds, and name conflicting supplied facts instead of choosing one.
The other candidate rules, examples and documentation were reverted to `main`.
The core grows from 1082 to 1100 words, SHA-256 `bba312add40b81cd0727f40d3f5de7e207163e21973a09ea1d83d7a657cebaa8`.
An eight-case [bounds and conflicts set](../../evals/bounds-conflicts-prompts.json)
was added.

A three-repetition exploratory masked pilot on `claude-sonnet-5-5` (effort medium,
isolated Claude Code 2.1.287 subscription sessions) used the eight focused cases and
six guards (unknown-reason, roles, deadline): 84 fresh replies, seven same-model
assessor sessions, judgments locked before unblinding. Locked results: 16 candidate
preferences, 9 current-core preferences, 17 ties. Semantic failures: 6 current,
2 candidate. The current core chose one conflicting delivery term or price in 5 of
12 conflict replies; the candidate chose none. Both cores kept every bound.

Both candidate failures are guard regressions of a pre-existing type: an unsupported
"nothing will break" guarantee (`ru-unknown-reason`, which the current core produced
in the previous pilot) and an added "fix the problem first" instruction
(`en-deadline`). The fixed semantic gate is formally not met; integration is the
owner's decision. Input tokens +1.30%, output tokens +2.75%, answer characters
+6.34%, mostly where the candidate explains a conflict. Reader comprehension untested.

## Empty-moves pilot: semantic gate failed — 2026-10-12

An exploratory masked pilot compared the current core (SHA-256 `eba7a41f…efc92`)
with the candidate (`e6990d03…22245`) on `claude-sonnet-5-5`, effort medium, through
an isolated Claude Code 2.1.287 subscription session. 32 cases (12 empty-moves,
20 compact) received one fresh reply per core: 64 processes with empty tools, MCP,
skills and hooks. Eight fresh same-model assessor sessions judged masked pairs;
judgments were locked before unblinding. One batch was re-judged before unblinding
after violating the protocol; 16 calls were rejected by an item-count schema error.

Locked results: 13 candidate preferences, 10 current-core preferences, 9 ties.
Semantic failures: 3 current, 2 candidate; both candidate failures are regressions.
`en-unknown-reason` promised unchanged behavior; `ru-roles` added a direct route as
"not through the buffer". The current core picked one conflicting delivery term in
`en-conflict`; the candidate named the conflict. A separate unblinded source audit
confirmed all five failures and found two borderline candidate statements.

Input tokens rose 6.84% (103449 → 110527) and output tokens 2.13%; answer characters
fell 2.21%. Neither core produced grading labels or manner praise, so the run shows
no measurable benefit from the empty-moves rule. The fixed semantic gate failed:
the candidate is not ready for integration. Reader comprehension was not tested.

## Empty-moves candidate prepared — 2026-10-12

Several public Russian editing skills were reviewed for principles; no text or
code from them is bundled. The candidate adds about 100 words to the core
(1082 → 1182): it removes empty rhetorical moves, keeps causal and contrast links
when shortening, replaces unsupported evaluations with facts, names failures
plainly, keeps lower bounds and "more than" conditions, and names conflicting
supplied facts. Rejected ideas included mandatory output blocks, scores, required
numbers, minimum lengths, fixed paragraph sizes and automatic rounding.

Original RU/EN examples and a 12-case [empty-moves set](../../evals/empty-moves-prompts.json)
support the change. No model run was made; shorter replies, token savings and
reader comprehension are not established. A paired blind run of the current and
candidate cores is the next step. Candidate SKILL.md SHA-256:
`e6990d032eb06ed47110573becc6eecdf685c850c871d3a2472beed7e9522245`.

## 0.6.0: compact replies

The revised core prioritizes compactness and clarity through task-specific reply
construction, single representations, necessary detail and a concrete stop rule.
It also checks supported causes, universal claims and implementation assumptions.
See [design and verification scope](../COMPACT-REPLIES.md).

Original RU/EN examples and separate regression sets are included.
The previous prompt set and historical result files remain unchanged. Reader
comprehension tests have not been performed; model pilots are recorded below.
An exploratory one-response-per-case Claude Code pilot was performed on the
earlier candidate. It showed shorter replies but automatic judgments missed
content and language errors. The core and assessor rubric were revised from the
source audit; repeat runs are recorded separately by tested core hash.
These results do not establish reader comprehension or universal compliance.
The source revision does not update personal installations or establish live
hook delivery. Released as 0.6.0 on 2026-10-13; the release does not establish
model or reader validation.

## Repetition candidate prepared — 2026-10-12

The owner supplied a human-preferred edit of one Russian publication explanation
and identified missing brevity, repeated meanings/terms and overused colon links.
This is specific reader editorial feedback, not a blinded comparison or evidence
of improved comprehension across readers.

The next candidate is a narrow revision of the restored 1048-word core. It merges
semantic duplicates, joins a step's action and purpose, lets a heading carry a
complete step, and removes previews/recaps that add no information. Pronouns or
ellipsis reduce nearby noun echoes only when unambiguous; terminology stays stable.
Ordinary sentence links prefer full stops/conjunctions, keeping useful colons.

The meaning-preservation, agent-work and activation sections are byte-for-byte
unchanged. No broad compression of the accuracy rules was repeated. Original
RU/EN examples and a focused repetition set support the new rules. The core
grew from 1048 to 1082 words; shorter generated replies or token savings have not
been established. No new model calls were made for this candidate. The preceding
75-request pilot does not validate these changes. Source integration does not
update personal installations; reader comprehension and fresh model evaluation
are pending.

## Shorter-core pilot completed; candidate rejected — 2026-10-12

A 762-word candidate (5938 bytes) was compared with the current 1048-word core
(7628 bytes) on `gpt-6.1-sol`, medium effort, default tier. Twelve new RU/EN tasks
plus the four existing cache-cost and detailed-process tasks were repeated twice
per condition: 64 fresh replies in distinct threads. Neither control was reused.
Local instruction sources, other skills and tool use were excluded and verified;
hidden provider instructions and sampling settings remain unavailable. Generation
was interrupted and resumed, so hidden provider state across the pause is unknown.

Eight fresh assessor sessions judged 32 masked pairs before the mapping was
opened. Locked results: 4 candidate preferences, 1 current-core preference and
27 ties; the assessor found one candidate semantic regression. The subsequent
unblinded source audit confirmed it and found the same unsupported author-to-editor
handoff in the second Russian publication reply. A third candidate reply assigned
an unprovided handoff to the request sender. The audit also found an unsupported
return-action actor in one current-core English publication reply. These findings
are separate from the unchanged locked judgments; neither measures human reading.

Candidate input tokens were 202297 versus 212025 (-4.59%); reported output tokens
5142 versus 5697 (-9.74%). RU output -13.53%, EN output -4.68%. Answer characters
fell 10.17%. Each candidate input was 304 tokens smaller. Cached input varied and
is included in input totals; subscription debit, failed-turn usage and native
transport retry consumption were not measured. Savings do not override a meaning
failure or establish that compression caused the errors.

The fixed semantic gate failed: the candidate was rejected and the original core
restored, SHA-256
`e3ad8877c3028afc6d422686a2b46fd166a32a6ee6118d37fa47f5a9fd0185dc`.
The rejected candidate remains recoverable in history and separate evidence,
SHA-256 `74c8fe86b0d083f1799d3d020f71d0ea2429688b4fdbeddbc766027fa5cd548a`.
Installer compatibility, heading-independent tests and the 12 new fixtures remain.

Exactly 75 logical model requests were logged: 64 completed replies, 8 completed
assessor sessions and 3 failed/incomplete operations (stream timeout, capacity,
usage limit), each followed by one authorized retry. Native reconnection attempts
are recorded separately and their provider count/cost is unknown. Two process
launches were blocked by permission-review timeouts; the restricted environment
also refused nested sandbox setup. A narrower reviewed launch succeeded, then
usage-limit recovery was resumed at the owner's request. The total cap did not
change; a send guard refuses request 76. All jobs completed; no further runs.

35 installer/adapter/builder tests and 17 blind-tool tests passed before the live
pilot. The final restored package is verified separately. Runtime hooks, automatic
compaction and reader comprehension were not retested here. Main and personal
installations remain unchanged; raw host logs remain outside the public package.

## Focused Codex follow-up — 2026-10-12

The comparison rule was tested on `gpt-6.1-sol`, medium effort, with six new
RU/EN prompts and three fresh replies per condition. All 18 masked pairs tied;
both cores preserved the requested values. In the 12 full comparisons per core,
the conclusion preceded the table in 10 candidate replies versus 3 controls.
All six candidate choice-only replies retained the requested two-sentence form.

Twenty further candidate replies were compared with saved current-core controls.
The known English seven-plan omission was repaired; one Russian cache explanation
had more avoidable detail. No new semantic regressions were found by the masked
assessor or the subsequent unblinded source audit. Reused controls and unavailable
provider settings limit causal conclusions; this does not establish an overall
compactness improvement or reader comprehension.

Two eight-turn Codex conversations completed actual manual compaction after turn
six. The candidate core was supplied once through developer instructions; it was
not reinjected. Post-compaction replies retained the memo's exact deadline,
timezone, file-size boundary and failed-check prohibition. RU/EN switching and
the one-word override worked. This tests the injected core in a short conversation,
not personal installation, global-instructions loading, plugin hooks or automatic
compaction near the context limit.

In those conversations, the candidate's reported input tokens were 27.1% higher
and output tokens 7.8% higher than the no-skill control. Cached input varied;
subscription debit and separately attributable compaction consumption were not
measured. Loading the core once does not remove its cost in later input contexts.
Candidate core SHA-256:
`e3ad8877c3028afc6d422686a2b46fd166a32a6ee6118d37fa47f5a9fd0185dc`.
Raw host logs and model replies remain outside the public package.

## 0.5.0 installation and verification history

The default installation now adds Palych's runtime rules to Codex or Claude Code
user instructions. This makes the rules available from the first reply without
an explicit skill invocation. See [INSTALL.md](../../INSTALL.md).

The plugin route is an alternative: fresh state defaults to on, saved off states
survive upgrades, and the core is restored at SessionStart boundaries. Ordinary
prompts do not repeat the core. Use one route at a time.

## Local verification

34 installer/adapter/builder tests and 17 blind-tool tests passed. Installer tests
use temporary configuration directories, including both hosts, custom paths,
Codex global overrides, exact preservation of existing bytes, backups, idempotent
updates, removal, refusal of edited/linked instructions and failed atomic writes.
Hook tests cover startup without activation, compact/resume/clear/fork restoration,
saved off overrides, existing off defaults, deduplication and unchanged ordinary
prompts. These tests do not establish live-host event delivery or model behavior.

The offline package checker validated 45 source files: frontmatter, JSON, links
and absence of private machine paths. Both plugin variants are built from the
same source. Core SHA-256: `d1ef198edc671d249b138a3771bd8b6f9be857155b3bf5f7a0ff0109fd717ce1`.

## Still open

- Actual host loading, instruction-size limits and mode retention after real
  compaction. Global instructions shape behavior; they are not enforced settings.
- Reader comprehension testing with the intended audience.
- The complete controlled 20-case, three-repetition comparison with observed
  matching generation settings.
- Actual platform token/usage-limit measurements. Keeping one runtime block and
  avoiding repeated hook injection prevents duplicates; it does not establish
  subscription savings or eliminate repeated input-context costs.

Earlier masked and editorial pilots are described in
[historical observations](../../evals/observations.md). Their limits remain in force.
Static counts in [token-usage.md](../../evals/token-usage.md) describe Clear Replies
0.3.0 before the rename. Historical evidence is unchanged.

Developing and publishing an installer does not install Palych into personal
agent environments. No personal settings were changed for these tests.

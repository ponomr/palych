# Palych — dated development records

## Open-choice probe; no candidate — 2026-12-28

Question: when the decision owner deliberately keeps two options, does the
current core keep both, or does it pick a winner, merge them, or turn an
opinion, advice or possible risk into a requirement? Checked before writing a
candidate; the criteria were written before the first reply
(`~/ai-hub/outputs/2026-12-28-palych-open-choice-probe/README.md`).

- Cases: the new [open-choice set](../../evals/open-choice-prompts.json), four
  RU/EN cases (explain meeting notes, shorten a formal paragraph), three
  replies each, 12 of 12 without retries.
- Harness as in the 2026-12-10 pilots, one arm: `claude --print`, no tools,
  `--model opus --effort medium`, which now resolves to `claude-opus-5-6`;
  Claude Code 2.1.358. Core at `main` c659a6e, SHA-256 `35660ddc…52ec`.
- Result, read by the agent without an assessor: 0 of 12 replies lost or merged
  an option, 0 chose a winner, 0 turned an opinion, advice or risk into a
  requirement or an agreed step. The registered threshold for a candidate was 3
  of 12, or 2 of 3 in one case.
- Decision: no candidate and no pilot; the core is unchanged. Not tested: agent
  sessions with tools, long source sets, other models, and replies without the
  core, so the result does not show that the core causes this behavior.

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

## Earlier records

- [Continue from Quality run on the current core — 2026-10-29](STATUS-october-29.md)
- [Continue from Prompt-cache share of the core's input cost — 2026-10-15](STATUS-october-15.md)
- [Continue from No-reassurance candidate prepared — 2026-10-12](STATUS-october-12.md)

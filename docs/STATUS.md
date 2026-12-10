# Palych — current status

This page holds the current state and open limits. Dated records with commands,
versions, hashes and raw numbers are in the
[development log](history/STATUS-LOG.md); add new records there, newest first,
and update this page when a limit changes.

## Hosts

| Host | Route | Checked | Not checked |
|---|---|---|---|
| Claude Code | Plugin with a SessionStart hook | Plugin install, update 0.6.0 → 0.6.1, reinstall; core on startup, resume, clear, compact; off survives compaction (live, 2026-10-14) | Progress messages |
| Codex CLI | Plugin with a SessionStart hook | Plugin install and reinstall; off survives compaction; no duplicate core on resume or fork (live, 2026-10-14) | Plugin upgrade from a GitHub marketplace; whether hook trust survives an update; fork in off mode or after a core change |
| Hermes | Skill folder `skills/palych`, preloaded with `hermes -s palych` | Install from `skills/palych`, scan SAFE, files identical (v0.22.0, 2026-10-15); preloading inferred from input tokens with the former `packages/hermes/palych` path (v0.16.0, v0.22.0) | Preloading from the new path; `skills.auto_load` with Palych |
| Cursor | Always-applied rule in a local plugin | Loads as a local plugin; plain off answered without tool calls (3.24.18, one run per case) | Marketplace install; the Claude Code plugin inside Cursor |
| `npx skills` | Copies `skills/palych` | Folder install and removal (skills@1.7.2) | — |
| Claude Code band mod | `palych-toggle@palych` from the repository's marketplace, beside the `palych@palych` plugin | Desktop band, switch and `/palych-tab` in a live session from the mod folder; install from GitHub, enabled, and `/palych-tab` answered in a headless run (2.1.304, 2026-10-20); 0.2.0 reading the plugin's saved mode in tests only | Terminal band live (tests only); 0.2.0 beside the plugin live; reply style after the switch |

## Known limitations

- A Codex plugin loads no rules until the user trusts its hook; Codex reports no
  error. How a user persists trust outside `--dangerously-bypass-hook-trust` was
  not checked.
- Since 0.10.0 the plugin is the only automatic route for Claude Code and
  Codex; Palych writes no host instruction files. A block left by an older
  release would load the rules twice: the hook finds its marker and emits a
  one-line notice naming `scripts/remove_global_block.py` instead of the core;
  saved modes still apply. Checked with fixture events only, not in a live host.
- Hermes and Cursor have no hooks: off lasts only for the current conversation.
- The band mod starts at the plugin's saved mode. With the plugin off the
  rules are not in context, so the switch does not turn on; it asks the user to
  type «Включи Палыча». The switch's off is a note to the model, not removal of
  the rules, and is not saved in the plugin. Hiding with `/palych-tab` lasts until the session ends.
- A Codex fork taken before the parent received the core gets no core; a fork
  taken before the parent was switched off inherits off.
- The core adds input tokens to every request (about 2600 in the Claude Code
  pilot). In two weeks of local agent sessions most requests read it from the
  prompt cache: it cost 0.13–0.18 of the uncached price in Claude Code and an
  estimated 0.24–0.28 in Codex. Short chats pay the cache write over fewer
  requests. Subscription usage-limit debits were not measured.

## Quality evidence

Masked pilots on `claude-sonnet-5-5` with same-model assessors (2026-10-13):
against no skill, 86 Palych preferences, 1 no-skill preference and 3 ties over
90 pairs; semantic failures 3 with Palych versus 45 without; output tokens 45.4%
lower. Judge-free shape metrics on the same 180 replies (2026-10-29): the point
was in the first sentence in 95.2% of keyed Palych replies versus 79.8%, with no
deliverable wrappers or closing offers versus 6.7% and 3.3%. Unknown actors and
reasons, and "optional" turning into "safe to skip" (`optional-backup`), were
open after three failed candidate rules. The quality run on the current core
(2026-10-29) found no invented actors and one hedged reassurance in 18 Palych
replies, against at least 11 without a skill; see the development log.
A shorter core that merged the role and route rules failed its pilot
(2026-10-15): it reintroduced invented routes.
A bad/good example in place of the optional and reassurance rules also
failed (2026-10-15): reassurance about skipping came back.
A rule that a label (option 2, step 3) must name its content failed its
pilot (2026-10-16): the current core already named the content, and the
candidate added unsupported claims and about 14% more output.
A rule to put warnings of irreversible effects before the step also failed
(2026-10-16): it moved the warning forward in 4 of 12 replies and added
preparation advice the source does not give. A narrower rule, limited to
effects the source states and banning added preparation advice, was integrated
(2026-10-17): the effect came first in 10 of 12 replies, against 0 for the
previous core.
A rule for replies that wait on the reader's answer was integrated
(2026-10-29): the needed decision came first and the reply ended with one
question in 18 of 18 blocking replies, against 1 and 5 for the previous core.
It raised `output_tokens` by 40% while visible words fell by 8%; the whole rise
is reported thinking tokens, used in 9 of its 18 blocking replies.
On Claude Opus 5.5 (2026-11-05, 42 cases, one repetition, two identical copies
of the block against none): the point came first in 84.4% and 93.8% of keyed
replies against 68.8% without, words halved, and invented actors in guard
cases were 1 and 0 against 4 of 10; the A/A difference between the copies sets
the floor later claims must clear. Removing the named-language tokens from the
core restored Russian final reports on Russian coding tasks (14 of 16 against
5 of 16) with hidden tests 32 of 32 in both arms.
Three candidate rules were piloted on Claude Opus 5.5 (2026-11-27, 264 single
replies, judge-free). A rule to put
working words from notes into the reply's language failed: the current core
already cleared three of four cases, and 6 foreign words stayed against 8. An
estimate form failed: the caveat median stayed at 1.5 against a limit of 1 and
measured results gained a caveat in 3 of 6 replies. A rule to describe code by
behavior and effect, with paths only when the reader asked where, removed code
references from 12 of 12 replies (24 with the current core) and kept them in
6 of 6 guard replies. Run alone against the current core on the same day (120
replies, masked editorial assessment of 60 pairs by the same model), it met all
seven registered conditions: again 0 against 24 references with every key and
number kept, guard replies unchanged, 0 assessor-reported semantic failures on
the new cases against 2. The assessor showed no preference (6 against 5 of 12
target pairs) and reported 3 semantic failures against 1 in the 42 earlier
cases, none about a code location and within the registered allowance. The
owner approved it on 2026-11-27; it is in the core since 0.11.0.
A rule for replies that wait on several decisions failed its first stage
(2026-12-10). It numbered the decisions with lettered options in 12 of 12
replies against 0 and never recommended the irreversible option. But it put a
hint or a confirmation request after the last question in 5 of 12 replies, and
output tokens rose by about 15%. A second wording on the same day put the
question last in 12 of 12, but added 10.7% words on the earlier sets and 26%
output tokens on the new cases, and failed three conditions.

## Still open

- Withdrawn in 0.10.0 with the global-block route; kept as a record. The
  trimmed global block (1120 words, without the plugin-only helper
  paragraph and loading note) passed the 2026-11-05 pilot after a recheck: the
  one failed reading, an invented «разработчики» in `ru-unknown-reason`,
  appeared under the full block at the same rate (3 of 13 each). The guard case
  is noisier than the 2026-10-29/30 runs showed (0 of 15 then). Installed on
  2026-11-05 with 0.9.1 on Mac and clovis (Claude Code `CLAUDE.md` and Codex
  `developer_instructions`, stamp `beee7083…`, 1120 words) through the shared
  skill manager, whose mode script now drops the same passages as
  `scripts/install.py`; replaced by the 0.9.2 block on the same day (next
  item). File-checked only; model use of the installed block is unverified. The draft example and the capacity-price sentence stay in
  the core: without them definitions grew to 32–67 words with extra
  paragraphs.
- Agent sessions: a language named in the core pulls the final report toward
  it. Cores with the word "Russian", up to 0.8.0, led to Russian reports on
  English coding tasks on Claude Sonnet 5.5 (14 of 60 against 0 of 28 without
  a skill, 2026-10-29/30); the 0.9.1 block with "English" led to English
  reports on Russian tasks on Claude Opus 5.5 (Russian in 7 of 16 against 8 of
  8 without the block, 2026-11-05). The core without either word gave Russian
  reports in 14 of 16 on Opus (p = 0.003 against the block in the same run);
  the two misses are both the `intervals` task. Measured in Claude Code only;
  every session in every arm hit one permission denial, so the denial does not
  explain the switch. Released as 0.9.2 and installed on 2026-11-05 on Mac and
  clovis (Claude Code `CLAUDE.md` and Codex `developer_instructions`, stamp
  `0a4a0d20…`, 1105 words) through the shared skill manager's mode script,
  with the released checkout as its source; file-checked only, model use of
  the installed block is unverified. Single replies showed no switch (0 of 63
  on Sonnet, 0 of 126 on Opus).
- The behavior-over-location rule (core since 0.11.0) was tested on single
  replies on one model. Not tested: agent sessions with tools, which the rule
  targets, other models, and whether 3 assessor-reported failures against 1 in
  the earlier sets is noise.
- Reader comprehension testing with the intended audience.
- The complete controlled 20-case, three-repetition comparison with matching
  generation settings.
- Usage-limit debits. Output savings in agent sessions with tool loops: a
  before/after comparison of local Claude Code sessions found no clear change
  (2026-10-17, observational); Codex and clovis were not measured.

Editorial scores are not reader comprehension, and fixture events are not live
host behavior. Historical evidence in `evals/results`, `evals/observations.md`
and `evals/token-usage.md` describes Clear Replies before the rename and stays
unchanged.

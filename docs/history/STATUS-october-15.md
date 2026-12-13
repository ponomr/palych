# Palych — October 15, 2026 and earlier records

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

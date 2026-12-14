# plain omp vs omp+ulw vs omo vs Dori(omo+dori-mode) — measured benchmark, 2026-11-27

Everything below was measured on this machine unless marked **[INFERENCE]**.
Raw artifacts: `/Users/me/omp-dori-sandbox/tmp/bench-omo/` (`runs/<cfg>-<n>/{out.jsonl,time-stderr.txt,result.json,repo/}`, `bench.py`, `agg.py`, `agg.md`, `prompt-sizes-*.json`).

## Bottom line

| (median of 5 runs) | plain omp | omp + ulw | omo (senpi + omo-ai) | dori (omo + dori-mode skill) |
|---|---|---|---|---|
| tests pass | **5/5** | **5/5** | **5/5** | **5/5** |
| total tokens / run | 57,047 | **44,346** | 85,637 | 86,671 |
| first-request context (system + tools + prompt) | **11,491** | 12,617 | 25,465 | 25,770 |
| time to finished answer (agent_end), s | 12.97 | **11.41** | 14.40 | 15.57 |
| wall time to process exit, s | 12.99 | **11.43** | 17.14 (2/5 runs: 39–48 s) | 18.00 (2/5 runs: 45–53 s) |
| startup → first model request, s | **0.28** | 0.30 | 0.58 | 0.55 |
| peak RSS, whole process tree, MB | **368** | 371 | 1,264 | 1,219 |
| peak RSS, main process only (`/usr/bin/time -l`), MB | 369 | 372 | 349 | 349 |
| processes in tree at peak | 1 | 1 | 6–9 | 6–7 |
| API cost reported by the harness, USD | 0.039 | **0.032** | 0.065 | 0.067 |

- **Tokens:** omo/Dori use about 1.5–1.9× the tokens of plain/ulw omp on the same task. Most of that is the per-request context: 25.5k tokens on omo against 11.5k on plain omp, re-sent on every turn. ulw adds +1,126 context tokens to plain omp. In this sample its runs still had fewer turns (median 3 against 4), so its median total came out lower. Treat ulw ≈ plain on tokens; the difference is within turn-count noise.
- **Time:** plain and ulw are about equal (11–13 s). omo/Dori need +1.5–2.5 s to agent_end, plus about 1.9 s of shutdown on every run. In 4 of 10 senpi runs the process hung for another 27–31 s after the answer: the omo.js `session_shutdown` handler overran its budget, and "memory reflection launch failed".
- **Memory:** omp is one ~370 MB process. senpi+omo is a ~1.2–1.4 GB tree: senpi 337 MB, **two `claude` CLI processes, 222 + 257 MB**, a second senpi runtime bundle at 300 MB, codemode kernels and ast-grep-mcp. The tree is **≈3.4× plain omp**.
- **Success:** identical. Every run passed all 10 tests (33 subtests), checked by me with `python3 -m unittest` after each run, and no run modified the test file.
- **Dori skill overhead:** only +305 tokens per request (the skill listing line) while the skill is not invoked. Invoking it would load SKILL.md, 13,054 bytes ≈ 3.3k tokens **[INFERENCE: bytes/4]**, plus any references it reads (52.6 KB in total, up to ≈13k tokens **[INFERENCE]**).

## Configurations (exact)

Common to all runs: model **claude-sonnet-5-5** (Anthropic) via the same Anthropic OAuth access token, copied from `$S/home/.omp/agent/agent.db`. The refresh token was blanked in the copy so it could never rotate the real one. Each run used a fresh throwaway `HOME=…/bench-omo/homes/<cfg>`, with `XDG_{CONFIG,DATA,CACHE,STATE}_HOME` and `TMPDIR` inside it, `env -i` with `PATH=/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin`, and a fresh git repo per run.

| cfg | command (cwd = fresh repo) |
|---|---|
| plain | `$S/bun/bin/omp -p --mode json --model anthropic/claude-sonnet-5-5 "<PROMPT>"`. The throwaway `~/.omp/agent/extensions/` was empty. Checked: asked to list its skills, the agent said NONE, and nothing else loaded. |
| ulw | same + `-e $S/omp-ulw`. Loaded: 26 ULW skills listed, context +1,126 tokens. **Note:** a symlink `~/.omp/agent/extensions/omp-ulw` in the throwaway home was *not* discovered (no skills, identical context), so I used `-e`. |
| omo | `env HOME=… SENPI_CODING_AGENT_DIR=OMO_CODING_AGENT_DIR=PI_CODING_AGENT_DIR=$HOME/.omo/agent CLAUDE_CODE_OAUTH_TOKEN=<copied access token> /Users/me/.bun/bin/bun …/@code-yeongyu/senpi/dist/bundle/cli.js --extension …/omo-ai/plugin -p --mode json --model anthropic-subscription/claude-sonnet-5-5 "<PROMPT>"`. Throwaway `~/.omo/omo.jsonc` = `{"telemetry":{"enabled":false}}`; `settings.json` default provider anthropic-subscription. |
| dori | same as omo, plus a read-only copy of `dori-mode/SKILL.md` + `references/` in the throwaway `~/.agents/skills/dori-mode`. Scripts were not copied, and `dori boot` and every dori-mode script were never run. Discovered: skills 29 → 30. |

PROMPT (identical for all): `Implement the three functions in durations.py so that \`python3 -m unittest -v\` passes. Do not modify test_durations.py. Run the tests to confirm before you finish.`

Task repo (`template/`): `durations.py` with `parse_duration`, `format_duration` and `total_seconds` stubbed to `NotImplementedError`. `test_durations.py` has 10 tests, 33 subtests, covering units d/h/m/s, whitespace and case, bare integers, ordering and duplicate errors, negatives, floats, `None`, `bool`, and round-trip.

Run order: one warm-up per config (`w0`, excluded from the stats), then 5 rounds interleaved plain → ulw → omo → dori.

### Versions
- omp 19.1.1 (`$S/bun/bin/omp`)
- omp-ulw 0.1.0, git 8d678bd (2026-11-13)
- senpi `@code-yeongyu/senpi` 2026.11.6-3, run on bun 1.4.3 (`/Users/me/.bun/bin/bun`)
- omo-ai 5.1.65 (`plugin` = `@code-yeongyu/omo-senpi` 5.1.65)
- claude CLI 2.1.322 (`/opt/homebrew/bin/claude`, spawned by omo's anthropic-subscription provider)
- dori-mode-scripts 0.1.0 (not executed)
- macOS 27.2.1, Apple M4, 16 GB

### How each number was measured
- **wall_s**: from Python `Popen` to process exit; matches `/usr/bin/time -l` "real".
- **agent_end_s**: time from process start to the `agent_end` JSON event, timestamped when the line arrived on stdout.
- **exit_lag_s** = wall − agent_end.
- **startup → first request**: omp uses the first assistant message `timestamp` (set when the request starts, ~12 ms after the user message). senpi uses `timing.requestedAt`. Both are compared with the process start.
- **time_l_maxrss**: `/usr/bin/time -l` maximum resident set size of the direct child (omp or bun).
- **tree_peak_rss**: sum of RSS over the whole descendant tree, sampled every 200 ms with `ps`. Detached daemons (lsp-daemon) were also tracked; none overlapped the sampling window.
- **Tokens**: summed `usage` of every assistant `message_end` in the JSON stream (input + output + cacheRead + cacheWrite). I cross-checked them against the session files. omp sessions had no extra `model_usage` (aux) calls in measured runs. senpi sessions had the same 3–4 assistant messages and nothing else. Subagents were not used in any run.
- **first_request_context_tokens**: input + cacheRead + cacheWrite of the first request. This is system prompt + tools + injected context + the prompt.
- **Success**: after each run, `python3 -m unittest -q` in the run repo, plus `git diff --quiet HEAD -- test_durations.py`.

## Full results (5 measured runs each)

| metric (median (min–max)) | plain | ulw | omo | dori |
|---|---|---|---|---|
| wall_s | 12.99 (9.92–20.54) | 11.43 (10.29–13.57) | 17.14 (15.09–48.11) | 18.00 (16.51–52.86) |
| agent_end_s | 12.97 (9.89–20.51) | 11.41 (10.27–13.55) | 14.40 (12.43–20.24) | 15.57 (14.30–21.53) |
| exit_lag_s | 0.02 (0.02–0.03) | 0.02 (0.01–0.02) | 1.89 (1.44–27.87) | 1.88 (1.87–31.33) |
| startup_to_first_request_s | 0.28 (0.24–0.40) | 0.30 (0.26–0.42) | 0.58 (0.54–0.62) | 0.55 (0.54–0.62) |
| time_l_maxrss_mb | 369 (351–397) | 372 (361–378) | 349 (339–375) | 349 (343–363) |
| tree_peak_rss_mb | 368 (351–392) | 371 (360–378) | 1,264 (1,178–1,421) | 1,219 (1,176–1,384) |
| requests (model turns) | 4 (3–7) | 3 (3–4) | 3 (3–4) | 3 (3–4) |
| first_request_context_tokens | 11,491 (fixed) | 12,617 (fixed) | 25,465 (25,465–25,471) | 25,770 (25,770–25,773) |
| input | 10 (8–16) | 8 (8–10) | 6 (6–8) | 6 (6–8) |
| output | 1,420 (1,187–1,819) | 1,313 (1,181–1,509) | 1,934 (1,673–2,946) | 1,987 (1,931–3,057) |
| cacheRead | 50,869 (35,675–97,266) | 39,052 (34,562–55,367) | 68,131 (67,926–107,603) | 68,735 (68,732–99,491) |
| cacheWrite | 4,670 (4,013–5,370) | 4,105 (3,464–8,555) | 15,556 (14,430–28,020) | 15,942 (15,888–19,641) |
| total_tokens | 57,047 (40,883–104,471) | 44,346 (43,892–61,672) | 85,637 (84,075–138,577) | 86,671 (86,580–122,197) |
| cost USD (harness-reported) | 0.039 (0.032–0.049) | 0.032 (0.032–0.051) | 0.065 (0.060–0.110) | 0.067 (0.066–0.090) |
| tests pass | 5/5 | 5/5 | 5/5 | 5/5 |
| test file modified | 0/5 | 0/5 | 0/5 | 0/5 |

### Raw table

| config | run | rc | wall_s | agent_end_s | exit_lag_s | startup_s | time_l_maxrss_mb | tree_peak_rss_mb | nproc | requests | first_ctx | input | output | cacheRead | cacheWrite | total_tokens | cost | tests_ok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | 1 | 0 | 13.26 | 13.24 | 0.02 | 0.28 | 369.2 | 368.3 | 1 | 4 | 11491 | 10 | 1420 | 50880 | 4842 | 57152 | 0.0387 | True |
| plain | 2 | 0 | 20.54 | 20.51 | 0.03 | 0.28 | 397.2 | 392.5 | 1 | 7 | 11491 | 16 | 1819 | 97266 | 5370 | 104471 | 0.0494 | True |
| plain | 3 | 0 | 12.99 | 12.97 | 0.02 | 0.25 | 382.7 | 381.6 | 1 | 4 | 11491 | 10 | 1498 | 50869 | 4670 | 57047 | 0.0388 | True |
| plain | 4 | 0 | 9.92 | 9.89 | 0.03 | 0.24 | 353.2 | 352.4 | 1 | 3 | 11491 | 8 | 1187 | 35675 | 4013 | 40883 | 0.0315 | True |
| plain | 5 | 0 | 11.32 | 11.30 | 0.02 | 0.40 | 351.3 | 350.7 | 1 | 3 | 11491 | 8 | 1277 | 35675 | 4121 | 41081 | 0.0328 | True |
| ulw | 1 | 0 | 11.71 | 11.70 | 0.01 | 0.26 | 371.7 | 371.0 | 1 | 3 | 12617 | 8 | 1313 | 34562 | 8555 | 44438 | 0.0508 | True |
| ulw | 2 | 0 | 11.43 | 11.41 | 0.02 | 0.32 | 366.8 | 366.1 | 1 | 3 | 12617 | 8 | 1368 | 39052 | 3464 | 43892 | 0.0315 | True |
| ulw | 3 | 0 | 10.29 | 10.27 | 0.02 | 0.42 | 361.0 | 360.3 | 1 | 3 | 12617 | 8 | 1181 | 39052 | 4105 | 44346 | 0.0322 | True |
| ulw | 4 | 0 | 13.57 | 13.55 | 0.02 | 0.30 | 372.7 | 371.8 | 1 | 4 | 12617 | 10 | 1509 | 55367 | 4786 | 61672 | 0.0398 | True |
| ulw | 5 | 0 | 10.45 | 10.43 | 0.02 | 0.26 | 378.3 | 378.3 | 1 | 3 | 12617 | 8 | 1183 | 39052 | 4089 | 44332 | 0.0321 | True |
| omo | 1 | 0 | 39.44 | 12.43 | 27.01 | 0.56 | 374.7 | 1420.8 | 8 | 3 | 25468 | 6 | 1673 | 68131 | 16611 | 86421 | 0.0651 | True |
| omo | 2 | 0 | 17.14 | 15.70 | 1.44 | 0.62 | 346.4 | 1177.7 | 6 | 3 | 25471 | 6 | 1934 | 68141 | 15556 | 85637 | 0.0651 | True |
| omo | 3 | 0 | 48.11 | 20.24 | 27.87 | 0.58 | 357.0 | 1386.1 | 9 | 4 | 25465 | 8 | 2946 | 107603 | 28020 | 138577 | 0.1103 | True |
| omo | 4 | 0 | 16.17 | 14.40 | 1.77 | 0.62 | 349.0 | 1197.7 | 6 | 3 | 25465 | 6 | 1942 | 68123 | 15539 | 85610 | 0.0651 | True |
| omo | 5 | 0 | 15.09 | 13.20 | 1.89 | 0.54 | 338.8 | 1263.8 | 7 | 3 | 25465 | 6 | 1713 | 67926 | 14430 | 84075 | 0.0600 | True |
| dori | 1 | 0 | 17.45 | 15.57 | 1.88 | 0.55 | 344.1 | 1175.8 | 6 | 3 | 25770 | 6 | 1987 | 68733 | 15895 | 86621 | 0.0665 | True |
| dori | 2 | 0 | 44.98 | 14.30 | 30.68 | 0.55 | 350.6 | 1377.1 | 7 | 3 | 25773 | 6 | 1931 | 68750 | 17104 | 87791 | 0.0690 | True |
| dori | 3 | 0 | 16.51 | 14.64 | 1.87 | 0.62 | 348.9 | 1218.7 | 6 | 3 | 25770 | 6 | 1954 | 68732 | 15888 | 86580 | 0.0661 | True |
| dori | 4 | 0 | 52.86 | 21.53 | 31.33 | 0.55 | 363.4 | 1384.1 | 7 | 4 | 25773 | 8 | 3057 | 99491 | 19641 | 122197 | 0.0896 | True |
| dori | 5 | 0 | 18.00 | 16.13 | 1.87 | 0.54 | 343.0 | 1198.7 | 7 | 3 | 25770 | 6 | 1988 | 68735 | 15942 | 86671 | 0.0666 | True |

Warm-up runs (`w0`, excluded from the stats), wall s / tree MB / total tokens / tests:
- plain: 14.0 / 375 / 56,995 / OK
- ulw: 14.6 / 509 / 61,821 / OK. The first ULW load also made 14 `skill-description` aux calls (3,095 tokens), one-time and cached afterwards.
- omo: 17.1 / 1,220 / 84,577 / OK
- dori: 22.5 / 1,439 / 86,489 / OK, with startup 2.44 s because the first run unpacks senpi's runtime into the home (~590 MB on disk per home).

## Context breakdown

- plain omp: 11,491 tokens on the first request; 12 tools declared (11 active); no skills.
- ulw: +1,126 tokens, from the 26 ULW skill listings plus the claude-sonnet-5-5 model preset.
- omo, from `senpi --print-prompt-sizes` (zero model calls; `prompt-sizes-omo.json`): estimated 17,963 tokens:
  - tools 11,110 (17 tools)
  - skills 3,100 (29)
  - core 2,864
  - terminal extension 674
  - other ~215

  The measured first request is 25,465 tokens. The ~7.5k gap is added on the request path: the omo `anthropic-subscription` provider runs requests through the spawned `claude` CLI (`api: claude-sdk-oauth`), and two custom context messages are injected (`<omo-senpi-task>`, `<environment_context>`). **[INFERENCE]** The gap is mostly the claude CLI/SDK path. I did not capture the raw request.
- dori: +305 measured tokens per request (+178 estimated), all from one more skill listing (skills 29 → 30, +712 bytes). The body is loaded only if the skill is invoked (see Bottom line).
- Prompt caching: omo writes ~15.5k cache tokens per run against ~4.6k for omp. Part of omo's prefix is per-session, so it cannot be reused across sessions. Each new omo lane pays ~3× more cache-write.

## Caveats / what differs besides the extension layer

1. **Different request path for omo:** this is not "omp + plugin". senpi's anthropic-subscription provider drives the Claude Code CLI 2.1.322 as a subprocess. senpi signs out plain `anthropic` OAuth entries in `auth.json`: it moved my copied entry to a backup and failed with "No API key found". So the omo runs authenticate through `CLAUDE_CODE_OAUTH_TOKEN` (the env slot of anthropic-subscription), which is the same mechanism 새싹 uses: provider anthropic-subscription. That CLI path accounts for ~480 MB RSS and part of the context overhead.
2. **Thinking level differs by default:** senpi used `thinkingLevel: medium`; omp used effort `high`. I left each harness at its default, which is what the owner gets out of the box. Despite omp's higher setting, its outputs were shorter.
3. **The ULW workflow itself was not exercised.** I used the same neutral prompt everywhere, and print-mode initial text bypasses the ULW input hook. The ulw numbers therefore measure the *always-on* cost of the extension (model preset + skills), not a `/ulw` or `ulw set goal and work` run. The same applies to omo's ulw keyword.
4. The task is small (one file, three functions, 3–7 turns). Fixed per-request overhead (context size) dominates. On long lanes the token ratio should follow the context ratio (~2.2× omo vs plain per request) **[INFERENCE]**.
5. n = 5 per config. Turn-count variance (3 vs 4 vs 7 turns) moves total tokens by ±50% inside a config, so the per-request context and RSS numbers are the stable signals. The omo/dori shutdown hang (≈27–31 s) appeared in 2/5 runs each.
6. omo's MCP servers (context7, grep_app; lazy) were registered but never called. The tools actually used were read/edit/write/eval on omo and read/edit/bash on omp. omo telemetry was disabled in the throwaway `omo.jsonc`. The claude CLI contacted Anthropic endpoints (policy-limits, remote-settings) as part of its normal start.

## Isolation incidents (read this)

- **Real-home write by senpi, then reverted.** My first two senpi smoke calls (`--help` and `--print-prompt-sizes`, 02:03:18–02:03:39) ran with HOME set to the throwaway dir but *without* `SENPI_CODING_AGENT_DIR`. senpi resolves its agent dir by walking **up from cwd** to the nearest `.senpi/agent` directory. Because `/Users/me/.senpi/agent` exists (it held only `senpi-crash.log`), it wrote there:
  - a runtime install
  - an empty `auth.json`
  - cache, logs, kill-guard and extensions dirs
  - 2 smoke session files with no real data

  I deleted exactly the items created in that window. `~/.senpi/agent` again holds only `senpi-crash.log` (Nov 22); only the directory mtime changed. No real-home process was signalled. Every later senpi run set `SENPI/OMO/PI_CODING_AGENT_DIR` explicitly, and I checked `~/.senpi`, `~/.pi` and `~/.claude` (by mtime) after each batch: no writes from our runs. Claude CLI state went to the throwaway `HOME/.claude*`.
- **omp reads skills from ancestor directories outside git repos.** In a non-git cwd under /Users/me, omp discovered the real-home skills (dori-mode, hallmark, …), read-only. Inside a git repo, discovery stops at the repo root. All benchmark runs used per-run git repos, and I verified that the plain agent listed no skills.
- Real-home binaries under `~/.bun/install/global/node_modules` and `/opt/homebrew/bin/claude` were executed read-only.

## Cleanup
- Throwaway homes deleted (`bench-omo/homes`, 1.6 GB). They held both credential copies (the agent.db copies for plain/ulw) and senpi/claude state.
- The token was passed to omo/dori only as an env var. I searched all remaining bench files for the token string: no match.
- No leftover processes from our runs: I checked for processes referencing `bench-omo/homes` and for lsp-daemons.
- Free disk after the runs: 89 GB.

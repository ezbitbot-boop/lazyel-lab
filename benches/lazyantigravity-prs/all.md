<!-- PR #11 OPEN feat/carbon merged=- url=https://github.com/owner-org/LAZYANTIGRAVITY/pull/11 -->
# docs(models): add Gemini 4 Carbon to the Antigravity model table and catalog

LAZYANTIGRAVITY 모델 표/카탈로그에 Gemini 4 Carbon 을 추가합니다.

- model-catalog.json: availableModels 에 carbon low/medium/high, argon 프로필 readme-table 템플릿에 Carbon 행
- README.md: apply-model-profile.mjs argon 으로 재생성한 결과

No test: 데이터/문서 변경이며 기존 test/model-profile.test.mjs 와 aggregate-model-catalog.test.mjs 가 그대로 통과(8/8, --check 포함).

<!-- PR #10 OPEN feat/hypercore-more merged=- url=https://github.com/owner-org/LAZYANTIGRAVITY/pull/10 -->
# hypercore 2차: 반박 기록·UI 슬롭 검토기·실패 분류 등 7건 (8,12,17,18,19,22,24)

hypercore(alpoxdev/hypercore, MIT, 고정 SHA 2d305cbf) 2차 아이디어 이식. 문구는 다시 썼고 NOTICE에 출처 표기.

- 8: ulw-research report-gates에 고위험 주장 반박 기록과 partial 상태.
- 12: media-mcp receipt에 `source_label`(테스트 1건).
- 17: visual-qa/scripts/ui-slop.mjs 검토 전용 탐지기(42규칙, 항상 exit 0, 테스트 7건).
- 18: visual-qa에 [product]/[evidence] 태그, 빌더 사유 비공개, self (degraded).
- 19: korean_orphan_particle 검토 항목(체크리스트, 게이트 코드 아님).
- 22: image-prompt 생성 전 사전 검사.
- 24: ulw-loop failure_class 규약(문서, CLI 미강제).
- 건너뜀: 13(mass-ulw에 이미 쓰기 범위 분리 있음).

## 시험
- node --test: 350 → 358, 실패 2건은 변경 전과 동일. vitest 35/35, doctor 동일, skills 드리프트 없음.
- 더미 코퍼스 전후 결과 바이트 동일.

기준 브랜치가 feat/hypercore-ideas입니다. 1차 PR을 먼저 머지하면 이 PR은 main으로 바뀝니다.

No test: 문서 규칙 변경분은 동작 변경이 없음(스크립트 변경분은 위 테스트 포함).
상세: 레인 보고서 hc2-lazyantigravity.md


<!-- PR #9 OPEN feat/hypercore-ideas merged=- url=https://github.com/owner-org/LAZYANTIGRAVITY/pull/9 -->
# feat: hypercore 아이디어 이식 (handoff, 지문 기반 증거, 검증자 표기, 단계 전달)

## 요약
hypercore(MIT, alpoxdev, 고정 커밋 `2d305cbf5db72e337189aa584b363bb9ced2d9bc`) 검토에서 나온 lazyargon 시리즈 업데이트 제안 중 LAZYANTIGRAVITY 대상 4건(1, 2, 6, 7)을 적용했습니다. 새 스킬은 handoff 하나만 추가했고 나머지는 기존 스킬(ulw-loop, mass-ulw)과 start-work 지시문, 기존 evidence-map 스크립트를 확장했습니다. 머지는 리드가 합니다.

## 아이디어별 변경
- **1. handoff 메모 + cold-read 검사**: 새 `shared-skills/skills/handoff/SKILL.md`(`skills/handoff`로 materialize). 원본 `skills/hyper-handoff/rules/cold-read-and-resume.md`, `SKILL.md`. 변경점: 메모 위치를 `.omo/handoff/<slug>/`로, 독자를 `invoke_subagent`(flash, 메모+6개 질문만 전달)로, 헤더의 `HEAD:`/`Dirty:`는 아래 2번의 `--fingerprint` 값을 쓰도록 바꿨습니다. 6개 질문, 수리 최대 2회, 서브에이전트 없을 때 self 검사, 재개 시 지문 비교, 권한 규칙(메모는 증거일 뿐 권한 아님)은 유지하고 길이를 줄여 다시 썼습니다.
- **2. 지문 기반 stale 증거**: 원본 `skills/hyper-loop/rules/evidence-binding.md`(+ verify-loop-state.sh의 snapshot 개념). `components/session-tree/src/snapshot.ts`를 먼저 확인했습니다. 작업 트리를 해시하지만 호출마다 커밋과 ref를 만들어 읽기 전용 검사에 쓸 수 없어서 재사용하지 않고, 제외 디렉터리(`.omo`, `.lazyantigravity`, `.lazycodex`)만 같게 맞췄습니다. bash+jq 대신 Node로 `scripts/lib/evidence-binding.mjs`를 새로 쓰고 `scripts/lazyantigravity-evidence-map.mjs`에 `--fingerprint`, `--record`, `--check-ledger`를 추가했습니다(`tree`+`diff_sha256`, 코드가 바뀌면 `stale`로 exit 1). 기존 `--json`/기본 동작은 그대로입니다. 설명은 `ulw-loop/references/evidence-binding.md`, ulw-loop SKILL.md에서 링크합니다.
- **6. 정직한 검증자 표기**: 원본 `skills/hyper-mass/rules/run-and-recovery.md:13,17`. ulw-loop과 mass-ulw 최종 판정에 `verifier: self (no subagent capability)`, 결정적 검사만 허용, `maker-checker not available` 문구를 넣었습니다.
- **7. 산출물 경로 단계 전달**: 원본 `skills/hyper/rules/stage-handoff.md:5-22`. 이 저장소에는 `skills/start-work/SKILL.md`가 없고 start-work는 `components/start-work-continuation/directive.md`(훅 지시문)뿐이라 거기에 단계 사이 산출물 경로 전달, 시작 시 `워크플로: A -> B (근거: ...)` 한 줄, 컨텍스트가 차면 handoff 사용을 추가했습니다.
- 출처 표기: 루트 `NOTICE` 신규(hypercore MIT 전문, 저작권 문구, 출처 URL, 고정 SHA), 적용 파일마다 한 줄 출처 주석. CHANGELOG 추가.

## 테스트
- clean main 기준선: `npm ci && npm run build && npm test` 모두 exit 0 (node:test 344건 + 5건, vitest 35건 통과).
- 변경 후: `npm run check`(build, hook 정책, 모델 프로필, skills-drift, contract-drift, test, 컴포넌트 15/15) exit 0, node:test 350건 fail 0, vitest 35건 통과.
- 새 테스트 `test/evidence-binding.test.mjs` 6건: 원장에 행을 추가해도 fresh 유지, 추적 파일 수정/새 파일 추가 시 stale(exit 1), 재기록하면 최신 행 우선, fail/blocked/목록에만 있는 항목/빈 artifact는 pass가 아님, 커밋 없는 저장소, 깨진 원장 줄.
- `test/sync-skills.test.mjs`의 스킬 목록에 handoff를 추가했습니다(새 스킬로 인해 낡은 목록).
- No test: handoff 스킬, mass-ulw/ulw-loop 문구, start-work 지시문은 문서/프롬프트 변경이라 문구를 고정하는 테스트를 만들지 않았습니다.

## 의도적으로 넘긴 것
- hypercore의 592줄 verify-loop-state.sh 전체(goal/final 모드, goals.json 스키마)는 가져오지 않았습니다. 이 저장소의 ulw-loop CLI가 이미 목표 상태를 관리하므로 지문 행과 검사만 가져왔습니다.
- ulw-loop CLI 자체에 stale 거부를 연결하지 않았습니다(별도 TS 컴포넌트 변경이라 범위 밖). 지금은 스킬이 `--check-ledger`를 최종 판정 전에 실행하라고 지시하는 수준입니다.
- 참고(범위 밖 발견): `skills/start-work/SKILL.md`가 없는데 directive.md가 그 경로를 안내합니다.
- 라이선스: 이 저장소는 all-rights-reserved 상태이므로 NOTICE에는 hypercore 항목만 두었습니다.


<!-- PR #8 MERGED fix/windows-ci-20261108 merged=2026-11-08T05:27:55Z url=https://github.com/owner-org/LAZYANTIGRAVITY/pull/8 -->
# CI 수정: Windows 잡 테스트 실패 4건 (줄바꿈 LF 고정, .cmd probe)

## 요약
`main`의 `windows (node 22)` 잡 Test 단계에서 4건이 실패하던 원인을 고쳤습니다 (run 41746554565).

## 원인과 수정
1. **skills 바이트 동일성 드리프트** (`ulw-loop/agents/openai.yaml`)
   - 원인: 루트 `.gitattributes`에 `*.yaml`/`*.js` 규칙이 없어 Windows 체크아웃(autocrlf)에서 `skills/` 쪽만 CRLF로 변환됨. 컴포넌트 원본은 하위 `.gitattributes`(eol=lf)로 LF 유지 -> 바이트 불일치. `components/*/dist/cli.js`도 같은 이유로 CRLF 경고 발생.
   - 수정: `.gitattributes`에 js/cjs/yaml/yml/toml/txt/csv/jsonl/tmpl/go를 `text eol=lf`로 추가 (인덱스는 이미 LF라 내용 변경 없음, `git add --renormalize`로 확인).
2. **lazyantigravity 바이너리 probe 테스트 2건** (doctor-runtime #99, #100)
   - 원인: 테스트의 가짜 바이너리가 `#!/bin/sh` 스크립트라 Windows에서 실행 불가 -> probe 결과 null.
   - 수정: win32에서는 `.cmd` 래퍼 + node 핸들러(`process.execPath`)로 동일한 서브커맨드 응답을 만들도록 `fakeBinary` 분기 추가. Unix 경로는 그대로.
3. **doctor 통합 e2e (ORGANIC STEP 5) warn**
   - 원인: `npm test`는 PATH에 `node_modules/.bin`을 추가하고, Windows에서는 여기에 `lazyantigravity.cmd` 셸 shim이 있음. `runtime.mjs`가 이를 `shell` 없이 `spawnSync`해서 Node 22에서 EINVAL(CVE-2024-27980 대응) -> probe 오류 -> runtime 섹션 warn -> 전체 status가 warn.
   - 수정: `scripts/lazyantigravity-doctor/runtime.mjs`에서 win32의 `.cmd/.bat`은 `shell: true`(경로 인용)로 실행.

## 검증
- 로컬(macOS, Node 25): `node --test test/doctor-runtime.test.mjs` 4/4 통과 (Unix 경로 무회귀).
- Windows 동작은 이 PR의 `windows (node 22)` 잡으로 확인합니다.
- 테스트 변경: `test/doctor-runtime.test.mjs` (Windows용 가짜 바이너리).

merge는 하지 않았습니다.

<!-- PR #7 MERGED fix/ci-20261108 merged=2026-11-08T05:27:51Z url=https://github.com/owner-org/LAZYANTIGRAVITY/pull/7 -->
# CI 수정: Node 20 잡의 --experimental-strip-types 실패

## 원인
CI(`test (node 20)` 잡)가 "Check forbidden TypeScript syntax" 단계에서 `node: bad option: --experimental-strip-types` 로 즉시 실패합니다 (setup-node가 받은 Node 20.20.2는 이 플래그를 지원하지 않음). 워크플로 주석의 "Node >=20.19" 가정이 틀렸습니다. 이 때문에 node 20 잡의 이후 단계(테스트/빌드 등)가 전부 건너뛰어졌습니다.

## 수정
- `.github/workflows/ci.yml`: 해당 단계에 `if: matrix.node != '20'` 추가 + 주석 정정. 이 검사는 Node 버전과 무관한 소스 정적 검사이며 Node 22(test, windows 잡)에서 계속 실행됩니다.

## 검증
- 로컬(Node 25.8.1)에서 같은 명령 실행: `No violations in 304 file(s).`
- YAML 파싱 확인. 로그: run 41746554565 의 node 20 잡 로그로 원인 확인.

No test: 워크플로 설정 변경이라 단위 테스트 대상이 아니며 PR CI 실행으로 검증합니다.

## 주의 (별도 사안, 이 PR 범위 밖)
`windows (node 22)` 잡은 `Test` 단계에서 별도로 실패합니다 (skills byte-identical drift, lazyantigravity 바이너리 probe, doctor 등 Windows 전용 테스트 실패). 코드/테스트 판단이 필요해 이 PR에서는 건드리지 않았습니다. 따라서 이 PR의 CI도 windows 잡은 계속 빨간색일 수 있습니다.


<!-- PR #6 MERGED fix/drop-gpt-oss-120b merged=2026-11-08T05:32:10Z url=https://github.com/owner-org/LAZYANTIGRAVITY/pull/6 -->
# fix(model-catalog): drop gpt-oss-120b before Antigravity removes it on 2026-11-02

## 요약
Antigravity 공식 모델 문서([antigravity.google/docs/models](https://antigravity.google/docs/models), 2026-10-21 확인)에서 GPT-OSS-120b 행에 각주 "Will be removed on November 2, 2026"이 붙어 있다. 이 모델이 `roles.fallback.fallbackChain`의 두 번째 단계에 남아 있어, 쿼터가 소진되면 폴백이 사라진 모델을 가리키게 된다.

## 변경
- `model-catalog.json`: `fallbackChain`과 `availableModels`에서 `gpt-oss-120b` 제거. 최종 폴백은 `gemini-3.7-flash-low`
- `components/rules/src/post-compact-budget.ts` (+dist): `gpt-oss-120b` 예산 행 제거
- `test/lazyantigravity-test.test.mjs`: 허용 모델 정규식에서 `^gpt-oss` 제거
- CHANGELOG Unreleased에 기록

## 테스트
- `npm test` 340 pass / 0 fail
- `npm run test:components` 15/15
- `npm run audit:model-profile` 통과

🤖 Generated with [Claude Code](https://claude.com/claude-code)

<!-- PR #5 OPEN feat/harness-adoptions-2026-10 merged=- url=https://github.com/owner-org/LAZYANTIGRAVITY/pull/5 -->
# feat(ulw): harness adoptions from external harness review + transcribe.cpp STT

## 요약
외부 하네스(dryforge·FableCodex·paperthin·Gajae Code·Letta Code·DeepSeek Harness)를 분석해 빠진 메커니즘만 반영. 외부 문구는 복사하지 않음(FableCodex는 AGPL).

## 커밋
1. **ulw: 계획의 Test decision 존중 / 소유자 결정 게이트 / 결정 열거**
   - ulw-plan이 TDD·tests-after·none을 묻고도 ulw-loop·start-work가 strict TDD를 강제하던 모순 해소. 기존 동작 baseline pin은 항상 필수
   - 한 파일·동작 변경 없는 기계적 단위는 직접 처리(`direct: <reason>` 기록)
   - Metis 결과 중 소유자 결정을 바꾸는 것은 조용히 반영하지 않고 사용자에게 다시 물음. 근거 없는 결정은 brief에 `Assumed`로 표시
   - intent-clear: 컴포넌트별 4렌즈 결정 열거, 빠진 렌즈는 `N/A — 이유`
   - 게이트는 보험, "다음에 하겠다" 종료 금지, self-audit은 부류 단위 교훈
2. **memory**: 최근 20개 고정 → 8KB 예산(preference > rule > gotcha > fact, 최신순, 원 순서 유지)
3. **mass-ulw**: 4개 초과 웨이브는 spawn receipt, 노드별 RETURN 상한·STATUS
4. **media-mcp**: transcribe.cpp 로컬 STT 백엔드(`backend: "transcribe"`, Qwen3-ASR GGUF). transcribe-cli는 위치 인자 + `-o`라 별도 argv

## 테스트
- 루트 `npm test` 352개 중 348 pass / 0 fail(4개 건너뜀), `test:components` 15/15, ulw-loop vitest 434/434, memory 8/8
- audit: skills-drift(523 files byte-identical), hook-policies, model-profile, contract-drift 통과
- `package-smoke.test.ts`의 "strict TDD" 단언은 새 계약 단언으로 교체

## 보류
- 증거를 작업공간 지문에 묶는 안: 단위마다 커밋하는 흐름에서는 이전 증거가 매번 무효화됨 → 최종 리뷰 스냅샷 방식으로 별도 설계 필요



## 2차 추가 (2026-10-21)
main을 병합했다(9c5c9fd). main의 27387d9가 `start-work` 스킬을 삭제했으므로 그 삭제를 따랐다.

1. **fix(ultrawork):** `ulw-plan`, `$ulw-loop`, `mass-ulw` 같은 스킬 이름, `>` 인용, `[REPORT]` 릴레이, 따옴표 안의 "ulw"로는 ultrawork가 켜지지 않는다. 단독 키워드만 켠다.
2. **feat(start-work-continuation):**
   - 같은 오류가 2회이거나 실패가 3회면 해당 작업을 `- [~]`(막힘)로 표시하고 `task-blocked`를 기록한 뒤 다음 작업으로 넘어간다.
   - 지시문 3단계가 삭제된 `skills/start-work/SKILL.md`를 가리키던 것을 고쳤다.
3. **feat(ulw):**
   - 계획 리뷰는 진전이 없으면 멈추고 남은 문제를 사용자에게 넘긴다. `review_round_limit`는 상한으로 유지한다.
   - mass-ulw: 인프라 문제로 죽은 노드는 최대 2회 재시도한다.
   - self-audit: 수정 항목을 helped/hurt/no effect/confounded로 귀속한다.
4. **feat(memory):** API 키, 토큰, JWT, 개인키, password= 같은 비밀값의 메모리 저장을 차단한다. active-learning 승격 후보에서도 제외한다.
5. **feat(hooks):** `git-bypass-guard`가 모든 OS에서 `--no-verify`, `commit -n`, `core.hooksPath` 우회를 막는다. 응답은 Antigravity와 Codex/Claude 각각의 형식으로 보낸다.

참고 출처: oh-my-openagent(Sustainable Use License, 동작만 참고), GSD(MIT), Harness²(Apache-2.0), Hindsight(MIT), ECC(MIT). 코드와 문구는 복사하지 않았다.

테스트: `npm test` 347 pass / 0 fail, `test:components` 15/15, `verify:hook-policies` 및 `audit:skills-drift` 통과

🤖 Generated with [Claude Code](https://claude.com/claude-code)

<!-- PR #1 MERGED feat/integrate-image-prompt-skill merged=2026-08-14T03:01:12Z url=https://github.com/owner-org/LAZYANTIGRAVITY/pull/1 -->
# feat: Antigravity-first ULW + Gemini 3.7 Flash defaults (v0.3.2)

## Summary
- Make **Gemini 3.7 Flash (High)** the Antigravity default for planner/worker/researcher/default; verifier stays **3.1 Pro**; Opus is escape-hatch only.
- Align ULW for Antigravity: `PLUGIN_ROOT` + Windows bootstrap, `invoke_subagent`-first skills, Codex details moved to `references/codex.md`.
- Harden runtime: `.omo/ulw-loop/checkpoints`, `antigravity:`/`gemini:`/`codex:` start-work sessions, expanded hook matchers, Stop `ulw-readiness` warnings, `sync-omo-mirror`, remote MCP guidance.
- Bump plugin to **v0.3.2**; `perRoleRouting.antigravity.supported=false` (hint-only).

## Test plan
- [ ] `node components/ulw-loop/dist/cli.js ulw-loop help` from plugin root
- [ ] `/ulw` shows 3.7 Flash session recommendation; no `spawn_agent` in AG skill path
- [ ] Create boulder with `antigravity:<session>` and confirm Stop continuation fires
- [ ] Spot-check hooks include ulw-readiness; checkpoints under `.omo/ulw-loop/checkpoints/`


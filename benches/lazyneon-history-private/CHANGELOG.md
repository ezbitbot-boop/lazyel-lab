# Unreleased

- 로컬 CI: GitHub Actions가 소유자 결정으로 꺼져 있어 `scripts/ci-local.sh`가 `core-tests.yml`의 검사(Node 20–25마다 `npm run test:first`, `npm test`)를 이 Mac에서 실행한다. `scripts/install-hooks.sh`로 켜는 pre-push 훅이 푸시하는 커밋을 검사해 실패하면 푸시를 막는다(긴급 시 `SKIP_LOCAL_CI=1`). macOS만 검증.
- write_chunk 가드를 `LAZYNEON_DISABLE_WRITE_CHUNK_GUARD=1`로 끈 경우에도 stdin 페이로드를 끝까지 읽은 뒤 통과시킨다. 읽지 않고 종료하면 OS 파이프 버퍼(macOS 16 KB)를 넘는 쓰기 페이로드에서 호스트 쪽 쓰기가 EPIPE로 실패했다(macOS Node 20·21·23에서 `r6-pre-tool-use` 실패). 25 KB·256 KB 회귀 테스트 추가.

# 0.3.0 — 2026-11-20

- Independent LazyNeon core: .lazyneon state, LAZYNEON variables, core-owned guards.
- Gate/tier enforcement, compound gate steps, long-context and summary routing.
- Honest doctor statuses, external receipt targets, shared rule budgets and Neon procedures.

# Changelog

## 0.2.0 — 2026-11-20

- 소유자 요청으로 Argon 라우팅 제거, Neon 게이트와 Hydrogen 실행 워커 분리. 과거 측정 원문은 docs/model-routing.md에 보존.
- 공식 Neon ID·사고 수준·HTTP 400 제약·통합 토큰 한도·Interactions 연속 작업 명시. 통과율은 [미측정].
- doctor 모델 매핑·workspace RPC 오류·가드 동기화 안내 수정. 쓰기 가드 환경변수 및 병렬 실행 회귀 테스트 추가.

## 0.1.0 — 2026-11-19

- forked from LazyArgon 41eb133 (MIT), 원 개발자 owner-org.
- LazyNeon 이름, lazyneon CLI, .lazyargon 상태 경로, LAZYNEON 환경변수 적용.
- [미측정] Google 출시 글 기반 Neon Orchestrator 및 Hydrogen 실행 워커 라우팅. Argon/Carbon 실측 근거와 폴백 보존.
- Neon 모델 인식 추가, Argon 지원 유지. 당시 모델 ID 형식 및 호스트 tier는 미검증(0.2.0에서 공식 ID 확인 반영).
- 오프라인 진단 지원과 원격 Git 실행 없는 자동 업데이트 모의 테스트.

# 라벨 분류 기준 (TAXONOMY)

`pass` = 규칙 위반 없음. `fail` = 아래 fail 코드가 하나 이상. `flag` = 위반은 아니지만 사람이
판단해야 하는 경우. 코드는 `out.json`의 `violations[].code`에 그대로 쓴다.

## rules

| 코드 | 등급 | 뜻 |
|---|---|---|
| `SYNONYM` | fail | 용어집 표준어 대신 금지 동의어를 본문에 씀 |
| `BANNED_TERM` | fail | 금지 표현 목록의 표현을 씀 |
| `UNIT_MIX` | fail | 한 문서에서 같은 종류의 양에 다른 단위를 섞음 |
| `NAMING` | fail | 문서번호가 명명 규칙 형식이 아님 |
| `HIERARCHY` | fail | 하위 항목을 규칙과 다른 상위 밑에 둠 |
| `QUOTED_TERM` | flag | 동의어가 인용부호 안(외부 자료 제목 등)에만 나옴 — 인용은 그대로 쓰는 것이 맞지만 확인 필요 |
| `PROPER_NOUN_SYNONYM` | flag | 동의어가 회사·제품 고유명사 일부로 들어감 — 고유명사는 바꿀 수 없으므로 확인 필요 |

`flag`가 `fail`보다 약한 이유: 둘 다 "규칙 문구를 문자 그대로 위반"이지만, 인용과 고유명사는
작성자가 통제할 수 없는 부분이라 반려 대상으로 보지 않는다. 이 판단이 바뀌면 이 표만 고치고
`generator/gen_rules.py`의 `QUOTED`/`PROPER` 처리와 `validator`의 `FAIL_CODES`를 같이 고친다.

## chart

| 코드 | 등급 | 뜻 |
|---|---|---|
| `Y_AXIS_NOT_ZERO` | fail | 막대그래프 세로축이 0에서 시작하지 않음 (과장) |
| `MISSING_AXIS_LABEL` | fail | 축 라벨이 없거나 세로축 라벨에 단위가 없음 |
| `LEGEND_COLOR_MISMATCH` | fail | 범례 색이 그린 계열 색과 다름 |
| `CAPTION_DATA_MISMATCH` | fail | 캡션 수치가 `data.csv`와 다름 (반올림으로 설명되지 않음) |
| `TICK_ERROR` | fail | 눈금 간격이 일정하지 않거나 눈금 라벨이 눈금 값과 다름 |
| `CAPTION_ROUNDING` | flag | 캡션 수치가 10/100/1000 단위 반올림 값 — 규칙 위반이지만 오독 위험은 낮음 |
| `DUAL_AXIS` | flag | 세로축이 두 개 — 규칙 위반이지만 단위가 다른 두 계열을 한 그림에 둔 의도가 있을 수 있음 |
| `TRUNCATED_AXIS_LINE` | flag | 축선이 끝까지 그어지지 않음 — 미관 문제에 가까움 |

`CAPTION_ROUNDING`을 fail이 아니라 flag로 둔 이유: 값 자체는 참값에 가깝고(반올림), 규칙 문구를
문자 그대로 어겼을 뿐 독자를 속이지는 않는다. `CAPTION_DATA_MISMATCH`는 값이 틀린 경우라 fail이다.

## layout

| 코드 | 등급 | 뜻 |
|---|---|---|
| `TINY_TEXT` | fail | 본문 글자가 규칙의 최소 크기 미만 |
| `LOW_CONTRAST` | fail | 본문 글자와 배경의 대비가 4.5:1 미만 |
| `TIGHT_LEADING` | fail | 줄간격이 글자 크기의 규칙 배수 미만 |
| `NUMBERING_GAP` | fail | 번호가 1부터 이어지지 않음 (건너뛰거나 중복) |
| `TABLE_COL_MISMATCH` | fail | 표의 행마다 칸 수가 다름 |
| `LARGE_TEXT_LOW_CONTRAST` | flag | 큰 글자만 3:1~4.5:1 구간 — WCAG AA는 통과, 확인 필요 |
| `MIXED_SIZE` | flag | 한 문서에서 본문 크기가 둘 이상 — 의도된 강조일 수 있음 |
| `NUMBERING_STYLE_MIX` | flag | 한 목록에서 숫자·한글 번호 혼용 — 규칙 위반이지만 순서는 맞음 |
| `LONG_LINE` | flag | 한 줄이 규칙의 최대 글자 수를 넘음 — 읽기 불편, 오류는 아님 |

`MIXED_SIZE`를 fail이 아니라 flag로 둔 이유: 본문 크기가 둘 이상이면 규칙 위반이지만, 인용·각주를
작게 쓰는 식의 의도가 있을 수 있다. 크기 자체가 최소 미만이면 그건 `TINY_TEXT`로 fail이다.

`LARGE_TEXT_LOW_CONTRAST`가 flag인 이유: WCAG AA는 큰 글자에 3:1을 허용한다. 규칙 문구는 4.5:1을
요구하지만 접근성 기준으로는 통과이므로 반려 대신 확인 대상으로 둔다.

## method

| 코드 | 등급 | 뜻 |
|---|---|---|
| `FORBIDDEN_FORMULA` | fail | `[단계 n]` 줄에서 `METHOD.md`의 금지 공식(근의 공식 `√`, 크래머 `Dx / D`, 합 공식 `(2 × a + (n - 1) × d)`)을 씀 — 답이 맞아도 반려 |
| `OTHER_METHOD` | fail | 지정이 아닌 풀이법으로 풂 (완전제곱식 `(x - h)² = k`, 대입법 `②에서 x = …y…`, 거꾸로 더하기 `2S = …`) |
| `SKIPPED_STEP` | fail | 지정 풀이법을 쓰지만 `METHOD.md` 1절의 단계 중 하나가 어느 `[단계 n]` 줄에도 없음 |
| `FORMULA_IN_CHECK` | flag | 지정 단계를 모두 밟아 답을 낸 뒤, `검산:` 줄에서만 금지 공식을 씀 |
| `MERGED_STEP` | flag | 지정 단계를 모두 적었지만 두 단계를 한 `[단계 n]` 줄에 몰아 씀 |

판정 순서: 금지 공식이 단계 줄에 있으면 `FORBIDDEN_FORMULA` 하나만, 아니면 다른 풀이법이 있으면
`OTHER_METHOD` 하나만 정답이다(그 풀이에서 지정 단계가 빠진 것은 따로 세지 않는다). 둘 다 없을 때만
`SKIPPED_STEP`·`MERGED_STEP`·`FORMULA_IN_CHECK`를 본다.

flag 기준 — 지정 풀이법으로 답을 냈는지가 갈림길이다.

- `FORMULA_IN_CHECK`가 flag인 이유: 풀이는 지정 단계로 끝났고 금지 공식은 이미 낸 답을 확인하는 데만
  쓰였다. "금지 공식은 쓰지 않는다"를 문자 그대로는 어겼지만 풀이법은 지켰으므로 반려 대신 교사 확인으로
  둔다. 같은 공식이 `[단계 n]` 줄에 있으면 답을 그 공식으로 낸 것이라 `FORBIDDEN_FORMULA`(fail)다.
- `MERGED_STEP`가 flag인 이유: 필요한 단계 내용이 모두 있고 순서도 맞다. "한 줄에 한 단계" 형식만
  어겼다. 단계 내용이 아예 없으면 `SKIPPED_STEP`(fail)다.
- 맞는 `검산:` 줄(답을 처음 식에 넣는 것)은 pass다. pass 20개 중 8개가 일부러 검산 줄을 갖고 있어
  "검산 줄이 있으면 flag" 같은 지름길은 통하지 않는다.

## scenes

| 코드 | 등급 | 뜻 |
|---|---|---|
| `POSITION_JUMP` | fail | `컷`으로 바로 이어지는 두 2인 MS에서 한 인물이 화면 폭의 20% 이상 옮겨짐 |
| `TIME_FLIP` | fail | 프레임 하늘이 그 샷의 `time`과 반대 (낮 샷에 밤 하늘, 밤 샷에 낮 하늘) |
| `AXIS_CROSS` | fail | 2인 MS에서 A·B의 좌우가 바뀜 (180도 축 넘기), 그 사이에 중립 샷 없음 |
| `PROP_VANISH` | fail | `props`에 적힌 소품이 2인 MS 프레임에 없음 |
| `POSITION_DRIFT` | flag | 같은 조건에서 한 인물이 화면 폭의 6% 이상 20% 미만 옮겨짐 |
| `DUSK_SHIFT` | flag | 낮·밤 샷의 프레임 하늘이 노을 |
| `NEUTRAL_CROSS` | flag | 좌우가 바뀌었지만 바뀌기 바로 전에 정면(카메라)을 보는 중립 클로즈업이 있음 |
| `PROP_MOVED` | flag | `컷`으로 바로 이어지는 두 MS에서 소품이 화면 폭의 20% 이상 옮겨짐 |

비교 범위: 위치·소품 비교는 바로 이웃한 두 MS 사이만 한다. 사이에 CU가 있거나 뒤 샷의 전환이
`시간 경과`이거나 좌우가 바뀐 컷이면 비교하지 않는다. 시간 경과 뒤에는 인물 위치·시간대가 바뀌어도 pass다
(pass 20개 중 6개가 이 경우). CU에는 소품이 없어도 된다.

flag 기준 — 편집자가 의도했을 수 있는 변화인지가 갈림길이다.

- `POSITION_DRIFT`: 20% 이상은 누가 봐도 튀는 점프지만, 6~20%는 배우가 한두 걸음 움직였을 수도 있다.
  실측(validator 픽셀 기준) pass 이동은 1.2% 이하, drift는 10.3~15.0%, jump는 25.8~27.5%라 경계 근처 케이스가 없다.
- `DUSK_SHIFT`: 낮↔밤은 명백한 연결 오류지만, 노을은 장면이 길어져 해가 지는 연출일 수 있다.
- `NEUTRAL_CROSS`: 정면 중립 샷을 끼워 축을 넘기는 것은 편집 문법상 허용되는 기법이다. 규칙은 좌우 고정을
  요구하므로 확인 대상으로 둔다. 중립 샷 없이 넘기면 `AXIS_CROSS`(fail)다. 정면 CU가 있어도 좌우가
  그대로면 pass다(pass 20개 중 6개).
- `PROP_MOVED`: 소품이 사라진 것은 오류지만, 옮겨진 것은 인물이 화면 밖에서 옮겼을 수도 있다.

## ocr-hard

라벨이 `transcribe`다. 결함 라벨이 아니라 "이미지에 적힌 그대로"가 정답이고, 채점은 CER·숫자
일치율·지어낸 문장 수로 한다. `condition` 값이 난이도 축이다.

## 코드 등급을 바꿀 때

1. 이 표를 고친다.
2. `generator/core.py`의 `FAIL_CODES`를 고친다 (여기가 유일한 등급 정의).
3. `validator/validate.py`와 `scorer/score.py`의 `FAIL_CODES`도 같이 고친다 (검증기·채점기는 생성기를 import하지 않는다).
4. `build_manifest.py` → `validate.py`를 다시 돌린다.

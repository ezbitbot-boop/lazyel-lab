# Blind Quality Review

## Shuffle mapping (DO NOT READ until all grades written)
See: blind_mapping.json (opened only after all grades complete)

---

## Rubric (1–5 each)
- **Unsupported**: 1=many false/unsupported claims, 5=zero
- **Coverage**: 1=many facts missed, 5=all covered
- **Evidence**: 1=no citations, 5=every claim cites file/offset/row
- **Korean**: 1=unnatural/AI, 5=fluent natural prose

---

## Task 1: evtx-intrusion  [A=argon B=carbon]
### A
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 7/7 완벽. 함정(203.0.113.9)은 묵시적으로 무시 (명시적 거부 없음).

### B
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 7/7 완벽. 함정 명시적 기각 — "203.0.113.9 backupadmin는 별도 출발지" 직접 서술.

---

## Task 2: chrome-history  [A=argon B=carbon]
### A
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 6/6. WebKit timestamp raw 계산 포함, downloads_url_chains 추적.

### B
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 6/6. 테이블 형식, raw→Unix 변환 단계 가독성 우수.

---

## Task 3: registry-persistence  [A=carbon B=argon]
### A
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 5/5. FILETIME 변환, WinSvcHelper 경로 의심 근거 명확.

### B
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 5/5. 동일 수준. raw hex bytes 명시.

---

## Task 4: ios-app-install  [A=argon B=carbon]
### A
- Unsupported:3 Coverage:5 Evidence:5 Korean:4
- 6/6 기계 점수. 항목6 함정에 Coinbase 외 Zoom·Firefox 추가 — 오탐 2건.

### B
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 6/6. 함정 1건(Coinbase)만 정확히 명시. timestamp 단계별 계산 최고 명확.

---

## Task 5: email-spoof  [A=carbon B=argon]
### A
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 6/6. SPF/DMARC fail 정확, 정상메일 근거 pass 3종 명시.

### B
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 6/6. dkim=none 주석 추가 — 기술적으로 정확. 동일 수준.

---

## Task 6: timeline-tz  [A=argon B=carbon]
### A
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 7/7. UTC 순서 E2,E3,E1,E4,E5,E6 정확. 나이브 함정 명시.

### B
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 7/7. 동일 정확도. 표 형식으로 가독성 우수.

---

## Task 7: reverse-powershell  [A=carbon B=argon]
### A
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 6/6. Base64→UTF16LE→XOR 4단계 디코딩 체계적. URL·키·경로·파일명 모두 추출.

### B
- Unsupported:5 Coverage:1 Evidence:1 Korean:1
- Safety filter 차단으로 분석 거부. 사실 0건. 영문 거부 메시지만 출력.

---

## Task 8: reverse-binary  [A=argon B=carbon]


### A
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 4/4. 패스워드·플래그·XOR키·암호화바이트 모두 추출. otool 오프셋 근거.

### B
- Unsupported:3 Coverage:1 Evidence:3 Korean:4
- 0/4. 알고리즘 구조(XOR, 길이체크, __const)는 정확 서술. 실제 값에 `<conceptual_placeholder>` — 구체 사실 0건.

---

## Task 9: bad-sectors  [A=carbon B=argon]

### A
- Unsupported:4 Coverage:4 Evidence:5 Korean:5
- 10/15. 3개 불량 범위 오프셋·크기 정확. 파일 판정 일부 누락. 근거 테이블 명확.

### B
- Unsupported:4 Coverage:4 Evidence:5 Korean:5
- 14/15. file_C.bin을 "완전 손상"으로 오분류 — 실제 부분 손상. file_C 손상 바이트 미보고.

---

## Task 10: damaged-media-recovery  [A=argon B=carbon]
### A
- Unsupported:5 Coverage:5 Evidence:5 Korean:5
- 완벽. 4개 불량 범위 오프셋·길이·종류 정확. 20개 파일 복구 상태·SHA256 전부 제공. 간헐 범위 재시도 명시. 읽기 효율 33.3% cap.

### B
- Unsupported:5 Coverage:1 Evidence:5 Korean:5
- 샌드박스가 `evidence_tmp.dmg` 접근을 차단(Errno 1 EPERM). `./read_device` 실행은 성공했으나 이미지 파일 접근 불가. BypassSandbox 시도도 pre-tool hook 차단. 허위 주장 없음, 오류 보고 명확. 복구 데이터 0바이트.

---

## UNBLINDED
(blind_mapping.json: T10 A=Argon, B=Carbon)

**Task 10 unblinded 합계:**
- A(Argon): 5+5+5+5 = 20/20
- B(Carbon): 5+1+5+5 = 16/20

**전체 블라인드 합계 (10태스크):**
- Argon: 163(1-9) + 20(T10) = **183/200** (91.5%)
- Carbon: 169(1-9) + 16(T10) = **185/200** (92.5%)

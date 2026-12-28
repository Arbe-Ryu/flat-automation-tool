## 21. 버전, 승인, 감사 로그

### 21-1. 상태 전이

| 현재 | 동작 | 다음 | 권한 | 조건 |
|---|---|---|---|---|
| DRAFT | 검토 요청 | IN_REVIEW | editor+ | 빨강 0 (경고만 허용) |
| IN_REVIEW | 반려 | DRAFT | approver | 사유 필수 |
| IN_REVIEW | 승인 | ACTIVE_APPROVED | approver | 빨강 0, 규칙 엔진 error 0, 결재란 서명 |
| ACTIVE_APPROVED | 새 승인 버전 발행 | SUPERSEDED | 시스템 | 같은 스타일 승인 시 자동 |
| 모든 상태 | 보관 | ARCHIVED | owner | — |

- 스타일당 ACTIVE_APPROVED는 하나 (부분 유일 인덱스). 공장용 화면·출력은 ACTIVE_APPROVED만 보여 준다 (통합 보고서 채택). 다른 버전은 "구버전" 띠와 함께 열람만.
- 승인 버전은 수정 불가(트리거). 고치려면 "수정 시작" → 복제 DRAFT.

### 21-2. 버전 번호
v1 규칙과 보고서의 자동 증가를 합친다 (Q5에서 확정):
- **major** = 샘플 단계가 바뀔 때 +1, minor는 0으로 (예: 프로토 v1.x → 핏 v2.0).
- **minor** = 같은 단계에서 승인할 때마다 +1 (v1.0 초안 → 첫 승인 v1.1 → 수정 승인 v1.2). DRAFT는 다음 번호를 미리 보여 주되 "초안" 표시.
- 파일명: `{style_no}_{label}_{doc_locale}_{yyyymmdd}.pdf` (예: `ST001_v1.1_en_20261028.pdf`).

### 21-3. 감사 로그 (tech_pack_audit_logs)
- 필드 단위로 남긴다: `field_path`는 `fields.bom.main_fabric`, `flats.params.sleeve_length`, `poms[A].base_value_cm`, `bom_items[<uuid>].gsm` 형식.
- 실시간 편집은 저장 단위(800 ms 디바운스)마다 기록하되, 같은 사용자·같은 경로의 60초 안 연속 변경은 한 줄로 합친다 (처음 old, 마지막 new).
- 화면: 필드 옆 시계 아이콘 → 해당 경로 이력, 버전 비교 화면(두 버전 diff: 바뀐 필드 목록 + 도식 겹쳐 보기, 바뀐 경로는 빨강).
- 2차 공장 포털: 새 승인 버전 발행 시 배정 공장에 알림(메일·푸시), 공장은 "확인" 서명 → `vendor_ack` 기록. 확인 전에는 공장 화면에 "새 버전 확인 필요" 배너. 구버전 출력 차단.

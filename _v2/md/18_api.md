## 18. API (Next.js Route Handlers)

공통: 인증은 Supabase 세션 쿠키. 응답은 JSON. 오류 형식 `{ "error": "CODE", "message": {"ko": "...", "en": "..."}, "details": {...} }`. 쓰기 요청은 헤더 `x-change-reason`(선택)을 감사 로그에 남긴다. 낙관적 잠금: 쓰기 요청에 `if_match` = 마지막 `updated_at`, 다르면 409 `CONFLICT`.

| # | 메서드·경로 | 용도 | 요청 | 응답 |
|---|---|---|---|---|
| A1 | GET /api/styles?q=&status= | 스타일 보드 | — | `{items:[{id, style_no, name, category, active_version, draft_version, rag}]}` |
| A2 | POST /api/styles | 새 스타일 + v1.0 DRAFT | `{style_no, name:{ko,en}, category, season, target_markets:["KR","US"], factory_country, factory_locale}` | 201 `{style, version}` |
| A3 | GET /api/styles/:id | 상세 | — | `{style, versions:[…]}` |
| A4 | PATCH /api/styles/:id | 기본 정보 수정 | 부분 객체 | `{style}` |
| A5 | POST /api/styles/:id/versions | 새 DRAFT (승인 버전 복제) | `{from_version_id, bump:"minor"|"major", sample_stage?}` | 201 `{version}` |
| A6 | GET /api/versions/:vid | 버전 전체 (필드·도식·표) | `?locale=ko` | `{version, fields:[…], flat, poms, bom, seams, labels, colorways, checks}` |
| A7 | PUT /api/versions/:vid/fields | 필드 일괄 저장 | `{changes:[{field_key, value, text_i18n, status, owner_id, due_date, na_reason}], change_reason?}` | `{saved:n, rag}` 또는 422 `VALIDATION_FAILED` `{errors:[{field_key, code, message}]}` |
| A8 | POST /api/versions/:vid/flat/generate | 도식 생성 (서버 검증·캐시) | `{template_id, params:{…}, param_meta:{…}}` | `{flat:{id, geometry, svg_front, svg_back, rule_results}, poms_updated:[…]}` |
| A9 | PATCH /api/versions/:vid/flat/params | 실시간 편집 저장 (800 ms 디바운스) | `{params:{sleeve_length:58}, if_match}` | `{updated_at, rule_results}` |
| A10 | GET /api/templates | 템플릿 목록·정의 | `?category=` | `{items:[GarmentTemplate]}` |
| A11 | POST /api/uploads/sign | 업로드 서명 URL | `{style_id, filename, mime, bytes, kind, input_type}` | `{asset_id, upload_url, storage_path}` |
| A12 | POST /api/analyze | AI 추정 작업 | `{style_id, asset_ids:[…], template_id?, base_size, known_measure?:{key, value_cm}}` | 202 `{job_id}` |
| A13 | GET /api/jobs/:id | 작업 상태 | — | `{status, result?, error?}` |
| A14 | GET·POST·PATCH·DELETE /api/versions/:vid/poms[/:id] | POM | `Pom` | `Pom` |
| A15 | …/bom-items[/:id] | BOM | `BomItem` | `BomItem` (섬유 합계 ≠ 100.00이면 422) |
| A16 | …/seam-specs[/:id] | 봉제 사양 | `SeamSpec` | `SeamSpec` + `sop:{ko,en}` 자동 |
| A17 | …/label-specs[/:market] | 라벨 표시 | `LabelSpec` | `LabelSpec` |
| A18 | POST /api/versions/:vid/validate | 신호등 + 규칙 엔진 실행 | `{markets?:["US"]}` | `{rag:{"01":"green",…}, red_count, violations:[Violation]}` |
| A19 | POST /api/versions/:vid/submit | 검토 요청 | — | `{status:"IN_REVIEW"}` |
| A20 | POST /api/versions/:vid/approve | 승인·발행 | `{signature_name}` | `{status:"ACTIVE_APPROVED", label:"v1.1"}` 또는 422 |
| A21 | POST /api/versions/:vid/exports | 내보내기 | `{format:"pdf"|"png", page_set:"domestic4"|"full"|["P1","P4"], doc_locale:"ko"|"en"|"ko+en", paper:"auto"|"A4"|"A3", purpose:"factory"|"internal"}` | 202 `{export_id}` / 422 (아래) |
| A22 | GET /api/exports/:id | 결과 | — | `{status, download_url (서명, 10분)}` |
| A23 | GET /api/styles/:id/audit?field_path=&cursor= | 감사 로그 | — | `{items:[{at, actor, action, field_path, old_value, new_value, change_reason}], next_cursor}` |
| A24 | GET/PUT /api/admin/rules | 규칙 팩·설정 표 (owner) | `ComplianceRule[]` | 저장된 규칙 |
| A25 | GET /api/glossary?q= | 용어집 | — | `{items:[{key, ko, ko_field, en, ja, iso_ref}]}` |
| A26 | GET/POST /api/versions/:vid/comments | 코멘트 | `{target, body}` | `Comment` |

**내보내기 차단 규칙 (A21).**
- `purpose = factory`: 버전이 ACTIVE_APPROVED가 아니면 422 `NOT_APPROVED`.
- 규칙 엔진 error가 1개 이상이면 422 `COMPLIANCE_VIOLATION`:

```json
{
  "error": "COMPLIANCE_VIOLATION",
  "message": {"ko": "판매국 표시 규정 위반 2건", "en": "2 labeling violations"},
  "violations": [
    {"rule_id": "US-303-16-ORDER", "field_path": "label_specs[US].fiber_content", "severity": "error",
     "message_ko": "섬유는 함량이 큰 순서로 적어야 합니다", "message_en": "Fibers must be listed in order of predominance by weight",
     "source_url": "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-303/section-303.16"},
    {"rule_id": "US-303-33-ORIGIN", "field_path": "label_specs[US].country_of_origin", "severity": "error",
     "message_ko": "원산지는 국가명이어야 합니다 (Imported, Made in Asia 불가)", "message_en": "Country of origin must name a country",
     "source_url": "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-303/section-303.33"}
  ]
}
```
- `purpose = internal`: DRAFT도 내보낼 수 있으나 모든 쪽에 "DRAFT / 초안 — 생산 사용 금지" 워터마크.

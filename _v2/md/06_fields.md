## 6. 작업지시서 필드 인벤토리 (103필드, v1 유지 + 키·타입 추가)

필드 ID는 v1과 같다. `키`는 DB `field_values.field_key`와 i18n 라벨 키(`field.<key>.label`)로 그대로 쓴다. 필수 = 필수 / 조건부 / 선택. 기본 상태는 새 스타일 생성 시 초기값이며, AI가 채운 값은 항상 공장제안으로 시작한다. 작성: D 디자이너, TS 작업지시서 담당, F 공장, A 승인자, FS 도식 담당, AI 자동, 자동 = 시스템 계산.

| STEP | ID | 필드 KO / EN | 키 (key) | 타입 | 필수 | 기본 상태 | 작성 |
|---|---|---|---|---|---|---|---|
| 01 | F01-01 | 브랜드 / Brand | `brief.brand` | string | 필수 | 확정 | TS |
| 01 | F01-02 | 시즌·드롭 / Season | `brief.season` | string | 필수 | 확정 | A |
| 01 | F01-03 | 품번 / Style No. | `brief.style_no` | string(regex) | 필수 | 확정 | TS |
| 01 | F01-04 | 품명 / Style name | `brief.style_name` | string | 필수 | 확정 | D |
| 01 | F01-05 | 카테고리·아이템 / Category | `brief.category` | string | 필수 | 확정 | D |
| 01 | F01-06 | 성별·연령 구분 / Gender & age group | `brief.gender_and_age_group` | enum | 필수 | 확정 | D |
| 01 | F01-07 | 판매 국가 / Target market(s) | `brief.target_market` | string[] (ISO 3166-1 alpha-2) | 필수 | 확정 | A |
| 01 | F01-08 | 공장 위치·언어 / Factory country & language | `brief.factory_country_and_language` | enum + string | 필수 | 보류 | A |
| 01 | F01-09 | 목표 원가·판매가 / Target cost & price | `brief.target_cost_and_price` | decimal(12,2)+currency | 선택 | 보류 | A |
| 01 | F01-10 | 계획 수량 / Planned qty | `brief.planned_qty` | integer | 선택 | 보류 | A |
| 01 | F01-11 | 문서 버전·대체 버전 / Version | `brief.version` | version | 필수 | 확정 | 자동 |
| 02 | F02-01 | 디자인 원본 / Design source file | `design.design_source_file` | asset[] | 필수 | 확정 | D |
| 02 | F02-02 | 입력 종류 / Input type | `design.input_type` | enum | 필수 | 확정 | D |
| 02 | F02-03 | 레퍼런스와 지시 / Reference & instruction | `design.reference_and_instruction` | jsonb[] {asset_id, instruction: copy\|change\|factory_proposal, note} | 조건부 | 확정 | D |
| 02 | F02-04 | 정의적 특징 ★ / Defining features | `design.defining_features` | jsonb[] {text_i18n, callout_ids[]} | 필수 | 확정 | D |
| 02 | F02-05 | 디자인 의도 메모 / Design intent | `design.design_intent` | text_i18n | 선택 | 확정 | D |
| 03 | F03-01 | 사이즈 기준 지역 / Size system | `size.size_system` | enum | 필수 | 확정 | D |
| 03 | F03-02 | 기준 사이즈 / Base size | `size.base_size` | string | 필수 | 확정 | D |
| 03 | F03-03 | 사이즈 범위 / Size range | `size.size_range` | string[] | 필수 | 보류 | D |
| 03 | F03-04 | 기준 인체 치수 / Reference body | `size.reference_body` | jsonb {bust,waist,hip,height,...} cm | 필수 | 확정 | AI |
| 03 | F03-05 | 핏 여유 / Fit & ease | `size.fit_and_ease` | enum + jsonb ease cm | 필수 | 공장제안 | D |
| 03 | F03-06 | 입력 보정값 / Calibration | `size.calibration` | decimal cm | 조건부 | 확정 | D |
| 03 | F03-07 | 원단 신축성 / Stretch class | `size.stretch_class` | enum | 필수 | 확정 | D |
| 04 | F04-01 | 앞·뒤 도식 / Front & back flat | `flat.front_and_back_flat` | flat (SVG + geometry jsonb) | 필수 | 공장제안 | AI→FS |
| 04 | F04-02 | 옆·디테일·안쪽 도식 / Side, detail, inside | `flat.side_detail_inside` | flat[] | 조건부 | 보류 | FS |
| 04 | F04-03 | 콜아웃 ID·지시 / Callouts | `flat.callouts` | callout[] (annotation_pins) | 필수 | 확정 | D |
| 04 | F04-04 | 연결 ID / Linked IDs | `flat.linked_ids` | string[] | 필수 | 확정 | D |
| 04 | F04-05 | 여밈 방향 / Closure direction | `flat.closure_direction` | enum | 조건부 | 확정 | D |
| 04 | F04-06 | 의도된 비대칭 / Intentional asymmetry | `flat.intentional_asymmetry` | boolean + text | 조건부 | 해당없음 | D |
| 04 | F04-07 | 축척 표기 / Scale note | `flat.scale_note` | computed | 필수 | 확정 | 자동 |
| 05 | F05-01 | POM 목록·문자 / POM list | `pom.pom_list` | pom[] | 필수 | 공장제안 | AI |
| 05 | F05-02 | 측정법 HTM / How to measure | `pom.how_to_measure` | text_i18n | 필수 | 확정 | TS |
| 05 | F05-03 | 측정 상태 / Measuring condition | `pom.measuring_condition` | enum[] | 필수 | 확정 | TS |
| 05 | F05-04 | 기준 사이즈 값 / Base size value | `pom.base_size_value` | decimal(6,2) cm | 필수 | 공장제안 | AI→D |
| 05 | F05-05 | 허용오차 / Tolerance | `pom.tolerance` | decimal(4,2) cm ± | 필수 | 공장제안 | TS |
| 05 | F05-06 | 재봉선 길이 / Seam length | `pom.seam_length` | decimal(6,2) cm ×2 | 선택 | 공장제안 | AI |
| 05 | F05-07 | 맞붙는 봉제선 일치 / Seam pairing check | `pom.seam_pairing_check` | computed | 필수 | 확정 | 자동 |
| 05 | F05-08 | inch 환산 / Inch conversion | `pom.inch_conversion` | computed | 조건부 | 확정 | 자동 |
| 06 | F06-01 | 품목 ID·구분 / Item ID & type | `bom.item_id_and_type` | string | 필수 | 확정 | D |
| 06 | F06-02 | 품명·공급처 품번 / Description & ref | `bom.description_and_ref` | string | 필수 | 확정 | D |
| 06 | F06-03 | 공급처 / Supplier | `bom.supplier` | string | 필수 | 공장제안 | D/F |
| 06 | F06-04 | 혼용률·조직·중량 / Composition, weight | `bom.composition_weight` | jsonb fiber[] + decimal GSM | 필수 | 확정 | D |
| 06 | F06-05 | 유효폭 / Cuttable width | `bom.cuttable_width` | decimal(6,1) cm | 필수 | 확정 | D |
| 06 | F06-06 | 컬러·컬러 기준 / Colour | `bom.colour` | string | 필수 | 확정 | D |
| 06 | F06-07 | 규격 / Size & spec | `bom.size_and_spec` | string + decimal | 필수 | 확정 | D |
| 06 | F06-08 | 사용 위치 / Placement | `bom.placement` | string[] callout_ids | 필수 | 확정 | D |
| 06 | F06-09 | 장당 소요량·요척 / Consumption | `bom.consumption` | decimal(8,3) net/gross + unit | 필수 | 공장제안 | F |
| 06 | F06-10 | 로스율 / Wastage | `bom.wastage` | decimal(5,2) % | 조건부 | 공장제안 | F |
| 06 | F06-11 | 조달 / Buyer- or factory-sourced | `bom.buyer_or_factory_sourced` | enum | 필수 | 확정 | A |
| 06 | F06-12 | 대체 허용 / Substitution | `bom.substitution` | boolean + text | 필수 | 확정 | D |
| 06 | F06-13 | 원단 시험 / Fabric tests | `bom.fabric_tests` | jsonb[] | 조건부 | 보류 | A |
| 06 | F06-14 | 실물 스와치 / Physical swatch | `bom.physical_swatch` | asset | 필수 | 보류 | D |
| 07 | F07-01 | 컬러웨이 ID·이름 / Colourway | `colour.colourway` | string | 필수 | 확정 | D |
| 07 | F07-02 | 컬러 기준 / Colour standard | `colour.colour_standard` | string(regex TCX) \| asset | 필수 | 확정 | D |
| 07 | F07-03 | 색차 허용·조명 / Tolerance & light | `colour.tolerance_and_light` | jsonb {formula, delta_e, illuminant} | 조건부 | 공장제안 | D |
| 07 | F07-04 | 랩딥 상태 / Lab dip status | `colour.lab_dip_status` | enum | 조건부 | 보류 | F |
| 07 | F07-05 | 아트워크 사양 / Artwork | `colour.artwork` | jsonb {placement, technique, dimension} | 조건부 | 해당없음 | D |
| 07 | F07-06 | 패턴 매칭 규칙 / Pattern matching | `colour.pattern_matching` | text_i18n | 조건부 | 해당없음 | D |
| 08 | F08-01 | 부위·공정 / Area & operation | `construction.area_and_operation` | string | 필수 | 확정 | TS |
| 08 | F08-02 | 봉제법 (현장 용어·표준어·ISO) / Method | `construction.method` | seam_spec (ISO 4916/4915) | 필수 | 공장제안 | F |
| 08 | F08-03 | 땀수 (땀/cm + SPI) / Stitch density | `construction.stitch_density` | integer SPI + decimal 땀/cm | 필수 | 공장제안 | F |
| 08 | F08-04 | 시접 / Seam allowance | `construction.seam_allowance` | decimal cm | 필수 | 공장제안 | F |
| 08 | F08-05 | 상침 폭·줄 수 / Topstitch | `construction.topstitch` | decimal cm + integer rows | 조건부 | 확정 | D |
| 08 | F08-06 | 실 종류·번수·색 / Thread | `construction.thread` | string (Tex/번수) | 필수 | 공장제안 | F |
| 08 | F08-07 | 심지 위치·종류 / Interlining | `construction.interlining` | string | 조건부 | 공장제안 | F |
| 08 | F08-08 | 마무리·프레스 주의 / Finishing & pressing | `construction.finishing_and_pressing` | string | 선택 | 공장제안 | F |
| 09 | F09-01 | 라벨 종류·위치·부착법 / Labels | `label.labels` | string | 필수 | 보류 | TS |
| 09 | F09-02 | 섬유 조성 문안 / Fibre content text | `label.fibre_content_text` | fiber[] (decimal(5,2)) | 필수 | 확정 | TS |
| 09 | F09-03 | 취급 표시 / Care symbols | `label.care_symbols` | care_code[] | 필수 | 확정 | TS |
| 09 | F09-04 | 제조국·표시자·연락처 / Origin & responsible party | `label.origin_and_responsible_party` | ISO country + responsible_party | 필수 | 확정 | A |
| 09 | F09-05 | 사이즈 표기 / Size labelling | `label.size_labelling` | string | 필수 | 확정 | D |
| 09 | F09-06 | 추적 정보 / Traceability | `label.traceability` | jsonb | 조건부 | 확정 | A |
| 09 | F09-07 | 아동용 안전 요건 / Children's requirements | `label.childrens_requirements` | boolean + jsonb | 조건부 | 해당없음 | A |
| 09 | F09-08 | 화학물질 확인 / Chemical compliance | `label.chemical_compliance` | jsonb[] | 조건부 | 보류 | A |
| 10 | F10-01 | 패턴 담당 / Pattern maker | `grading.pattern_maker` | string | 필수 | 보류 | A |
| 10 | F10-02 | 그레이드 편차 Δ / Grade rules | `grading.grade_rules` | jsonb grade_rules | 조건부 | 보류 | TS |
| 10 | F10-03 | 고정 치수 / Fixed POMs | `grading.fixed_poms` | boolean per POM | 조건부 | 확정 | TS |
| 11 | F11-01 | 의뢰번호 / Sample request No. | `sample.sample_request_no` | string(auto) | 필수 | 확정 | 자동 |
| 11 | F11-02 | 샘플 단계·회차 / Stage & round | `sample.stage_and_round` | enum + integer | 필수 | 확정 | TS |
| 11 | F11-03 | 결정할 것 / 안 할 것 / Purpose | `sample.purpose` | string | 필수 | 확정 | D, TS |
| 11 | F11-04 | 일정 4종 / Dates | `sample.dates` | date ×4 | 필수 | 공장제안 | A, F |
| 11 | F11-05 | 샘플비·통화·포함 범위 / Sample cost | `sample.sample_cost` | decimal + currency | 필수 | 공장제안 | F |
| 11 | F11-06 | 배송·통관 / Shipping | `sample.shipping` | string | 필수 | 확정 | A |
| 11 | F11-07 | 공장명·담당자 / Factory contact | `sample.factory_contact` | string | 필수 | 확정 | A |
| 11 | F11-08 | 문서 우선순위 / Precedence | `sample.precedence` | string | 필수 | 확정 | TS |
| 12 | F12-01 | 실측값 / Measured values | `review.measured_values` | decimal cm per POM | 필수 | 확정 | F 또는 D |
| 12 | F12-02 | 코멘트 (ID 지칭) / Comments | `review.comments` | comment[] | 필수 | 확정 | A, D, TS |
| 12 | F12-03 | 샘플 사진 / Sample photos | `review.sample_photos` | asset[] | 필수 | 확정 | D |
| 12 | F12-04 | 결과 / Result | `review.result` | enum | 필수 | 확정 | A |
| 13 | F13-01 | PP 승인·봉인 샘플 / PP approval | `preprod.pp_approval` | enum + date | 조건부 | 보류 | A |
| 13 | F13-02 | 컬러×사이즈 수량 / Breakdown | `preprod.breakdown` | jsonb matrix integer | 조건부 | 보류 | A |
| 13 | F13-03 | 원단 소요량 / Fabric requirement | `preprod.fabric_requirement` | computed decimal | 조건부 | 공장제안 | 자동 |
| 13 | F13-04 | 견적·MOQ·납기 / Quote, MOQ, lead time | `preprod.quote_moq_lead_time` | jsonb | 조건부 | 공장제안 | F |
| 14 | F14-01 | 검품 기준 / Inspection standard | `qc.inspection_standard` | jsonb {level, aql_major, aql_minor} | 조건부 | 보류 | A |
| 14 | F14-02 | 측정 검사 사이즈 / Measurement check | `qc.measurement_check` | text_i18n | 조건부 | 보류 | TS |
| 14 | F14-03 | 시험 항목 / Test requirements | `qc.test_requirements` | jsonb[] | 조건부 | 보류 | A |
| 15 | F15-01 | 접기·폴리백 / Folding & polybag | `packing.folding_and_polybag` | string | 필수 | 공장제안 | TS |
| 15 | F15-02 | 경고 문구·바코드 / Warnings & barcode | `packing.warnings_and_barcode` | text_i18n + string | 조건부 | 보류 | TS |
| 15 | F15-03 | 아소트·카톤 규격·마킹 / Assortment & carton | `packing.assortment_and_carton` | jsonb | 조건부 | 공장제안 | F |
| 16 | F16-01 | 점검표 결과 / Checklist | `issue.checklist` | computed | 필수 | 확정 | 자동 |
| 16 | F16-02 | 결재 (담당/검토/승인) / Sign-off | `issue.sign_off` | signature[3] | 필수 | 보류 | D, TS, A |
| 16 | F16-03 | 개정 이력 / Revision log | `issue.revision_log` | computed | 필수 | 확정 | 자동 |
| 16 | F16-04 | 출력 세트 / Export set | `issue.export_set` | enum | 필수 | 확정 | TS |

합계 103개. 시드 데이터는 `supabase/seed/field_definitions.json`으로 그대로 생성한다 (T05).

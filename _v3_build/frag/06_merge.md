
### 6-1. 필드 수 103 유지 — 디테일 패치 신규 6행의 흡수 (v3, AD-09)

패션 전문가 패치(`_v2_1_details/field_definitions_v21.json`)는 103행 위에 6행을 더해 109행이다. 103필드 결정(AD-09)에 따라 새 필드 ID를 만들지 않고, 아래처럼 기존 필드의 데이터 타입(하위 구조)으로 흡수한다. 시드 `field_definitions`는 103행이고, 6행의 라벨·검증 문구는 해당 필드의 `item_schema`·`note`로 옮긴다. 109행 파일은 `legacy_id` 매핑 참고용이다.

| 패치 행 | 키 | 흡수 위치 (기존 필드) | 저장 위치 |
|---|---|---|---|
| F04-08 디테일 사양표 | `flat.detail_specs` | F04-03 `flat.callouts` (콜아웃과 1:1) | `flats.detail_specs jsonb` (0008) |
| F04-09 디테일 확대 뷰 | `flat.detail_views` | F04-02 `flat.side_detail_inside` (필수로 상향) | `flats.detail_views jsonb` (0008) |
| F06-15 수축률 | `bom.shrinkage` | F06-13 `bom.fabric_tests` | `bom_items.shrinkage_warp_pct·shrinkage_weft_pct·shrinkage_method` (0008) |
| F06-16 단추 사양 | `bom.button_spec` | F06-07 `bom.size_and_spec` (단추 행) | `bom_items.button_spec jsonb` (0008) |
| F08-09 식서 방향 | `construction.grain_map` | F04-01 `flat.front_and_back_flat` (부위별 식서는 도식 부품 속성) | `flats.grain_map jsonb` (0008) |
| F08-10 바택 | `construction.bartack` | F08-02 `construction.method` | `seam_specs.bartack jsonb` (0008) |

- F01-06 성별·연령(`style.gender_age`)은 여밈 방향 기본값(DR-10)과 핏 프리셋 선택(성별)에 쓰인다.
- F05-04 기준 사이즈 값의 `note`에는 티셔츠 1.2.0 기본값 변경(AD-11)을 적는다 (`field_definitions_v21.json` F05-04 행과 같은 문구).
- 필드 추가 후보(바늘, 결점 분류, HTS, 아트워크 원본 등)는 103 안의 하위 구조로 넣고 새 ID를 만들지 않는다 (D28).


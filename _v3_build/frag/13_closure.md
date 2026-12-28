// v3: 커프스 단추는 1.2.0 `cuff_buttons` closure 하나로만 그린다 (AD-10). 개발자 v2.1의 `CUFF_BTN` 점·closure는 삭제 (부록 D-0).
// 단일 `at` 단추는 `items: [at]`과 같은 뜻으로 남기고, 여러 점(`items`)·개수(`count`)·구멍 방향(`orientation`/`dir`/`towardEdge`)·바택을 받는다.
export interface ClosureDef {
  id?: string;                    // 콜아웃 target·크롭 closureIds가 참조. 1.2.0 템플릿에서는 필수
  type: 'button' | 'snap' | 'zipper' | 'hook' | 'bartack';
  visibleIf?: Expr;
  mirror?: boolean | Expr;        // 양쪽 소매·양쪽 포켓 (x 반전 위치에도)
  hidden?: Expr;                  // 참이면 점선 단추, 구멍 없음 (히든 앞단, DR-30)
  on?: 'CF' | 'CB' | string; count?: Expr; first?: Expr; last?: Expr; x?: Expr;   // 일렬 배치 (앞단 단추)
  at?: Expr | { p: Expr; dir?: Expr; visibleIf?: Expr }[];   // button: 점 하나(= items: [at]). bartack: 위치 배열
  items?: (Expr | { p: Expr; visibleIf?: Expr })[];          // 여러 점 (커프스 1~2단추: visibleIf 'cuff_button_count >= 2', 버튼다운 칼라 양쪽)
  diameterCm?: Expr;              // 커프스 = 'button_diameter' (×1.0, AD-10)
  buttonhole?: {
    orientation: 'vertical' | 'horizontal' | 'along' | Expr;   // along = dir 방향
    dir?: Expr;                   // V(x,y) 방향 벡터 (along 또는 회전된 부품: 커프스·칼라 끝)
    towardEdge?: Expr;            // +1/−1: 구멍이 단추에서 뻗는 쪽. 앞단은 ov_s(DR-10)
    lengthCm?: Expr;              // 기본 diameterCm + bh_extra_cm (DR-12, DR-30)
    startOffsetCm?: Expr;         // 기본 −bh_inner_cm: 단추 중심이 구멍 끝에서 0.2 cm 안쪽
    side?: 'right' | 'left';      // v2.1 필드. towardEdge가 있으면 towardEdge 우선
    visibleIf?: Expr;
  };
  lengthCm?: Expr;                // bartack 전용. 기본 bartack_length
  atSeries?: { count: Expr; first: Expr; step: Expr; x: Expr; dir: Expr };   // 일정 간격 (히든 앞단 단추 사이 바택)
  zipper?: { start: Expr; end: Expr; sliderAt: 'top' | 'bottom'; pull: 'down' | 'up' };
}
// 로드 검사 (MUST): 같은 뷰에서 두 closure의 단추 중심이 0.05 cm 안에 겹치면 TEMPLATE_INVALID (단추 이중 그리기 방지, 커프스 충돌 재발 방지)

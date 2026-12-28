from it_data import *
import re
L=[];A=L.append
A('# 이탈리아 사이즈 차트 (여성·남성) 한국어 번역')
A('')
A('- 원본: `_v2/research/size_chart_italian_donna_uomo.pdf`, A4 2쪽')
A('  - PDF 메타데이터: 작성자 Serena Piller, 생성 2017-09-22 17:01 (KST)')
A('- 표기 원칙')
A('  - 항목명은 **한국어 / Italiano / English** 순으로 병기했습니다.')
A('  - 숫자는 원본 인쇄값 그대로입니다. 소수점 쉼표는 마침표로 바꾸지 않고 원본처럼 `,`로 두었습니다.')
A('- 판독 방법')
A('  - `pdftotext -layout`로 텍스트를 추출하고, 쪽 이미지(150·250 dpi)와 대조했습니다.')
A('  - 인체 치수 표 33개 행은 스크립트로 텍스트와 대조해 모두 일치했습니다.')
A('- 번역자 주석은 `〔주〕`로 표시했습니다. 원문에 없는 내용입니다.')
A('')
A('## 0. 단위·측정 방법 (PDF에서 확인한 것과 추정한 것)')
A('')
A('| 항목 | PDF 명시 여부 | 판단 | 근거 |')
A('|---|---|---|---|')
A('| 단위 | **명시 없음** | cm로 추정 | 키 158~183, 가슴 79~136은 cm일 때만 자연스러운 값 |')
A('| 둘레 항목 (Circonferenza …) | 항목명으로 명시 | **전체 둘레** | "Circonferenza" = 둘레. 남성 가슴둘레는 정확히 2 × 호칭입니다(48 → 96) |')
A('| 반치수 항목 (Metà …, Semi …) | 항목명으로 명시 | **½ 값** | "Metà / Semi" = 절반. 어깨너비·등너비·유두 간격이 ½로 적혀 있습니다 |')
A('| 사이즈 호칭 | 명시: "Semi torace = taglia" | 호칭 = 가슴둘레(torace)의 ½ | 여성은 torace 행이 없고 seno(젖가슴) 행만 있습니다. 여성 seno는 2 × 호칭과 다릅니다(42 → 84, seno 89) |')
A('| 여유분 표 (Vestibilità) | **기준 명시 없음** | 둘레 항목은 **전체 둘레에 더하는 값**으로 추정 | ① 행 이름이 인체 표와 같은 "Circonferenza …"입니다. ② 0° 등급(-4~0)을 반둘레에 적용하면 전체 -8 cm가 되어 속옷으로도 과합니다. ③ Vogue/Butterick/McCall\'s 여유표(전체 둘레 기준)와 크기가 비슷합니다: 원피스 1° 2~6 ↔ Vogue Close 0~7.3, 코트 3° 12~16 ↔ Vogue 코트 Fitted 13.3~17.1 |')
A('| 어깨너비 여유 | **기준 명시 없음** | 전체 어깨너비에 더하는 값으로 추정 (**확인 필요**) | 인체 표는 ½(Metà larghezza spalle)로 적었지만, 여유표 행 이름은 "Larghezza spalle"(전체)입니다 |')
A('| 진동 내림 (Abbassamento incavo) | 기준 명시 없음 | 인체 겨드랑 깊이(Livello ascellare)에 더하는 내림 분량 | 측정 시작점(목점/어깨점)은 PDF에 없습니다 → **확인 필요** |')
A('| 길이 항목의 측정 시작점 | **명시 없음** | **확인 필요** | 총 길이(Lunghezza totale), 유두 높이, 앞·뒤 허리길이의 시작점이 PDF에 없습니다 |')
A('')
A('## 1. 여성 치수 / Misure donna (인체 치수) — p.1')
A('')
A('| 한국어 / Italiano / English | '+' | '.join(str(s) for s in WSZ)+' |')
A('|---|'+'---|'*len(WSZ))
for k,(it,ko,en,v) in W.items():
    lab=f'{ko} / {it} / {en}'
    if k=='taglia': lab=f'**{lab}**'; vals=[f'**{f(x)}**' for x in v]
    else: vals=[f(x) for x in v]
    A(f'| {lab} | '+' | '.join(vals)+' |')
A('')
A('〔주〕 여성 표에는 가슴둘레(torace) 행이 없습니다. 호칭 정의상 가슴둘레 = 2 × 호칭입니다(42 → 84).')
A('')
A('## 2. 여성 여유분 / Vestibilità — p.1')
A('')
A('표의 값은 "da a a b" = a~b(cm, 추정)입니다.')
A('')
A('| 여유 등급 / Gradi di vestibilità | '+' | '.join(f'{c}: {d[1]} / {d[0]} / {d[2]}' for c,d in zip(['0° (Grado 0°)','1° (1° Grado)','2° (2° Grado)','3° (3° Grado)','4° (4° Grado)'],WG_DESC))+' |')
A('|---|---|---|---|---|---|')
for k,(it,ko,en,v) in WG.items():
    A(f'| {ko} / {it} / {en} | '+' | '.join(f'{f(a)} ~ {f(b)}' for a,b in v)+' |')
A('')
A('〔주〕 원본 그대로 옮긴 사항:')
A('- 어깨너비는 1°와 2°가 모두 1~3, 3°와 4°가 모두 4~6입니다.')
A('- 둘레 4개 행(가슴·젖가슴·허리·엉덩이)은 등급마다 값이 같습니다.')
A('- 1°의 상한(6)과 2°의 하한(6)이 겹칩니다.')
A('')
A('## 3. 남성 치수 / Misure uomo (인체 치수) — p.2')
A('')
A('| 한국어 / Italiano / English | '+' | '.join(str(s) for s in MSZ)+' |')
A('|---|'+'---|'*len(MSZ))
for k,(it,ko,en,v) in M.items():
    lab=f'{ko} / {it} / {en}'
    if k=='taglia': lab=f'**{lab}**'; vals=[f'**{f(x)}**' for x in v]
    else: vals=[f(x) for x in v]
    A(f'| {lab} | '+' | '.join(vals)+' |')
A('')
A('## 4. 남성 여유분 / Vestibilità (품목별) — p.2')
A('')
A('| 항목 / Voce | '+' | '.join(f'{c[1]} / {c[0]} / {c[2]}' for c in MG_COLS)+' |')
A('|---|---|---|---|---|---|')
for k,(it,ko,en,v) in MG.items():
    cells=[]
    for j,x in enumerate(v):
        s='------------ (값 없음)' if x is None else f'{f(x[0])} ~ {f(x[1])}'
        if ('M',k,j) in SUSPECT: s+=' **[판독 확인 필요]**'
        cells.append(s)
    A(f'| {ko} / {it} / {en} | '+' | '.join(cells)+' |')
A('')
A('**[판독 확인 필요]**')
for (g,k,j),msg in SUSPECT.items():
    A(f'- {MG[k][1]} × {MG_COLS[j][1]}: {msg}. 원본 수치는 바꾸지 않았습니다. 계산할 때는 원본 값과 대안 값을 모두 표시했습니다.')
A('')
A('## 5. 분수 환산표 (p.1·p.2 하단, 두 쪽 동일)')
A('')
A('- 왼쪽 열의 수(24~70, 72~118, 2 간격)를 1/2 … 1/24로 나눈 값입니다. 패턴 제도에서 "엉덩이둘레 ¼" 같은 계산에 씁니다.')
A('- 검산 결과: 모든 칸이 **소수 둘째 자리 버림**과 일치하는데, 두 칸만 예외입니다(아래 표의 ⚠).')
A('  - 86 ÷ 24 = 3.583 → 인쇄 3,6 (버림이면 3,5, 반올림이면 3,6)')
A('  - 70 ÷ 24 = 2.917 → 인쇄 3 (버림·반올림 모두 2,9) → **[판독 확인 필요]**: 인쇄 그대로 두었고, 원본의 계산 오차로 보입니다.')
A('- 원본에는 단위가 없습니다.')
A('')
rows=[]
for line in open('p1.txt'):
    t=line.split()
    if len(t)==24 and t[0].isdigit(): rows.append(t)
hdr=['1/2','1/3','1/4','1/6','1/8','1/10','1/12','1/14','1/16','1/20','1/24']
A('| 수 | '+' | '.join(hdr)+' | 수 | '+' | '.join(hdr)+' |')
A('|'+'---|'*24)
for t in rows:
    t=list(t)
    if t[0]=='70': t[11]=t[11]+' ⚠'
    if t[12]=='86': t[23]=t[23]+' ⚠'
    A('| **'+t[0]+'** | '+' | '.join(t[1:12])+' | **'+t[12]+'** | '+' | '.join(t[13:])+' |')
A('')
A('## 6. 용어 메모')
A('')
for s in ['Vestibilità = 여유분(착용 여유). Grado = 등급.',
 'Scamiciato = 소매 없는 점퍼스커트/원피스. Tailleur = 여성 테일러드 슈트(재킷+스커트/바지).',
 'Soprabito = 가벼운 오버코트. Giaccone = 두꺼운 재킷(하프코트, 파카류). Mantella = 망토/케이프.',
 'Abbassamento incavo = 진동(암홀)을 인체 겨드랑 위치보다 내리는 분량.',
 'Scollo = 네크라인. 여유표에서는 목둘레선을 넓히는 분량으로 해석했습니다. PDF에 정의는 없습니다 → 확인 필요.',
 'Altezza cavallo = 밑위 깊이(앉은 자세 허리~의자면 또는 허리~샅). 측정 자세는 PDF에 없습니다 → 확인 필요.',
 'Lunghezza ginocchio / pantalone = 허리~무릎 / 허리~바닥(또는 발목)으로 추정. 시작점은 PDF에 없습니다 → 확인 필요.']: A('- '+s)
open('../size_chart_it_ko.md','w').write('\n'.join(L)+'\n')
print(len(L))

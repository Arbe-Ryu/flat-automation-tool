import json
ST={'sourced':'출처','template_existing':'기존 템플릿','convention':'관행','seed_unverified':'시작값 [확인 필요]'}
def tables(new,old,title):
    t=json.load(open(new)); o=json.load(open(old)); ok={p['key'] for p in o['params']}
    L=[f"#### {title} — 새 파라미터 ({sum(1 for p in t['params'] if p['key'] not in ok)}개)\n",
       "| key | 종류 | 라벨 KO / EN | 기본값 | 단위·범위 | 선택지 (value: KO / EN) | POM | 기본값 근거 | 표시 조건 |","|---|---|---|---|---|---|---|---|---|"]
    for p in t['params']:
        if p['key'] in ok: continue
        rng=' '.join(x for x in [p.get('unit',''), f"min {p['min']}" if 'min' in p else '', f"max {p['max']}" if 'max' in p else '',
                                 f"≥ `{p['minExpr']}`" if 'minExpr' in p else '', f"≤ `{p['maxExpr']}`" if 'maxExpr' in p else ''] if x)
        if p.get('rangeStatus')=='unverified': rng+=' [확인 필요]'
        opts='<br>'.join(f"`{x['value']}`: {x['label']['ko']} / {x['label']['en']}" for x in p.get('options',[]))
        b=p.get('basis',{}); bs=ST.get(b.get('status'),b.get('status','')); note=(b.get('note') or {}).get('ko','')
        d=p['default']; d=json.dumps(d,ensure_ascii=False) if not isinstance(d,str) else f"`{d}`"
        L.append(f"| `{p['key']}` | {p['kind']} | {p['label']['ko']} / {p['label']['en']} | {d} | {rng} | {opts} | {p.get('pomCode','')} | {bs}: {note} | {('`'+p['visibleIf']+'`') if p.get('visibleIf') else ''} |".replace('\n',' '))
    oc={m['code'] for m in o['poms']}
    L+=["",f"#### {title} — 새·바뀐 POM","| code | KO / EN | 측정 방법 | measure |","|---|---|---|---|"]
    om={m['code']:m for m in o['poms']}
    for m in t['poms']:
        if m['code'] in oc and om[m['code']]['measure']==m['measure']: continue
        L.append(f"| {m['code']}{'' if m['code'] not in oc else ' (변경)'} | {m['label']['ko']} / {m['label']['en']} | {m['howToMeasure']['ko']} | `{json.dumps(m['measure'],ensure_ascii=False)}` |")
    ocs={c['id'] for c in o['constraints']}
    L+=["",f"#### {title} — 새 제약","| id | 식 | 심각도 | 메시지 KO | 표시 조건 |","|---|---|---|---|---|"]
    for c in t['constraints']:
        if c['id'] in ocs: continue
        L.append(f"| {c['id']} | `{c['expr']}` | {c['severity']} | {c['message']['ko']} | {('`'+c['visibleIf']+'`') if c.get('visibleIf') else ''} |".replace('||','\\|\\|'))
    L+=["",f"#### {title} — 콜아웃 (전체, 글은 파라미터 자리표시)","| view | id | target | 글 KO | 표시 조건 |","|---|---|---|---|---|"]
    for v in t['views']:
        for c in v.get('callouts',[]):
            L.append(f"| {v['view']} | {'★' if c.get('star') else ''}{c['id']} | `{c['target']}` | {c['text']['ko']} | {('`'+c['visibleIf']+'`') if c.get('visibleIf') else ''} |".replace('||','\\|\\|'))
    L+=["",f"#### {title} — 디테일 사양표 DetailSpec (P1 표)","| id | 콜아웃 | type | view | 파라미터 | 봉제 행 | BOM 행 | 표시 조건 |","|---|---|---|---|---|---|---|---|"]
    for s in t['detailSpecs']:
        L.append(f"| {s['id']} | {s['calloutId']} | {s['type']} | {s['view']} | {', '.join('`'+x+'`' for x in s['params'])} | {'●' if s.get('seamRequired') else ''} | {'●' if s.get('bomRequired') else ''} | {('`'+s['visibleIf']+'`') if s.get('visibleIf') else ''} |".replace('||','\\|\\|'))
    L+=["",f"#### {title} — 디테일 확대 뷰 (P1-D)","| id | 디테일 KO / EN | 원본 뷰 | 축척 | 필수 | 크롭 | 실제값 표기 | 표시 조건 |","|---|---|---|---|---|---|---|---|"]
    for d in t['details']:
        cr=d['crop']; crs=(', '.join(cr.get('pathIds',[])+cr.get('closureIds',[]))+f" (+{cr.get('marginCm')} cm)") if cr['kind']=='paths' else f"rect x {cr['x0']}~{cr['x1']}, y {cr['y0']}~{cr['y1']}"
        L.append(f"| {d['id']} | {d['label']['ko']} / {d['label']['en']} | {d['sourceView']} | 1:{d['scale']} | {'●' if d['required'] else ''} | {crs} | {', '.join(d['realValueParams'])} | {('`'+d['visibleIf']+'`') if d.get('visibleIf') else ''} |".replace('||','\\|\\|'))
    return '\n'.join(L)+'\n'
open('_patch_tables.md','w').write(tables('shirt_basic_v21.json','base/shirt_basic_v1.1.0.json','D-1 셔츠 shirt_basic 1.2.0')+'\n'+tables('tshirt_basic_v21.json','base/tshirt_basic_v1.1.0.json','D-2 티셔츠 tshirt_basic 1.2.0'))
print(open('_patch_tables.md').read()[:3000])

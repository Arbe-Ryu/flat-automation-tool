import re,ast,json
src=open('/workspace/flat-tool/_build/part3.py').read()
blk=src[src.index('fields=['):src.index("rows=[['")]
fields=ast.literal_eval(blk[len('fields='):].strip())
prefix={'01':'brief','02':'design','03':'size','04':'flat','05':'pom','06':'bom','07':'colour','08':'construction','09':'label','10':'grading','11':'sample','12':'review','13':'preprod','14':'qc','15':'packing','16':'issue'}
types={'F01-03':'string(regex)','F01-06':'enum','F01-07':'string[] (ISO 3166-1 alpha-2)','F01-08':'enum + string','F01-09':'decimal(12,2)+currency','F01-10':'integer','F01-11':'version','F02-01':'asset[]','F02-02':'enum','F02-03':'jsonb[] {asset_id, instruction: copy|change|factory_proposal, note}','F02-04':'jsonb[] {text_i18n, callout_ids[]}','F03-01':'enum','F03-02':'string','F03-03':'string[]','F03-04':'jsonb {bust,waist,hip,height,...} cm','F03-05':'enum + jsonb ease cm','F03-06':'decimal cm','F03-07':'enum','F04-01':'flat (SVG + geometry jsonb)','F04-02':'flat[]','F04-03':'callout[] (annotation_pins)','F04-04':'string[]','F04-05':'enum','F04-06':'boolean + text','F04-07':'computed','F05-01':'pom[]','F05-02':'text_i18n','F05-03':'enum[]','F05-04':'decimal(6,2) cm','F05-05':'decimal(4,2) cm ±','F05-06':'decimal(6,2) cm ×2','F05-07':'computed','F05-08':'computed','F06-04':'jsonb fiber[] + decimal GSM','F06-05':'decimal(6,1) cm','F06-07':'string + decimal','F06-08':'string[] callout_ids','F06-09':'decimal(8,3) net/gross + unit','F06-10':'decimal(5,2) %','F06-11':'enum','F06-12':'boolean + text','F06-13':'jsonb[]','F06-14':'asset','F07-01':'string','F07-02':'string(regex TCX) | asset','F07-03':'jsonb {formula, delta_e, illuminant}','F07-04':'enum','F07-05':'jsonb {placement, technique, dimension}','F07-06':'text_i18n','F08-02':'seam_spec (ISO 4916/4915)','F08-03':'integer SPI + decimal 땀/cm','F08-04':'decimal cm','F08-05':'decimal cm + integer rows','F08-06':'string (Tex/번수)','F09-02':'fiber[] (decimal(5,2))','F09-03':'care_code[]','F09-04':'ISO country + responsible_party','F09-05':'string','F09-06':'jsonb','F09-07':'boolean + jsonb','F09-08':'jsonb[]','F10-02':'jsonb grade_rules','F10-03':'boolean per POM','F11-01':'string(auto)','F11-02':'enum + integer','F11-04':'date ×4','F11-05':'decimal + currency','F11-07':'string','F12-01':'decimal cm per POM','F12-02':'comment[]','F12-03':'asset[]','F12-04':'enum','F13-01':'enum + date','F13-02':'jsonb matrix integer','F13-03':'computed decimal','F13-04':'jsonb','F14-01':'jsonb {level, aql_major, aql_minor}','F14-03':'jsonb[]','F15-02':'text_i18n + string','F15-03':'jsonb','F16-01':'computed','F16-02':'signature[3]','F16-03':'computed','F16-04':'enum'}
st={'확정':'확정','공장제안':'공장제안','보류':'보류','해당없음':'해당없음'}
def snake(en):
    en=en.split('/')[0] if False else en
    en=re.sub(r"\(.*?\)","",en); en=en.replace("'",'').replace('&','and')
    w=re.findall(r'[A-Za-z0-9]+',en.lower()); return '_'.join(w[:4])
lines=['| STEP | ID | 필드 KO / EN | 키 (key) | 타입 | 필수 | 기본 상태 | 작성 |','|---|---|---|---|---|---|---|---|']
out=[]
for s,i,name,req,stt,who,note in fields:
    en=name.split(' / ',1)[1] if ' / ' in name else name
    key=prefix[s]+'.'+snake(en)
    t=types.get(i,'text_i18n' if any(k in en.lower() for k in ['note','memo','intent','instruction','method','measure','comments']) else 'string')
    lines.append(f'| {s} | {i} | {name} | `{key}` | {t.replace("|","\\|")} | {req} | {stt} | {who} |')
    out.append(dict(step=s,id=i,label=name,key=key,type=t,required=req,default_status=stt,author=who,note=note))
open('md/06_fields.md','w').write('## 6. 작업지시서 필드 인벤토리 (103필드, v1 유지 + 키·타입 추가)\n\n필드 ID는 v1과 같다. `키`는 DB `field_values.field_key`와 i18n 라벨 키(`field.<key>.label`)로 그대로 쓴다. 필수 = 필수 / 조건부 / 선택. 기본 상태는 새 스타일 생성 시 초기값이며, AI가 채운 값은 항상 공장제안으로 시작한다. 작성: D 디자이너, TS 작업지시서 담당, F 공장, A 승인자, FS 도식 담당, AI 자동, 자동 = 시스템 계산.\n\n'+'\n'.join(lines)+f'\n\n합계 {len(fields)}개. 시드 데이터는 `supabase/seed/field_definitions.json`으로 그대로 생성한다 (T05). 시드 행 형식은 14-2 DDL과 같다 (영문 코드값, `{{ko,en}}` 라벨).\n')
# v2.1: write the DDL 14-2 seed format directly (same mapping as convert_field_definitions.py)
REQ={'필수':'required','조건부':'conditional','선택':'optional'}
ST2={'확정':'confirmed','공장제안':'factory_proposal','보류':'on_hold','해당없음':'not_applicable'}
seed=[]
for n,r in enumerate(out,1):
    ko,en=(r['label'].split(' / ',1)+[''])[:2]
    seed.append({"org_id":None,"field_key":r['key'],"legacy_id":r['id'],"step":int(r['step']),
      "label":{"ko":ko.strip(),"en":en.strip()},"data_type":r['type'],"required":REQ[r['required']],
      "default_status":ST2[r['default_status']],"author_role":r['author'],"validation":None,
      "include_in_export":True,"sort_order":n,"note":({"ko":r['note']} if r['note'] else None)})
json.dump(seed,open('field_definitions.json','w'),ensure_ascii=False,indent=1)
print(len(fields)); import collections; print(collections.Counter(o['key'] for o in out).most_common(3))

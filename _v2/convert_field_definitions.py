"""v2.1: convert field_definitions.json (v2.0 KO-label format, preserved in _backup_20261028/_v2/) to the DDL 14-2 seed format."""
import json,os
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../_backup_20261028/_v2/field_definitions.json')
REQ={'필수':'required','조건부':'conditional','선택':'optional'}
ST={'확정':'confirmed','공장제안':'factory_proposal','보류':'on_hold','해당없음':'not_applicable'}
out=[]
for i,r in enumerate(json.load(open(SRC)),1):
    ko,en=(r['label'].split(' / ',1)+[''])[:2]
    out.append({"org_id":None,"field_key":r['key'],"legacy_id":r['id'],"step":int(r['step']),
      "label":{"ko":ko.strip(),"en":en.strip()},"data_type":r['type'],"required":REQ[r['required']],
      "default_status":ST[r['default_status']],"author_role":r['author'],"validation":None,
      "include_in_export":True,"sort_order":i,"note":({"ko":r['note']} if r['note'] else None)})
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'field_definitions.json'),'w'),ensure_ascii=False,indent=1)
print(len(out),'rows')

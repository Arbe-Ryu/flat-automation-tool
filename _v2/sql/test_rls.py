"""Local verification of DDL 0001~0005 + RLS 0006 + functions 0007 on PostgreSQL (embedded binaries).
Usage: python test_rls.py  (needs psycopg2, server on /tmp:54329)"""
import psycopg2, json, uuid, os, sys, time
H=dict(host='/tmp',port=54329,user='postgres')
c=psycopg2.connect(dbname='postgres',**H); c.autocommit=True
c.cursor().execute('drop database if exists ftest'); c.cursor().execute('create database ftest')
db=psycopg2.connect(dbname='ftest',**H); db.autocommit=True; cur=db.cursor()
D=os.path.dirname(os.path.abspath(__file__))
for f in ['0000_supabase_shim_TEST_ONLY.sql','0001_0005_ddl.sql','0006_rls_policies.sql','0007_functions_triggers.sql']:
    cur.execute(open(os.path.join(D,f)).read()); print('applied',f)
res=[]
def ok(name,cond,info=''):
    res.append((name,bool(cond))); print(('PASS' if cond else 'FAIL'),name,info)
# seed (service role context = postgres superuser here)
fd=json.load(open(os.path.join(D,'..','field_definitions.json')))
for r in fd:
    cur.execute("""insert into field_definitions(org_id,field_key,legacy_id,step,label,data_type,required,default_status,author_role,validation,include_in_export,sort_order,note)
      values (null,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",(r['field_key'],r['legacy_id'],r['step'],json.dumps(r['label']),r['data_type'],r['required'],
      r['default_status'],r['author_role'],None,r['include_in_export'],r['sort_order'],json.dumps(r['note']) if r['note'] else None))
cur.execute('select count(*) from field_definitions'); ok('seed field_definitions 103 rows',cur.fetchone()[0]==103)
try:
    cur.execute("insert into field_definitions(org_id,field_key,step,label,data_type,required,default_status,sort_order) values (null,'brief.brand',1,'{}','string','required','confirmed',1)")
    ok('duplicate standard field_key rejected',False)
except psycopg2.Error as e: ok('duplicate standard field_key rejected',e.pgcode=='23505')
cur.execute("insert into glossary_terms(key,ko,en) values ('measure.pom','치수 측정 위치','Point of measure')")
# users -> trigger creates profile+org+owner
A,B,V=[str(uuid.uuid4()) for _ in range(3)]
for u,e in ((A,'a@x.com'),(B,'b@y.com'),(V,'v@x.com')): cur.execute('insert into auth.users(id,email) values (%s,%s)',(u,e))
cur.execute('select org_id from memberships where user_id=%s',(A,)); orgA=cur.fetchone()[0]
cur.execute("insert into memberships(org_id,user_id,role) values (%s,%s,'viewer')",(orgA,V))
def as_user(uid):
    cur.execute('reset role'); cur.execute("select set_config('request.jwt.claim.sub',%s,false)",(uid,)); cur.execute('set role authenticated')
def q(sql,args=()):
    cur.execute(sql,args); 
    try: return cur.fetchall()
    except psycopg2.ProgrammingError: return None
def err(sql,args=()):
    try: q(sql,args); return None
    except psycopg2.Error as e: return (e.pgcode, (e.pgerror or '').split('\n')[0])
# A creates style + version
as_user(A)
sid=q("insert into styles(org_id,style_no,name,category) values (%s,'ST001','{\"ko\":\"셔츠\"}','shirt') returning id",(orgA,))[0][0]
vid=q("insert into style_versions(org_id,style_id) values (%s,%s) returning id",(orgA,sid))[0][0]
q("select set_config('app.change_reason','초기 입력',false)")
q("""insert into field_values(org_id,version_id,field_key,value,status,source) values (%s,%s,'brief.brand','"ARBE"','confirmed','user')""",(orgA,vid))
q("insert into flats(org_id,version_id,template_id,template_version,params) values (%s,%s,'shirt_basic','1.1.0','{\"sleeve_length\":60}')",(orgA,vid)) if False else None
cur.execute('reset role'); cur.execute("insert into garment_templates(id,version,category,definition) values ('shirt_basic','1.1.0','shirt','{}')"); as_user(A)
q("insert into flats(org_id,version_id,template_id,template_version,params) values (%s,%s,'shirt_basic','1.1.0','{\"sleeve_length\":60}')",(orgA,vid))
q("update flats set params = jsonb_set(params,'{sleeve_length}','58') where version_id=%s",(vid,))
q("update flats set params = jsonb_set(params,'{sleeve_length}','57') where version_id=%s",(vid,))
rows=q("select field_path,old_value,new_value,change_reason,action from tech_pack_audit_logs where field_path='flats.params.sleeve_length' order by id")
ok('audit: flats.params.sleeve_length rows (insert + merged update)', len(rows)==2 and rows[1][1]==60 and rows[1][2]==57, rows)
rows=q("select field_path,new_value,change_reason from tech_pack_audit_logs where field_path like 'fields.brief.brand%%'")
ok('audit: fields.brief.brand logged with change_reason', any(r[0]=='fields.brief.brand' and r[2]=='초기 입력' for r in rows), rows[:2])
ok('audit: user cannot insert audit log directly', err("insert into tech_pack_audit_logs(org_id,style_id,action) values (%s,%s,'update')",(orgA,sid)) is not None)
e=err("insert into field_values(org_id,version_id,field_key,status,source) values (%s,%s,'brief.season','on_hold','user')",(orgA,vid))
ok('check: on_hold without owner/due rejected', e and e[0]=='23514', e)
# isolation
as_user(B)
ok('isolation: org B sees 0 styles of org A', q('select count(*) from styles where org_id=%s',(orgA,))[0][0]==0)
ok('isolation: org B sees 0 field_values of org A', q('select count(*) from field_values')[0][0]==0)
e=err("insert into styles(org_id,style_no,name,category) values (%s,'HACK','{}','shirt')",(orgA,)); ok('isolation: org B cannot insert into org A', e and e[0]=='42501', e)
ok('global: field_definitions readable (103)', q('select count(*) from field_definitions')[0][0]==103)
ok('global: glossary readable', q('select count(*) from glossary_terms')[0][0]==1)
ok('global: glossary not writable', err("insert into glossary_terms(key,ko,en) values ('x','x','x')") is not None)
ok('global: standard field_definitions not writable', err("update field_definitions set sort_order=0") is None and q("select count(*) from field_definitions where sort_order=0")[0][0]==0)
# viewer
as_user(V)
ok('viewer: can read style', q('select count(*) from styles')[0][0]==1)
e=err("insert into styles(org_id,style_no,name,category) values (%s,'V1','{}','shirt')",(orgA,)); ok('viewer: cannot create style', e and e[0]=='42501', e)
q("insert into comments(org_id,version_id,target,body,author_id) values (%s,%s,'pom:A','확인',%s)",(orgA,vid,V)); ok('viewer: can comment',True)
ok('viewer: cannot approve', err('select approve_version(%s,%s)',(vid,'V')) is not None)
# status change directly blocked
as_user(A)
e=err("update style_versions set status='ACTIVE_APPROVED' where id=%s",(vid,)); ok('status: direct update to ACTIVE_APPROVED blocked', e is not None, e)
# submit/approve flow
e=err('select submit_version(%s)',(vid,)); ok('submit: blocked without check run (RED_NOT_ZERO)', e and 'RED_NOT_ZERO' in e[1], e)
q("insert into checks(org_id,version_id,per_step,red_count,amber_count) values (%s,%s,'{}',0,0)",(orgA,vid))
q("insert into compliance_results(org_id,version_id,violations,pack_versions) values (%s,%s,'[]','{}')",(orgA,vid))
ok('submit: IN_REVIEW', q('select submit_version(%s)',(vid,))[0][0]=='IN_REVIEW')
ok('submit: field edit blocked while IN_REVIEW (RLS 0 rows)', (q("update field_values set value='\"X\"' where version_id=%s returning id",(vid,)) or [])==[])
label=q('select approve_version(%s,%s)',(vid,'Arbe'))[0][0]; ok('approve: v1.0 draft -> v1.1 ACTIVE_APPROVED', label=='v1.1', label)
cur.execute('reset role')
e=err("update field_values set value='\"X\"' where version_id=%s",(vid,)); ok('lock: trigger VERSION_LOCKED even for service role', e and 'VERSION_LOCKED' in e[1], e)
e=err("update style_versions set change_summary='{}' where id=%s",(vid,)); ok('lock: approved version row VERSION_LOCKED', e and 'VERSION_LOCKED' in e[1], e)
# second version, approve -> supersede
as_user(A)
v2=q("insert into style_versions(org_id,style_id,major,minor,parent_version_id) values (%s,%s,1,2,%s) returning id",(orgA,sid,vid))[0][0]
q("insert into checks(org_id,version_id,per_step,red_count,amber_count) values (%s,%s,'{}',0,0)",(orgA,v2))
q("insert into compliance_results(org_id,version_id,violations,pack_versions) values (%s,%s,'[{\"severity\":\"error\"}]','{}')",(orgA,v2))
q('select submit_version(%s)',(v2,))
e=err('select approve_version(%s,%s)',(v2,'Arbe')); ok('approve: blocked by compliance error', e and 'COMPLIANCE_VIOLATION' in e[1], e)
q("insert into compliance_results(org_id,version_id,violations,pack_versions,run_at) values (%s,%s,'[]','{}',now()+interval '1 second')",(orgA,v2))
label=q('select approve_version(%s,%s)',(v2,'Arbe'))[0][0]
st=dict(q('select id::text,status::text from style_versions where style_id=%s',(sid,)))
ok('approve: v1.2 active, v1.1 superseded, single active', label=='v1.2' and st[str(vid)]=='SUPERSEDED' and st[str(v2)]=='ACTIVE_APPROVED', (label,st))
# storage
as_user(A)
q("insert into storage.objects(bucket_id,name) values ('assets',%s)",(f'{orgA}/{sid}/x.png',)); ok('storage: member upload to own org path',True)
as_user(B)
ok('storage: other org cannot read', q('select count(*) from storage.objects')[0][0]==0)
e=err("insert into storage.objects(bucket_id,name) values ('assets',%s)",(f'{orgA}/{sid}/y.png',)); ok('storage: other org cannot upload', e and e[0]=='42501', e)
cur.execute('reset role')
cur.execute("select count(*) from pg_tables t where schemaname='public' and not rowsecurity"); n=cur.fetchone()[0]
cur.execute("select count(*) from pg_tables where schemaname='public'"); tot=cur.fetchone()[0]
ok(f'RLS enabled on all public tables ({tot})', n==0, n)
p=sum(1 for _,x in res if x); print(f'\nRESULT {p}/{len(res)} passed')
sys.exit(0 if p==len(res) else 1)

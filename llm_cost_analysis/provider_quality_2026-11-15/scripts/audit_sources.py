from pathlib import Path
import csv,json,re,subprocess,hashlib,urllib.request,concurrent.futures
ROOT=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parents[1];API='https://euclides.huma-num.fr/commentaria/api/v1'
rows=list(csv.DictReader(open(ROOT/'llm_cost_analysis/llm-curation-costs.csv')))
def audit(r):
 e=r['Edition'];folder=O/'data'/e;folder.mkdir(exist_ok=True);path=folder/'annotations.json';url=f"{API}/datasets/{r['Dataset ID']}/annotations"
 try:
  if not path.exists():
   with urllib.request.urlopen(url,timeout=45)as q:path.write_bytes(q.read())
  anns=json.loads(path.read_text());rules=[]
  for a in anns:
   for rule in a.get('applied_rules')or[]:
    if any(k in json.dumps(rule).lower()for k in ['fable','codex','llm_transcription','claude','openai']):rules.append({'annotation_id':a['id'],'rule':rule})
  return dict(edition=e,dataset_id=r['Dataset ID'],annotations_url=url,annotations=len(anns),provider_rules=rules,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
 except Exception as x:return dict(edition=e,error=str(x),url=url)
with concurrent.futures.ThreadPoolExecutor(max_workers=5)as pool:audits=list(pool.map(audit,rows))
(O/'server_rule_audit.json').write_text(json.dumps(audits,indent=2));print(json.dumps({'datasets':len(audits),'errors':[r for r in audits if'error'in r],'with_provider_rules':[r for r in audits if r.get('provider_rules')]},indent=2))
# Freeze all transcription and status commit summaries for attribution research.
for label,args in [('transcription_commits',['ocrflow/store/data/transcriptions']),('status_commits',['docs/TRANSCRIPTION_STATUS.md'])]:
 out=subprocess.check_output(['git','log','--all','--format=%H %ad %s','--date=iso-strict','--']+args,text=True);(O/'inputs'/(label+'.txt')).write_text(out)

from pathlib import Path
import json,hashlib,subprocess,re,collections
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
O=Path(__file__).resolve().parent;C=json.loads((O/'owner_judgments.json').read_text());S=json.loads((O/'summary.json').read_text());R=json.loads((O/'inputs/updated_regions.json').read_text())
assert len(C)==10 and len({c['id']for c in C})==10
assert {c['id']for c in C if c['substantive']}==set('AEHI')
assert len(R)==20 and sum(r['cohort'].startswith('Primary')for r in R)==16
assert all('028e6481c'not in r['output_path']for r in R)
for c in C:
 assert hashlib.sha256((O/c['artifact']).read_bytes()).hexdigest()==c['artifact_sha256']
 assert hashlib.sha256((O/c['crop']).read_bytes()).hexdigest()==c['crop_sha256']
 assert(O/c['display_crop']).exists();assert c['git_url'].startswith('https://github.com/')and c['hub_url'].startswith('https://euclides.huma-num.fr/')
for provider,expected in [('OpenAI',(6,2,0)),('Fable',(6,1,1))]:
 rr=[r for r in R if r['provider']==provider and r['cohort'].startswith('Primary')];actual=tuple(sum(r['provisional_assessment']==k for r in rr)for k in ['Scoped pass','Fail','Partial check']);assert actual==expected
for path,sha in json.loads((O/'source_versions_sha256.json').read_text()).items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==sha,'Source modified: '+path
# Independently retained hashes from the previous task also remain unchanged.
old=json.loads((O.parent/'gt_review_batch2_2026-11-16/preserved_previous_outputs.json').read_text())
for path,sha in old.items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==sha
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.links=[]
 def handle_starttag(self,t,attrs):
  for k,v in attrs:
   if k in ['src','href']and v:self.links.append(v)
links=0
for f in ['report.html','evidence_review.html']:
 p=Parser();p.feed((O/f).read_text())
 for url in p.links:
  u=urlparse(url)
  if u.scheme or not u.path:continue
  assert(O/unquote(u.path)).exists(),(f,url);links+=1
py='/Users/mia/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3';code="""from pypdf import PdfReader
import json,sys
r=PdfReader(sys.argv[1]);t='\\n'.join(p.extract_text()for p in r.pages);assert len(r.pages)==12;assert all(p.extract_text().strip()for p in r.pages);assert all(s in t for s in ['4018612','2025/64','Ten short claims','Huma-Num scan']);n=sum(len(p.get('/Annots',[]))for p in r.pages);assert n>=20;assert '\\u25a0'not in t;print(json.dumps(dict(pages=len(r.pages),hyperlinks=n,text_characters=len(t))))
""";pdf=json.loads(subprocess.check_output([py,'-c',code,str(O/'output/pdf/openai-vs-fable.pdf')],text=True))
result=dict(date='2026-11-16',source_reports_and_records_unchanged=len(json.loads((O/'source_versions_sha256.json').read_text())),independent_prior_hashes_verified=len(old),owner_judgments=10,owner_failures=['A','E','H','I'],updated_regions=20,primary_regions=16,local_HTML_targets=links,artifact_and_crop_hashes='passed',counts_and_nonduplication='passed',pdf=pdf,visual_QA='All 12 rendered PDF pages inspected in contact sheets; no clipping, overlapping text, blank pages or unsupported symbol boxes observed.')
(O/'validation.json').write_text(json.dumps(result,indent=2));hashes={str(p.relative_to(O)):hashlib.sha256(p.read_bytes()).hexdigest()for p in sorted(O.rglob('*'))if p.is_file()and p.name!='evidence_sha256.json'and'__pycache__'not in p.parts};(O/'evidence_sha256.json').write_text(json.dumps(hashes,indent=2));print(json.dumps(result,indent=2));print('Frozen files:',len(hashes))

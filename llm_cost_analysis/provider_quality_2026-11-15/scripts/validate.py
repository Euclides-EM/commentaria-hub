from pathlib import Path
import json,re,sys,hashlib,subprocess,itertools
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
from rapidfuzz.distance import Levenshtein
from text_metrics import norm,match
O=Path(__file__).resolve().parents[1]
rs=json.loads((O/'window_scores.json').read_text());vs=json.loads((O/'venice_anchor_scores.json').read_text());ss=json.loads((O/'analysis_summary.json').read_text());n=0
for r in rs:
 assert Levenshtein.distance(norm(r['reference']),r['score']['matched_normalized'])==r['score']['errors']
 for key in ['source_path','crop']:assert(O/r[key]).is_file(),r[key]
 n+=1
for r in vs:
 for key in ['OpenAI_directory','Fable_page']:
  assert Levenshtein.distance(norm(r['reference']),r[key]['matched_normalized'])==r[key]['errors'];n+=1
assert len(rs)==ss['all']['windows']==34
assert len(set((r['edition'],r['page'])for r in rs))==31
assert sum(r['characters']for r in rs)==3086
assert sum(r['score']['errors']for r in rs)==4
assert sum(r['OpenAI_directory']['errors']for r in vs)==21
assert sum(r['Fable_page']['errors']for r in vs)==0
primary=[r for r in rs if r['selection']not in ['low_confidence_challenge','high_confidence_control']];assert len(primary)==29
for p,expected in [('Fable',(8,845,0)),('OpenAI',(6,569,0))]:
 rr=[r for r in primary if r['provider']==p and r['tier']=='raw'];assert(len(rr),sum(r['characters']for r in rr),sum(r['score']['errors']for r in rr))==expected
# Independent exhaustive substring optimum on short strings, including empty candidates.
queries=[''.join(x)for n in range(1,5)for x in itertools.product('ab',repeat=n)];texts=[''.join(x)for n in range(6)for x in itertools.product('ab',repeat=n)];checks=0
for q in queries:
 for t in texts:
  optimum=min(Levenshtein.distance(q,t[a:b])for a in range(len(t)+1)for b in range(a,len(t)+1));assert match(q,t)['errors']==optimum;checks+=1
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[]
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ['href','src']and v:self.links.append(v)
local=0
for f in ['report.html','review_packet.html']:
 parser=Links();parser.feed((O/f).read_text())
 for url in parser.links:
  u=urlparse(url)
  if u.scheme or not u.path:continue
  assert(O/unquote(u.path)).exists(),(f,url);local+=1
for r in json.loads((O/'server_rule_audit.json').read_text()):
 assert not r.get('error');p=O/'data'/r['edition']/'annotations.json';assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
assert len(json.loads((O/'mixed_attribution_audit.json').read_text()))==13
assert all(p.stat().st_size for p in(O/'inputs/mixed_import_status').glob('*.md'))
# The bundled PDF reader confirms page/link/text content; rendered pages were inspected separately.
bundled='/Users/mia/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3'
code='''from pypdf import PdfReader
import json,sys
r=PdfReader(sys.argv[1]);text='\\n'.join(p.extract_text()for p in r.pages)
assert len(r.pages)==12
assert all(p.extract_text().strip()for p in r.pages)
assert all(s in text for s in ['569','845','3,116','GPT-5.6 Sol'])
links=sum(len(p.get('/Annots',[]))for p in r.pages)
assert links>=18
print(json.dumps({'pages':len(r.pages),'link_annotations':links,'text_characters':len(text)}))
'''
pdf=json.loads(subprocess.check_output([bundled,'-c',code,str(O/'output/pdf/report.pdf')],text=True))
result=dict(date='2026-11-16',scored_alignment_distances_validated=n,independent_optimality_cases=checks,local_HTML_targets_validated=local,public_annotation_snapshots=28,mixed_import_status_joins=13,arithmetic='passed',pdf=pdf,visual_review='All 12 pages rendered and inspected in contact sheets; revised detail crops checked on full rendered pages 6–8 and cohort chart on page 4; no clipping or overlapping text observed.')
(O/'validation.json').write_text(json.dumps(result,indent=2))
# Freeze source and result hashes after validation; exclude self-referential manifest and caches.
hashes={str(p.relative_to(O)):hashlib.sha256(p.read_bytes()).hexdigest()for p in sorted(O.rglob('*'))if p.is_file()and p.name!='evidence_sha256.json'and'__pycache__'not in p.parts}
(O/'evidence_sha256.json').write_text(json.dumps(hashes,indent=2));print(json.dumps(result,indent=2));print('Frozen files',len(hashes))

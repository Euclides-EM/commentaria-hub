from pathlib import Path
import json,hashlib,subprocess,re
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
O=Path(__file__).resolve().parent;R=json.loads((O/'challenge_assessments.json').read_text());C=json.loads((O/'calibration_cards.json').read_text());S=json.loads((O/'challenge_summary.json').read_text())
assert len(R)==20 and len(C)==7 and len(json.loads((O/'screening_manifest.json').read_text()))==60
assert [c['id']for c in C if c['substantive']]==['A','E']
assert all(c['judgment']for c in C)
for r in R:
 assert r['commit']!='028e6481c'and'openai_028e6481c'not in r['output_path']
 assert hashlib.sha256((O/r['image_path']).read_bytes()).hexdigest()==r['image_sha256']
 assert hashlib.sha256((O.parent/r['output_path']).read_bytes()).hexdigest()==r['artifact_sha256']
 assert(O/r['crop_path']).is_file()
for c in C:
 assert hashlib.sha256((O/c['crop']).read_bytes()).hexdigest()==c['crop_sha256']
 assert hashlib.sha256((O/c['artifact']).read_bytes()).hexdigest()==c['artifact_sha256']
primary=[r for r in R if r['cohort'].startswith('Primary')];assert len(primary)==16
for p in ['Fable','OpenAI']:
 rr=[r for r in primary if r['provider']==p];assert len(rr)==8;assert sum(r['provisional_assessment']=='Scoped pass'for r in rr)==6
assert sum(r['provisional_assessment']=='Fail'for r in primary)==1
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.script=False;self.code=''
 def handle_starttag(self,t,attrs):
  if t=='script':self.script=True
  for k,v in attrs:
   if k in ['href','src']and v:self.links.append(v)
 def handle_endtag(self,t):
  if t=='script':self.script=False
 def handle_data(self,d):
  if self.script:self.code+=d
n=0
for name in ['report.html','review_cards.html']:
 p=Parser();p.feed((O/name).read_text())
 for url in p.links:
  u=urlparse(url)
  if u.scheme or not u.path:continue
  assert(O/unquote(u.path)).is_file(),(name,url);n+=1
 if p.code:Path('/tmp/gt-review-ui.js').write_text(p.code)
node='/Users/mia/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node';subprocess.run([node,'--check','/tmp/gt-review-ui.js'],check=True,capture_output=True)
# Isolated UI simulation: no real browser ratings are touched.
test="""const fs=require('fs'),vm=require('vm');const nodes={};const storage={};const context={localStorage:{getItem:k=>storage[k],setItem:(k,v)=>storage[k]=v},document:{getElementById:id=>nodes[id]||(nodes[id]={classList:{add:()=>{}},textContent:'',value:'',hidden:true})},Date,JSON};vm.createContext(context);vm.runInContext(fs.readFileSync('/tmp/gt-review-ui.js','utf8'),context);vm.runInContext(\"rate('Q01','Right');showRatings()\",context);const r=JSON.parse(nodes.ratingsText.value);if(r.Q01.judgment!=='Right')throw Error('Rating failed');if(!nodes['status-Q01'].textContent.includes('Right'))throw Error('Status failed');process.stdout.write('pass');"""
assert subprocess.check_output([node,'-e',test],text=True)=='pass'
py='/Users/mia/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3';code="""from pypdf import PdfReader
import sys,json
r=PdfReader(sys.argv[1]);text='\\n'.join(p.extract_text()for p in r.pages);assert len(r.pages)==11;assert all(p.extract_text().strip()for p in r.pages);assert all(s in text for s in ['2025/64','45/8','n′','Seven judgments']);links=sum(len(p.get('/Annots',[]))for p in r.pages);assert links>=7;print(json.dumps(dict(pages=len(r.pages),link_annotations=links,text_characters=len(text))))
""";pdf=json.loads(subprocess.check_output([py,'-c',code,str(O/'output/pdf/report.pdf')],text=True))
result=dict(date='2026-11-16',screened_images=60,selected_challenges=20,primary_regions=16,owner_judgments_verified=7,human_confirmed_failures=['A','E'],source_hash_checks='passed',local_HTML_targets=n,review_UI_javascript_syntax='passed',isolated_rating_storage_and_display='passed',pdf=pdf,visual_review='All 11 rendered pages inspected in contact sheets; mathematical cards, focused crops, glyph substitution and diagram-wrap illustration checked at full rendered resolution.');(O/'validation.json').write_text(json.dumps(result,indent=2))
hashes={str(p.relative_to(O)):hashlib.sha256(p.read_bytes()).hexdigest()for p in sorted(O.rglob('*'))if p.is_file()and p.name!='evidence_sha256.json'and'__pycache__'not in p.parts};(O/'evidence_sha256.json').write_text(json.dumps(hashes,indent=2));print(json.dumps(result,indent=2));print('Frozen files',len(hashes))

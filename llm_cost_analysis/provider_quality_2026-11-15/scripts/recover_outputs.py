from pathlib import Path
import subprocess,json,re,hashlib
O=Path(__file__).resolve().parents[1];ROOT=O.parents[1]
def git(*a):return subprocess.check_output(['git',*a],text=True)
specs=[('Lyon_1603','OpenAI','499f64030','round-01.md','raw intermediate'),('Seville_1576','Fable','555151f05','round-01.md','raw intermediate'),('Paris_1794','OpenAI','d21b732fd','round-01.md','raw intermediate; status reports partial usage only'),('Basel_1537','Fable','c69e900c9','original.md','commit explicitly says unedited Fable output; later scan realigned'),('Paris_1685','Fable','2c6229c03','original.md','first import; pre-import curation not ruled out'),('Strasbourg_1564','OpenAI','e16046700','original.md','first import; pre-import curation not ruled out'),('Paris_1814_vol1','OpenAI','c8e9af7ba','original.md','first import; usage reports 380 requests'),('Venice_1482','OpenAI','028e6481c','original.md','directory mode; status explicitly identifies Codex'),('Venice_1482','Fable','f0a68e97e','round-01.md','raw intermediate; later page-by-page rerun')]
out=[]
for e,p,c,f,b in specs:
 prefix=f'ocrflow/store/data/transcriptions/{e}/';paths=[x for x in git('ls-tree','-r','--name-only',c,'--',prefix).splitlines()if x.endswith('/'+f)]
 folder=O/'data'/e/(p.lower()+'_'+c);folder.mkdir(parents=True,exist_ok=True);items=[]
 for path in paths:
  m=re.search(r'page-(\d+)',path)
  if not m:continue
  page=int(m[1]);txt=git('show',c+':'+path);dst=folder/f'page-{page:04}.md';dst.write_text(txt)
  items.append(dict(page=page,characters=len(txt),sha256=hashlib.sha256(txt.encode()).hexdigest(),path=str(dst.relative_to(O)),git_path=path))
 try: status=git('show',c+':docs/TRANSCRIPTION_STATUS.md')
 except subprocess.CalledProcessError: status='Status document did not yet exist. Commit message: '+git('show','-s','--format=%B',c)
 (folder/'status_at_commit.md').write_text(status)
 out.append(dict(edition=e,provider=p,commit=git('rev-parse',c).strip(),date=git('show','-s','--format=%aI',c).strip(),basis=b,filename=f,pages=len(items),nonempty_pages=sum(x['characters']>50 for x in items),outputs=items))
 print(e,p,len(items),flush=True)
(O/'output_inventory.json').write_text(json.dumps(out,indent=2))
# Full status diff is compact enough for independent provenance review.
(O/'inputs/status_history.diff').write_text(git('log','--all','-p','--format=COMMIT %h %ad %s','--date=short','--','docs/TRANSCRIPTION_STATUS.md'))

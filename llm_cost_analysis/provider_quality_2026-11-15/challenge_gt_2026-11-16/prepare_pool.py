from pathlib import Path
import json,random,urllib.request,concurrent.futures
from PIL import Image,ImageDraw,ImageOps
O=Path(__file__).resolve().parent;P=O.parent;API='https://euclides.huma-num.fr/commentaria/api/v1';inv=json.loads((P/'output_inventory.json').read_text());old=json.loads((P/'window_scores.json').read_text());exclude={}
for r in old:exclude.setdefault(r['edition'],set()).add(r['page'])
for e,pp in [('Basel_1537',[136,469]),('Seville_1576',[247,248]),('Paris_1794',[328]),('Lyon_1603',[25,64,88]),('Venice_1482',[62,100,203,234,202,109])]:exclude.setdefault(e,set()).update(pp)
datasets={r['edition']:r['dataset_id']for r in json.loads((P/'server_rule_audit.json').read_text())};editions=['Lyon_1603','Paris_1794','Seville_1576','Venice_1482','Basel_1537'];manifest=[]
for e in editions:
 i=next(i for i in inv if i['edition']==e and (e!='Venice_1482'or i['provider']=='Fable'));pages=sorted(a['page']for a in i['outputs']if a['page']>=8 and a['page']<=max(x['page']for x in i['outputs'])-7 and a['page']not in exclude.get(e,set()));rng=random.Random('math-layout-gt-2026-11-16:'+e);rng.shuffle(pages)
 for rank,page in enumerate(pages[:12],1):manifest.append(dict(edition=e,page=page,screening_rank=rank,dataset_id=datasets[e],provider=i['provider'],commit=i['commit'],execution_status='Unknown historical execution mode; sensitivity cohort only'if e=='Basel_1537'else'Individual-page round artifacts; exclude confirmed directory outputs',selection='Seeded scan screening pool; eligible challenge categories assigned from image before inspecting this output',image_url=f'{API}/datasets/{datasets[e]}/images/{page}?variant=preview',image_path=f'pool_images/{e}_{page:04}.jpg',output_path=next(a['path']for a in i['outputs']if a['page']==page),categories=None))
# Preserve the page order before fetching or inspecting any images/output.
(O/'screening_manifest.json').write_text(json.dumps(manifest,indent=2))
def fetch(r):
 p=O/r['image_path'];p.parent.mkdir(exist_ok=True)
 if not p.exists():
  with urllib.request.urlopen(r['image_url'],timeout=60)as q:p.write_bytes(q.read())
with concurrent.futures.ThreadPoolExecutor(max_workers=5)as pool:list(pool.map(fetch,manifest))
(O/'screening_contacts').mkdir(exist_ok=True)
for e in editions:
 rr=[r for r in manifest if r['edition']==e]
 for k in range(0,12,6):
  sheet=Image.new('RGB',(1800,1500),'#e8edeb');d=ImageDraw.Draw(sheet)
  for j,r in enumerate(rr[k:k+6]):
   im=Image.open(O/r['image_path']);im.thumbnail((580,710));x=(j%3)*600;y=(j//3)*750+30;sheet.paste(im,(x+(580-im.width)//2,y));d.text((x+12,y-23),f"{r['screening_rank']} | {e} | scan {r['page']}",fill='black')
  sheet.save(O/'screening_contacts'/f'{e}_{k//6+1}.jpg')
print('Fetched and screened contacts prepared:',len(manifest))

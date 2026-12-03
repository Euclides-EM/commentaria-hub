import json,subprocess,pathlib,hashlib,re
from PIL import Image,ImageDraw
O=pathlib.Path('llm_cost_analysis/value_study_2026-11-14');pairs=json.loads((O/'pilot_pairs.json').read_text());recovered=[]
for r in pairs:
 e=r['edition'];rev='99664f48e^' if e in ['London_1570','Pesaro_1572'] else '4961b8364^'
 if e not in ['London_1570','Pesaro_1572','Antwerp_1654','Glasgow_1756','Lyon_1603','Paris_1566','Seville_1576','The_Hague_1758']:continue
 path=f"ocrflow/store/data/transcriptions/{e}/page-{r['page']:04d}/round-01.md"
 p=subprocess.run(['git','show',f'{rev}:{path}'],capture_output=True)
 if p.returncode:continue
 dest=O/'data'/e/f"page-{r['page']:04d}"/'archived_round_01.md';dest.write_bytes(p.stdout)
 recovered.append(dict(edition=e,page=r['page'],revision=subprocess.check_output(['git','rev-parse',rev],text=True).strip(),git_path=path,sha256=hashlib.sha256(p.stdout).hexdigest(),path=str(dest)))
(O/'archived_rounds.json').write_text(json.dumps(recovered,indent=2))
(O/'review').mkdir(exist_ok=True)
for e in sorted(set(r['edition'] for r in pairs)):
 rs=[r for r in pairs if r['edition']==e];canvas=Image.new('RGB',(1800,1900),'white');d=ImageDraw.Draw(canvas);notes=[]
 for k,r in enumerate(rs):
  im=Image.open(r['image_path']);w,h=im.size
  # Fixed band chosen independently of differences, upper-middle main text.
  im=im.crop((0,int(h*.28),w,int(h*.48)));im.thumbnail((890,540))
  x=(k%2)*900;y=(k//2)*625;canvas.paste(im,(x,y+40));d.text((x+8,y+8),f"{e} scan {r['page']} | {r['selection']} | conf {r['baseline'].get('confidence_mean')}",fill='black')
  notes.append(f"\nSCAN {r['page']} {r['selection']}\nBASELINE\n{r['baseline']['core_text']}\nEDITION\n{r['corrected']['core_text']}\n")
 canvas.save(O/'review'/f'{e}.jpg');(O/'review'/f'{e}.txt').write_text('\n'.join(notes))
print('Recovered',len(recovered),'rounds; review packets',len(set(r['edition'] for r in pairs)))

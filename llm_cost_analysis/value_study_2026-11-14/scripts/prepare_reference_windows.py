"""Freeze image windows before reading paired text. References are manually supplied later."""
from pathlib import Path
import json,re,statistics
from PIL import Image,ImageDraw
O=Path(__file__).resolve().parents[1];pairs=json.loads((O/'pilot_pairs.json').read_text());out=O/'reference_windows';out.mkdir(exist_ok=True);windows=[]
greek_sides={112:'left',310:'left',381:'right',599:'right',338:'left'}
for r in pairs:
 if r['edition']=='Strasbourg_1564':continue
 a=r['baseline'];w,h=Image.open(r['image_path']).size
 ls=[l for l in a['lines'] if l['core'] and l.get('box') and l['chars']>=20 and l['type'] not in ['margin','footnote','handwritten']]
 side=greek_sides.get(r['page']) if r['edition']=='Oxford_1703' else None
 if side:ls=[l for l in ls if ((l['box'][0]+l['box'][2])/2<w/2)==(side=='left')]
 if not ls:
  windows.append(dict(edition=r['edition'],page=r['page'],selection=r['selection'],status='No eligible OCR-located text window; retain as page diagnostic'));continue
 anchor=min(ls,key=lambda l:(abs((l['box'][1]+l['box'][3])/2-.35*h),l['box'][0]))
 block=anchor['id'].rsplit('_',1)[0];bl=[l for l in a['lines'] if l['core'] and l.get('box') and l['id'].rsplit('_',1)[0]==block]
 bl.sort(key=lambda l:l['box'][1]);idx=bl.index(anchor);start=max(0,min(idx,len(bl)-3));chosen=bl[start:start+3]
 boxes=[l['box'] for l in chosen];box=[max(0,min(b[0] for b in boxes)-5),max(0,min(b[1] for b in boxes)-3),min(w,max(b[2] for b in boxes)+5),min(h,max(b[3] for b in boxes)+3)]
 im=Image.open(r['image_path']).crop(tuple(map(int,box)));path=out/f"{r['edition']}_{r['page']:04d}.png";im.save(path)
 windows.append(dict(edition=r['edition'],page=r['page'],selection=r['selection'],status='Pending image transcription',target_script_region=side or 'OCR-located main text',crop=str(path.relative_to(O)),box=box,line_ids=[l['id'] for l in chosen],page_confidence=a['confidence_mean'],window_confidence=sum(l['chars']*l['confidence'] for l in chosen if l['confidence'] is not None)/max(sum(l['chars'] for l in chosen if l['confidence'] is not None),1),reference=None))
(O/'reference_window_manifest.json').write_text(json.dumps(windows,ensure_ascii=False,indent=2))
for e in sorted(set(r['edition'] for r in windows)):
 rr=[r for r in windows if r['edition']==e and 'crop' in r];canvas=Image.new('RGB',(1500,len(rr)*240),'white');d=ImageDraw.Draw(canvas)
 for i,r in enumerate(rr):
  im=Image.open(O/r['crop']);im.thumbnail((1480,205));canvas.paste(im,(10,i*240+30));d.text((10,i*240+5),f"{e} scan {r['page']} | {r['selection']}",fill='black')
 canvas.save(out/f'{e}_contact.png')
print(len(windows),'windows,',sum('crop'in r for r in windows),'eligible')

from pathlib import Path
import json,re,sys
from text_metrics import norm,mdcore,match
O=Path(__file__).resolve().parents[1];V=O.parent/'value_study_2026-11-14';inv=json.loads((O/'output_inventory.json').read_text());new=json.loads((O/'inputs/new_references.json').read_text());manifest={(r['edition'],r['page']):r for r in json.loads((O/'new_sample_manifest.json').read_text())};rows=[]
for x in new:
 e=x['edition'];p=x['page'];i=next(i for i in inv if i['edition']==e);a=next((a for a in i['outputs']if a['page']==p),None)
 if a is None:print('MISSING',e,p);continue
 txt=(O/a['path']).read_text();q=norm(x['reference']);m=match(q,norm(mdcore(txt)));r=dict(x,provider=i['provider'],commit=i['commit'],tier='raw'if i['filename']=='round-01.md'or e=='Basel_1537'else'first import',selection='New seeded page / image-selected excerpt',characters=len(q),score=m,source_path=a['path'],crop=manifest[e,p]['crop'],image_url=manifest[e,p]['image_url']);rows.append(r);print(e,p,x['language'],len(q),m['errors'],m['matched_normalized'],flush=True)
# Reuse already image-checked excerpts only for sole-provider editions; retain original sampling label.
for r in json.loads((V/'reference_window_scores.json').read_text()):
 if r['Edition']not in ['Lyon_1603','Seville_1576','Paris_1685']or r['Status']!='Scored':continue
 e=r['Edition'];p=r['Page'];i=next(i for i in inv if i['edition']==e);a=next(a for a in i['outputs']if a['page']==p);q=norm(r['Reference']);m=match(q,norm(mdcore((O/a['path']).read_text())));rows.append(dict(edition=e,page=p,language={'Lyon_1603':'Latin','Seville_1576':'Spanish','Paris_1685':'French'}[e],reference=r['Reference'],provider=i['provider'],commit=i['commit'],tier='raw'if i['filename']=='round-01.md'else'first import',selection=r['Selection'],characters=len(q),score=m,source_path=a['path'],crop=str((V/r['Crop']).relative_to(O.parent)),image_url=next(p['image_url']for p in json.loads((V/'pilot_pairs.json').read_text())if p['edition']==e and p['page']==r['Page'])))
(O/'window_scores.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))

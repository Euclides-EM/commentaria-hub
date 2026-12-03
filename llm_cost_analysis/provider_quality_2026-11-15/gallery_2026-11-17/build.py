from pathlib import Path
import json,urllib.request,concurrent.futures,xml.etree.ElementTree as ET,html,os,datetime
O=Path(__file__).resolve().parent; P=O.parent; G=P/'challenge_gt_2026-11-16'; API='https://euclides.huma-num.fr/commentaria/api/v1'; T='{http://www.tei-c.org/ns/1.0}'
rows=[r for r in json.loads((P/'gt_review_batch3_2026-11-17/challenge_assessments_after_batch3.json').read_text()) if r['provisional_assessment']!='Partial check']
(O/'ocr').mkdir(exist_ok=True)
def fetch(r):
 anns=json.loads((P/'data'/r['edition']/'annotations.json').read_text()); candidates=[a for a in anns if a.get('ocred') or a.get('name','').lower().startswith('ocr')]; candidates.sort(key=lambda a:('grc' in a.get('name','').lower(),a.get('created_at','')))
 r['ocr_candidates']=[{'id':a['id'],'name':a.get('name'),'created_at':a.get('created_at')} for a in candidates]
 if not candidates:
  inventory=O/'ocr'/f"{r['edition']}_annotations.json"
  try:
   if not inventory.exists():
    with urllib.request.urlopen(f"{API}/datasets/{r['dataset_id']}/annotations",timeout=45) as f:inventory.write_bytes(f.read())
   live=json.loads(inventory.read_text());candidates=[a for a in live if a.get('ocred') or a.get('name','').lower().startswith('ocr')];candidates.sort(key=lambda a:('grc' in a.get('name','').lower(),a.get('created_at','')))
  except Exception as e:r['ocr_error']=str(e);return r
 if not candidates:r['ocr_error']='No OCR annotation found in saved or current public annotation inventory';return r
 a=candidates[0];r['ocr_annotation']=a['id'];r['ocr_url']=f"{API}/datasets/{r['dataset_id']}/annotations/{a['id']}/tei/{r['page']}?image_variant=preview";path=O/'ocr'/f"{r['id']}.xml"
 try:
  if not path.exists():
   with urllib.request.urlopen(r['ocr_url'],timeout=45) as f:path.write_bytes(f.read())
  root=ET.fromstring(path.read_bytes());body=root.find(f'{T}text/{T}body');divs=body.findall(f'.//{T}div[@type="transcription"]') if body is not None else [];chosen=next((d for d in divs if d.get('n','').lower()=='original'),divs[0] if divs else body)
  if chosen is None:raise ValueError('No TEI body')
  blocks=chosen.findall(f'.//{T}ab');texts=[]
  for b in blocks:
   lines=b.findall(f'.//{T}l');texts.append('\n'.join(' '.join(''.join(l.itertext()).split()) for l in lines) if lines else ' '.join(''.join(b.itertext()).split()))
  r['ocr_text']='\n\n'.join(texts).strip() or '\n'.join(' '.join(''.join(x.itertext()).split()) for x in chosen.findall(f'.//{T}p'))
  if not r['ocr_text']:r['ocr_error']='Annotation returned no recognized text'
  r['ocr_snapshot']='ocr/'+path.name
 except Exception as e:r['ocr_error']=str(e)
 return r
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:rows=list(pool.map(fetch,rows))
(O/'cases.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
esc=lambda s:html.escape(str(s));rel=lambda p:os.path.relpath(p,O)
css='''body{font:17px/1.55 system-ui;margin:0;background:#f4f3ef;color:#172a35}main{max-width:1500px;margin:auto;padding:32px}h1{font-size:40px}h2{border-bottom:3px solid #294b60;padding-top:35px}article{background:white;border:1px solid #ccd3d6;border-radius:14px;padding:26px;margin:25px 0}nav{display:flex;gap:16px;flex-wrap:wrap;position:sticky;top:0;background:#f4f3ef;padding:14px;z-index:2}a{color:#075b91}.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:16px/1.6 Georgia,serif;background:#f5f6f7;padding:18px;max-height:600px;overflow:auto}.scan{max-width:100%;max-height:700px;object-fit:contain;display:block;margin:auto}.tag{padding:5px 12px;border-radius:20px;background:#e0eee5}.fail{background:#fae1dd}.note{background:#fff0cd;padding:18px;border-radius:8px}summary{cursor:pointer;font-weight:650}.verdict{border-left:5px solid #507363;padding:12px 20px;background:#f0f5f2}li{margin:7px 0}@media(max-width:850px){.grid{grid-template-columns:1fr}main{padding:15px}}'''
body='''<h1>OpenAI & Fable: the 19 resolved difficult-content checks</h1><p>Scan → available OCR → saved model output → scoped judgment. Updated 17 November 2026.</p><p class="note"><b>What these labels mean:</b> “Success” means no material error found in the named features, often from a provisional assistant check. It does not certify the page. Failures identify a specific confirmed error. Different editions and unmatched difficulty prevent interpreting these counts as comparative accuracy rates. Basel has unknown historical execution settings.</p><p><b>OCR provenance:</b> OCR below is a newly retrieved public annotation snapshot, selected from the saved inventory’s OCR annotations (earliest non-Greek-specific candidate). We have not verified that it is the exact historical input to the saved model run. Reading order in TEI can differ from the corrector’s input serialization. Do not infer every OCR/model difference was a model correction. Full-page OCR and model text are shown without an automatic claim of line-by-line alignment.</p>'''
sections=[('openai-success','OpenAI success','OpenAI','Scoped pass'),('fable-success','Fable success','Fable','Scoped pass'),('openai-fail','OpenAI fail','OpenAI','Fail'),('fable-fail','Fable fail','Fable','Fail')]
body+='<nav>'+''.join(f'<a href="#{sid}">{title} ({sum(r["provider"]==provider and r["provisional_assessment"]==status for r in rows)})</a>' for sid,title,provider,status in sections)+'</nav>'
for sid,title,provider,status in sections:
 subset=[r for r in rows if r['provider']==provider and r['provisional_assessment']==status];body+=f'<section id="{sid}"><h2>{title} · {len(subset)}</h2>'
 for r in subset:
  src=P/r['output_path'];image=G/r['crop_path'];full=G/r['image_path'];hub=f"https://euclides.huma-num.fr/hub/?datasetId={r['dataset_id']}&currentPageOrKey={r['page']}&annotationTab=text"
  body+=f'<article id="{r["id"]}"><h3>{r["id"]} · {esc(r["edition"].replace("_"," "))} · facsimile image {r["page"]}</h3><span class="tag {"fail" if status=="Fail" else ""}">{esc(title)}</span><p><b>Feature checked:</b> {esc(r["target"])}</p><a href="{esc(rel(full))}" target="_blank"><img class="scan" loading="lazy" src="{esc(rel(image))}" alt="{esc(r["edition"])} image {r["page"]}, reviewed region"></a><p><a href="{esc(rel(full))}" target="_blank">Full scan</a> · <a href="{hub}" target="_blank">Huma-Num page</a></p><div class="verdict"><b>What we deemed right/wrong</b><p>{esc(r["assessment_basis"])}</p><p><b>Validation:</b> {esc(r["review_status"])}</p></div>'
  expected=r['GT'].get('expected',[])
  if 'expected_rows' in r['GT']:expected=expected+['Expected table rows: '+json.dumps(r['GT']['expected_rows'],ensure_ascii=False)]
  body+='<details><summary>Scan-based reference: features checked</summary><ul>'+''.join('<li>'+esc(x)+'</li>' for x in expected)+'</ul><p>Assistant scan reference, with owner validation only where stated above.</p></details>'
  ocr=r.get('ocr_text') or r.get('ocr_error','Unavailable');body+=f'<div class="grid"><div><h4>What OCR detected — available annotation</h4><p>Annotation: {esc(r.get("ocr_annotation","Unavailable"))}. Historical-input match unverified.</p><pre>{esc(ocr)}</pre>'
  if r.get('ocr_snapshot'):body+=f'<a href="{r["ocr_snapshot"]}">Saved OCR TEI</a> · <a href="{esc(r["ocr_url"])}">Public API source</a>'
  body+=f'</div><div><h4>What {provider} produced — saved historical output</h4><p>Original Markdown shown literally; figure descriptions are model output, not printed prose.</p><pre>{esc(src.read_text())}</pre><a href="{esc(rel(src))}">Saved output</a> · <a href="https://github.com/MiaMish/elements-dh/commit/{r["commit"]}">Source commit</a><p>{esc(r["execution_status"])}</p></div></div></article>'
 body+='</section>'
body+='<p>Excluded unresolved case: Q18, Basel 1537 image 61. Owner could not determine the remaining construction labels. Earlier reports remain unchanged.</p>'
(O/'index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>19 scan checks — OpenAI vs Fable</title><style>'+css+'</style><main>'+body+'</main></html>')
print(json.dumps({'cases':len(rows),'ocr_available':sum(bool(r.get('ocr_text')) for r in rows),'errors':[{ 'id':r['id'],'error':r['ocr_error']} for r in rows if r.get('ocr_error')]},indent=2))

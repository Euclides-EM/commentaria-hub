"""Freeze paired TEI and OCR confidence probes; makes read-only Huma-Num requests."""
import pathlib,json,csv,re,random,hashlib,urllib.request,urllib.error,concurrent.futures,xml.etree.ElementTree as ET,statistics,time
ROOT=pathlib.Path(__file__).resolve().parents[3]
OUT=ROOT/'llm_cost_analysis/value_study_2026-11-14'
DATA=OUT/'data';DATA.mkdir(exist_ok=True)
API='https://euclides.huma-num.fr/commentaria/api/v1'
NS={'t':'http://www.tei-c.org/ns/1.0'};T='{'+NS['t']+'}';XMLID='{http://www.w3.org/XML/1998/namespace}id'
pilot=json.load(open(OUT/'proposed_pilot.json'))
cost={r['Edition']:r for r in csv.DictReader(open(ROOT/'llm_cost_analysis/llm-curation-costs.csv'))}
# Basel's current dataset contains no OCR baseline after scan replacement. Keep the exclusion explicit.
pilot=[r for r in pilot if r['edition']!='Basel_1562']
r=cost['Seville_1576'];pilot.append({'edition':'Seville_1576','stratum':'Spanish (replacement for unpaired Basel_1562)','dataset_id':r['Dataset ID'],'facsimile_pages':int(r['Facsimile pages'])})
# Strasbourg 1564's OCR-labelled annotation returns no recognized text. Preserve it as a missing-baseline diagnostic,
# and add Paris 1566 rather than treating restoration from an empty baseline as measured OCR improvement.
r=cost['Paris_1566'];pilot.append({'edition':'Paris_1566','stratum':'Latin, before 1650 (replacement for empty Strasbourg_1564 baseline)','dataset_id':r['Dataset ID'],'facsimile_pages':int(r['Facsimile pages'])})
def get(url,path):
 if path.exists():return path.read_bytes()
 req=urllib.request.Request(url,headers={'User-Agent':'ElementsDH-value-study/1.0'})
 with urllib.request.urlopen(req,timeout=45) as response:data=response.read()
 path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data);return data
def cleantext(el):return ' '.join(''.join(el.itertext()).split())
def parse(data):
 root=ET.fromstring(data);body=root.find('t:text/t:body',NS)
 if body is None:return {'error':'No TEI body'}
 divs=body.findall('.//t:div[@type="transcription"]',NS)
 if not divs:divs=[body]
 chosen=next((d for d in divs if d.get('n','').lower()=='original'),divs[0])
 cert={r.get('target','').lstrip('#'):float(r.get('degree')) for r in root.findall('.//t:certainty',NS) if r.get('degree') is not None}
 zones={z.get(XMLID):z for z in root.findall('.//t:zone',NS)}
 surface=root.find('.//t:surface',NS);sw=float(surface.get('lrx',1)) if surface is not None else None;sh=float(surface.get('lry',1)) if surface is not None else None
 lines=[];blocks=[]
 exclude=('running','catch','quire','signature','page-number','numbering','graphic','diagram','ornament','figure','curated','decoration')
 for ab in chosen.findall('.//t:ab',NS):
  typ=ab.get('type','');is_core=not any(x in typ.lower() for x in exclude)
  block={'id':ab.get(XMLID),'type':typ,'text':cleantext(ab),'core':is_core};blocks.append(block)
  for l in ab.findall('.//t:l',NS):
   lid=l.get(XMLID,'');z=zones.get('z_'+lid)
   text=cleantext(l)
   if not text:continue
   rec={'id':lid,'type':typ,'text':text,'chars':len(text),'confidence':cert.get(lid),'core':is_core}
   if z is not None:rec['box']=[float(z.get(k,0)) for k in ['ulx','uly','lrx','lry']]
   lines.append(rec)
 core=[l for l in lines if l['core']];scored=[l for l in core if l['confidence'] is not None]
 vals=[l['confidence'] for l in scored];weights=[l['chars'] for l in scored]
 def quant(q):
  if not vals:return None
  v=sorted(vals);return v[round((len(v)-1)*q)]
 text='\n'.join(l['text'] for l in core)
 return {'transcription_labels':[d.get('n','') for d in divs],'selected_label':chosen.get('n',''),'surface_width':sw,'surface_height':sh,'lines':lines,'blocks':blocks,'core_text':text,'core_chars':sum(l['chars'] for l in core),'core_lines':len(core),'confidence_lines':len(scored),'confidence_coverage':len(scored)/len(core) if core else 0,'confidence_mean':sum(v*w for v,w in zip(vals,weights))/sum(weights) if weights else None,'confidence_p10':quant(.1),'confidence_fraction_below_090':sum(w for v,w in zip(vals,weights) if v<.90)/sum(weights) if weights else None,'confidence_fraction_below_095':sum(w for v,w in zip(vals,weights) if v<.95)/sum(weights) if weights else None,'confidence_all_one':bool(vals) and all(v==1 for v in vals)}
def audit(row):
 name=row['edition'];folder=DATA/name;folder.mkdir(exist_ok=True)
 try:
  anns=json.loads(get(f"{API}/datasets/{row['dataset_id']}/annotations",folder/'annotations.json'))
  candidates=[a for a in anns if a.get('ocred') or a.get('name','').lower().startswith('ocr')]
  if not candidates:return {**row,'error':'No OCR annotation available'}
  # Preserve all alternative models. For Oxford a whole-page Catmus baseline and a Greek-specific alternative are both retained.
  candidates.sort(key=lambda a:('grc' in a.get('name','').lower(),a.get('created_at','')))
  primary=next((a for a in candidates if 'grc' not in a.get('name','').lower()),candidates[0])
  return {**row,'primary_annotation':primary['id'],'annotation_candidates':[{'id':a['id'],'name':a.get('name'),'ocred_flag':a.get('ocred'),'ground_truth':a.get('ground_truth'),'pages':a.get('pages'),'models':[r.get('model') for r in a.get('applied_rules') or [] if r.get('model_type')=='text'],'llm_rules':[r for r in a.get('applied_rules') or [] if 'llm' in r.get('type','')]} for a in candidates],'raw_llm_attribution':'Unverified; compare current edition workflow, not isolated LLM effect'}
 except Exception as e:return {**row,'error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:audits=list(pool.map(audit,pilot))
(OUT/'source_audit.json').write_text(json.dumps(audits,indent=2))
tasks=[]
for row in audits:
 if 'error' in row:continue
 seed=int(hashlib.sha256(row['edition'].encode()).hexdigest()[:12],16)+20261114;rng=random.Random(seed);n=row['facsimile_pages']
 for quarter in range(4):
  candidates=list(range(1+n*quarter//4,1+n*(quarter+1)//4));rng.shuffle(candidates)
  for order,page in enumerate(candidates[:4]):tasks.append({**row,'page':page,'quarter':quarter+1,'candidate_order':order,'probability_selected':order==0})
def baseline(task):
 name=task['edition'];page=task['page'];ann=task['primary_annotation'];folder=DATA/name/f'page-{page:04d}'
 url=f"{API}/datasets/{task['dataset_id']}/annotations/{ann}/tei/{page}?image_variant=preview"
 try:
  data=get(url,folder/'annotation.xml');parsed=parse(data);return {**task,'annotation_url':url,'annotation_path':str(folder/'annotation.xml'),'baseline':parsed}
 except Exception as e:return {**task,'error':str(e),'annotation_url':url}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:probes=list(pool.map(baseline,tasks))
(OUT/'confidence_probes.json').write_text(json.dumps(probes,indent=2))
selected=[]
for audit in audits:
 rs=[r for r in probes if r['edition']==audit['edition'] and 'error' not in r];representative=[r for r in rs if r['probability_selected']]
 for r in representative:selected.append({**r,'selection':'probability','design_weight':None})
 extra=[r for r in rs if not r['probability_selected'] and r['baseline'].get('confidence_mean') is not None and r['baseline']['core_chars']>100]
 if extra:
  extra.sort(key=lambda r:r['baseline']['confidence_mean']);selected.append({**extra[0],'selection':'low_confidence_challenge','design_weight':None})
  if len(extra)>1:selected.append({**extra[-1],'selection':'high_confidence_control','design_weight':None})
 # Confidence missing is not high confidence: select deterministic diagnostic pages if no scores exist.
 else:
  extra=[r for r in rs if not r['probability_selected']]
  for r in extra[:2]:selected.append({**r,'selection':'confidence_unavailable_challenge','design_weight':None})
def pair(task):
 name=task['edition'];page=task['page'];folder=DATA/name/f'page-{page:04d}'
 editionbase=re.sub(r'_vol\d+$','',name);m=re.search(r'_vol(\d+)$',name);url=f"{API}/editions/{editionbase}/tei/{page}"+(f'?volume={m[1]}' if m else '')
 result={**task,'edition_url':url,'edition_path':str(folder/'edition.xml')}
 try:
  data=get(url,folder/'edition.xml');result['corrected']=parse(data)
 except Exception as e:result['edition_error']=str(e)
 try:
  imageurl=f"{API}/datasets/{task['dataset_id']}/images/{page}?variant=preview";get(imageurl,folder/'image.jpg');result.update(image_path=str(folder/'image.jpg'),image_url=imageurl)
 except Exception as e:result['image_error']=str(e)
 if name=='Oxford_1703':
  alt=next((a for a in task['annotation_candidates'] if 'grc' in a['name'].lower()),None)
  if alt:
   try:
    alturl=f"{API}/datasets/{task['dataset_id']}/annotations/{alt['id']}/tei/{page}?image_variant=preview";result['greek_alternative']=parse(get(alturl,folder/'greek_annotation.xml'));result['greek_alternative_url']=alturl
   except Exception as e:result['greek_alternative_error']=str(e)
 return result
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:pairs=list(pool.map(pair,selected))
(OUT/'pilot_pairs.json').write_text(json.dumps(pairs,indent=2))
print(json.dumps({'audits':[(r['edition'],r.get('primary_annotation'),r.get('error')) for r in audits],'probes':len(probes),'probe_errors':sum('error' in r for r in probes),'selected_pairs':len(pairs),'pair_errors':[(r['edition'],r['page'],r.get('edition_error'),r.get('image_error')) for r in pairs if 'edition_error' in r or 'image_error' in r],'selections':{k:sum(r['selection']==k for r in pairs) for k in {r['selection'] for r in pairs}}},indent=2))

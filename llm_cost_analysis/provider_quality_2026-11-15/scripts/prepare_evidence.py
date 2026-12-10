from pathlib import Path
import json,shutil,hashlib,re
O=Path(__file__).resolve().parents[1];V=O.parent/'value_study_2026-11-14';(O/'review').mkdir(exist_ok=True)
rs=json.loads((O/'window_scores.json').read_text());oldpairs={(r['edition'],r['page']):r for r in json.loads((V/'pilot_pairs.json').read_text())};aud={r['edition']:r for r in json.loads((O/'server_rule_audit.json').read_text())};inv=json.loads((O/'output_inventory.json').read_text())
for r in rs:
 if r['selection']in ['probability','high_confidence_control','low_confidence_challenge']:
  src=V/'reference_windows'/f"{r['edition']}_{r['page']:04}.png";dst=O/'review'/src.name;shutil.copyfile(src,dst);r['crop']=str(dst.relative_to(O))
 r['dataset_id']=aud[r['edition']]['dataset_id'];r['hub_url']=f"https://euclides.huma-num.fr/hub/?datasetId={r['dataset_id']}&currentPageOrKey={r['page']}&annotationTab=text";r['reference_status']='Unblinded assistant reference, image-checked and revised where needed; not independent expert gold'
(O/'window_scores.json').write_text(json.dumps(rs,ensure_ascii=False,indent=2))
cases=[]
def case(e,p,title,conclusion,detail,crop,output):
 ds=aud[e]['dataset_id'];dst=O/'review'/f'case_{e}_{p}{Path(crop).suffix}';shutil.copyfile(crop,dst);cases.append(dict(edition=e,page=p,title=title,conclusion=conclusion,detail=detail,crop=str(dst.relative_to(O)),output=output,hub_url=f'https://euclides.huma-num.fr/hub/?datasetId={ds}&currentPageOrKey={p}&annotationTab=text'))
oldcases=json.loads((V/'review_cases.json').read_text())
for e,p,title,conclusion,detail in [
 ('Lyon_1603',64,'A consequential wrong number in raw OpenAI output','Printed 4 becomes ¼.','The scan prints “Quadrat. AL. 4”; Codex round-01 already says “¼”. This is a wrong model reading, not proof it worsened a correct OCR numeral: the OCR calculation was incomplete. This probability-sampled page was excluded from prose CER because the full notation could not be scored reliably. The severe error still belongs in the decision.'),
 ('Seville_1576',215,'Fable repairs a geometric point label','OCR BO becomes BD in the raw Fable round.','The scan and construction support BD. This repair is present in the saved first-round artifact, before later curation. It demonstrates material usefulness in Spanish; it is not a comparison with OpenAI on the same page.'),
 ('Paris_1685',362,'Fable-associated output preserves important numbers','The first import has 3:1, 96 sides and 223:71.','These numbers match the scan and repair the current OCR reading. Git moves this evidence earlier than the current curated edition, but the first-import text is not a proven untouched Fable response. Do not attribute an exact error reduction solely to the model.')]:
 c=next(c for c in oldcases if c['edition']==e and c['page']==p);i=next(i for i in inv if i['edition']==e);a=next(a for a in i['outputs']if a['page']==p);case(e,p,title,conclusion,detail,V/c['crop'],a['path'])
for e,p,title,conclusion,detail in [
 ('Paris_1794',208,'OpenAI preserves a French theorem','AG, AL, ABCD, AE and AI agree with the scan.','The original Codex round reproduces the central theorem about two rectangular parallelepipeds. The 88-character normalized reference has zero edits. This is a positive OpenAI example selected from a seeded page sample.'),
 ('Strasbourg_1564',65,'An OpenAI-associated Greek statement reads correctly','The vertically opposite angles proposition matches the scan.','All 69 normalized reference characters agree. This is an initial-import artifact associated with the documented Codex run, not a saved raw round: any curation before import is unknown. It counters a blanket claim that OpenAI-associated Greek output is unusable.'),
 ('Basel_1537',171,'Explicitly unedited Fable output is strong in Latin','The central parallelogram statement matches the scan.','The import commit explicitly says “purely what I got from Fable, no edits yet”. The checked statement has zero normalized edits in 116 characters. Raw and current scan page alignment was independently checked here; original full-run settings remain unknown.')]:
 r=next(r for r in rs if r['edition']==e and r['page']==p);case(e,p,title,conclusion,detail,O/r['crop'],r['source_path'])
for p,title,conclusion,detail in [
 (100,'Venice: a repaired point label','Earlier R.c → later k.c; the scan supports k.c.','Both saved outputs refer to the same scan. The later run repairs a mathematical identifier and restores Proposition 24 from “2a”. Provider, execution mode, date and possibly prompt/model version all changed, so this is a workflow comparison.'),
 (234,'Venice: restored number of bases','Earlier missing number → later 72 bases.','The scan visibly prints “corpus.72.basium”. The early output loses 72; the later Fable round restores it. This is substantive evidence for rerunning this failed directory workflow.'),
 (109,'Venice: restored proof reference','Earlier “is” → later definition 16.','The scan prints “16.diffinitionẽ”. The earlier output has “per.is.oiffinitioné”; the later Fable output restores “16”. A garbled reference makes the proof harder to follow.')]:
 a=next(a for i in inv if i['edition']=='Venice_1482'and i['provider']=='Fable'for a in i['outputs']if a['page']==p);case('Venice_1482',p,title,conclusion,detail,V/'reference_windows'/f'Venice_1482_{p:04}.png',a['path'])
# Display focused scan details in the illustrated report; keep original crops alongside.
from PIL import Image
boxes={('Lyon_1603',64):(0,220,450,280),('Seville_1576',215):(0,335,900,415),('Paris_1685',362):(0,425,801,565),('Basel_1537',171):(120,65,1150,137),('Strasbourg_1564',65):(250,65,1062,245),('Paris_1794',208):(200,120,1074,244)}
manifest=[]
for cc in cases:
 key=(cc['edition'],cc['page'])
 if key not in boxes:continue
 p=O/cc['crop'];new=p.with_name(p.stem+'_detail.png');Image.open(p).crop(boxes[key]).save(new);manifest.append(dict(edition=key[0],page=key[1],source=cc['crop'],box=boxes[key],detail=str(new.relative_to(O))));cc['crop']=str(new.relative_to(O))
(O/'review/crop_details.json').write_text(json.dumps(manifest,indent=2))
(O/'review_cases.json').write_text(json.dumps(cases,ensure_ascii=False,indent=2))
rev=[dict(edition=e,page=p,change=c,basis='Rechecked scan after a disagreement with model text; unblinded revision, retained openly')for e,p,c in [
 ('Basel_1537',60,'Reference sunt corrected to printed fiunt.'),('Basel_1537',336,'Abbreviation represented as q plus tilde for the content score; glyph-shape variants are not treated as semantic errors.'),('Strasbourg_1564',129,'Printed conjunction abbreviation expanded to καὶ in evaluation reference only; transcription files untouched.'),('Paris_1814_vol1',134,'Reference point label ΑΓ corrected to printed ΔΓ in Latin window.'),('Paris_1814_vol1',373,'Reference point label ΑΒ corrected to printed ΔΒ in French window.'),('Venice_1482',203,'Reference eisdem corrected to printed eisdẽ; nasal abbreviation retained.')]]
(O/'reference_revision_log.json').write_text(json.dumps(rev,ensure_ascii=False,indent=2))
(O/'window_adjudication.json').write_text(json.dumps([dict(edition='Strasbourg_1564',page=194,edits=1,reading='Printed progrediatur; initial-import output progreditur',interpretation='Diplomatic verb-form discrepancy; meaning remains recognizable; not a demonstrated broken proof'),dict(edition='Seville_1576',page=30,edits=3,reading='Reference 2.proposiciõ versus raw z.ppoſiciõ',interpretation='Historical 2/z shape and abbreviation rendering; citation/glyph issue requires specialist adjudication; no demonstrated broken proof in this short window')],indent=2))

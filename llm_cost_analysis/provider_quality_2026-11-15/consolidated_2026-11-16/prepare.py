from pathlib import Path
import json,hashlib,shutil,collections
O=Path(__file__).resolve().parent;P=O.parent;S=P/'challenge_gt_2026-11-16';B=P/'gt_review_batch2_2026-11-16';(O/'evidence').mkdir(exist_ok=True);(O/'inputs').mkdir(exist_ok=True)
# Preserve all three source versions and their frozen evidence records.
paths=[P/'report.html',P/'report.md',P/'output/pdf/report.pdf',P/'manager_brief.md',P/'analysis_summary.json',P/'output_inventory.json',P/'server_rule_audit.json',S/'report.html',S/'report.md',S/'output/pdf/report.pdf',S/'manager_brief.md',S/'calibration_cards.json',S/'challenge_assessments.json',S/'provisional_image_gt.json',S/'gt_revision_log.json',B/'addendum.html',B/'judgments.json',B/'cumulative_judgments.json',B/'challenge_assessments_after_batch2.json',B/'summary.json']
manifest={str(p.resolve()):hashlib.sha256(p.read_bytes()).hexdigest()for p in paths};(O/'source_versions_sha256.json').write_text(json.dumps(manifest,indent=2))
for dst,src in [('prose_summary.json',P/'analysis_summary.json'),('updated_regions.json',B/'challenge_assessments_after_batch2.json'),('original_challenge_summary.json',S/'challenge_summary.json'),('provenance_audit.json',P/'server_rule_audit.json')]:shutil.copyfile(src,O/'inputs'/dst)
cc=json.loads((B/'cumulative_judgments.json').read_text());inv=json.loads((P/'output_inventory.json').read_text());datasets={r['edition']:r['dataset_id']for r in json.loads((P/'server_rule_audit.json').read_text())}
for c in cc:
 base=S if c['id']in'ABCDEFG'else B;crop=base/c['crop'];artifact=(base/c['artifact']).resolve();image=O/'evidence'/f"case_{c['id']}.png";md=O/'evidence'/f"case_{c['id']}.md";shutil.copyfile(crop,image);shutil.copyfile(artifact,md)
 assert hashlib.sha256(crop.read_bytes()).hexdigest()==c['crop_sha256'];assert hashlib.sha256(artifact.read_bytes()).hexdigest()==c['artifact_sha256']
 c.update(original_crop=str(crop.resolve()),original_artifact=str(artifact),crop=str(image.relative_to(O)),artifact=str(md.relative_to(O)),display_crop=str(image.relative_to(O)),hub_url=f"https://euclides.huma-num.fr/hub/?datasetId={datasets[c['edition']]}&currentPageOrKey={c['page']}&annotationTab=text")
 for i in inv:
  a=next((a for a in i['outputs']if(P/a['path']).resolve()==artifact),None)
  if a:c['commit']=i['commit'];c['git_url']=f"https://github.com/MiaMish/elements-dh/blob/{i['commit']}/{a['git_path']}";c['evidence_tier']=i['basis'];break
 if c['id']=='C':shutil.copyfile(S/'cards/C_detail.png',O/'evidence/case_C_detail.png');c['display_crop']='evidence/case_C_detail.png'
(O/'owner_judgments.json').write_text(json.dumps(cc,ensure_ascii=False,indent=2))
regions=json.loads((O/'inputs/updated_regions.json').read_text());ed=[]
for e in dict.fromkeys(r['edition']for r in regions):
 rr=[r for r in regions if r['edition']==e];ed.append(dict(edition=e,provider=rr[0]['provider'],cohort=rr[0]['cohort'],regions=len(rr),no_material_error_found=sum(r['provisional_assessment']=='Scoped pass'for r in rr),confirmed_failure=sum(r['provisional_assessment']=='Fail'for r in rr),partial=sum(r['provisional_assessment']=='Partial check'for r in rr)))
summary=dict(owner_judgments=len(cc),owner_failures=[c['id']for c in cc if c['substantive']],owner_accepted=[c['id']for c in cc if not c['substantive']],owner_by_provider={p:dict(checked=sum(c['provider']==p for c in cc),accepted=sum(c['provider']==p and not c['substantive']for c in cc),wrong=sum(c['provider']==p and c['substantive']for c in cc))for p in ['OpenAI','Fable']},screening_images=60,selected_regions=20,primary_regions=16,sensitivity_regions=4,edition_results=ed,warning='Selected scoped judgments and provisional inspection statuses; not provider-wide accuracy rates. Source sets overlap and must not be summed.')
(O/'summary.json').write_text(json.dumps(summary,indent=2))
# Three earlier image-backed examples remain supplementary, not owner-validated cases.
extra=[c for c in json.loads((P/'review_cases.json').read_text())if(c['edition'],c['page'])in [('Lyon_1603',64),('Seville_1576',215),('Paris_1685',362)]]
for k,c in enumerate(extra,1):
 src=P/c['crop'];dst=O/'evidence'/f'supplement_{k}{src.suffix}';shutil.copyfile(src,dst);c['crop']=str(dst.relative_to(O));srcmd=P/c['output'];dstmd=O/'evidence'/f'supplement_{k}.md';shutil.copyfile(srcmd,dstmd);c['artifact']=str(dstmd.relative_to(O));c['validation']='Assistant image check; not an additional owner judgment';c['id']=f'S{k}'
(O/'supplementary_cases.json').write_text(json.dumps(extra,ensure_ascii=False,indent=2));print(json.dumps(summary,indent=2))

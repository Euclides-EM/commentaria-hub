"""Rebuild exploratory change measurements. Change is not accuracy or benefit."""
from pathlib import Path
import json,re,unicodedata,hashlib
from collections import Counter
import numpy as np
from scipy.stats import spearmanr
from rapidfuzz.distance import Levenshtein
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
O=Path(__file__).resolve().parents[1]
pairs=json.loads((O/'pilot_pairs.json').read_text());probes=json.loads((O/'confidence_probes.json').read_text())
arch={(r['edition'],r['page']):r for r in json.loads((O/'archived_rounds.json').read_text())}
def practical(s):
 s=re.sub(r'[¬\-]\s*\n\s*','',s);s=s.replace('ſ','s').replace('æ','ae').replace('Æ','AE').replace('œ','oe').replace('Œ','OE')
 s=unicodedata.normalize('NFD',s.casefold())
 return ''.join(c for c in s if not unicodedata.combining(c) and (c.isalnum() or c in '+−-=<>⊥△□√∝∞'))
def diplomatic(s):return ''.join(unicodedata.normalize('NFC',re.sub(r'[¬\-]\s*\n\s*','',s)).split())
def mdcore(s):
 s=re.sub(r'<!--[\s\S]*?-->','',s)
 s=re.sub(r'\[(?:Diagram|Figure|Illustration|Ornament)(?::[^\]\n]*)?\]','',s)
 s=re.sub(r'\[Curated heading[^\]\n]*\]','',s)
 s=re.sub(r'\{dropcap:([^|}]+)[^}]*\}',r'\1',s)
 s=re.sub(r'\{printer-error-correction:[^}]*\}','',s)
 s=re.sub(r'\[/?(?:Subhead|Margin|Footnote|Handwritten|Other|Calculation)(?:[^\]\n]*)\]','',s)
 s=re.sub(r'\[Blank page\]','',s)
 s=re.sub(r'^#+\s*','',s,flags=re.M)
 return s.replace('*','')
def dist(a,b,norm=practical):
 a,b=norm(a),norm(b)
 return Levenshtein.distance(a,b)/max(len(a),len(b),1)
def content_disagreement(a,b):
 a,b=practical(a),practical(b);aa=Counter(a[i:i+3] for i in range(max(len(a)-2,0)));bb=Counter(b[i:i+3] for i in range(max(len(b)-2,0)))
 return 1-sum((aa&bb).values())/max(sum(aa.values()),sum(bb.values()),1)
rows=[]
for r in pairs:
 a,b=r['baseline'],r['corrected'];raw=arch.get((r['edition'],r['page']));ar=mdcore(Path(raw['path']).read_text()) if raw else None
 row=dict(Edition=r['edition'],Page=r['page'],Selection=r['selection'],Dataset_ID=r['dataset_id'],Annotation_ID=r['primary_annotation'],Usable_baseline=a['core_chars']>0,OCR_characters=a['core_chars'],Edition_characters=b['core_chars'],OCR_confidence=a['confidence_mean'],Confidence_coverage=a['confidence_coverage'],Confidence_p10=a['confidence_p10'],Low_confidence_char_fraction=a['confidence_fraction_below_095'],Practical_change=dist(a['core_text'],b['core_text']) if a['core_chars'] else None,Diplomatic_change=dist(a['core_text'],b['core_text'],diplomatic) if a['core_chars'] else None,Archived_round_available=bool(raw),OCR_to_archived_change=dist(a['core_text'],ar) if ar else None,Archived_to_edition_change=dist(ar,b['core_text']) if ar else None,Hub_URL=f"https://euclides.huma-num.fr/hub/?datasetId={r['dataset_id']}&annotationId={r['primary_annotation']}&currentPageOrKey={r['page']}&annotationTab=text",Annotation_URL=r['annotation_url'],Edition_URL=r['edition_url'],Image_URL=r['image_url'])
 row['Order_insensitive_trigram_disagreement']=content_disagreement(a['core_text'],b['core_text']) if a['core_chars'] else None
 if r.get('greek_alternative'):
  g=r['greek_alternative'];row['Greek_OCR_confidence']=g.get('confidence_mean');row['Greek_OCR_to_edition_change']=dist(g['core_text'],b['core_text'])
 rows.append(row)
valid=[r for r in rows if r['Usable_baseline']];primary=[r for r in valid if r['Selection']=='probability']
editions=[]
for e in sorted(set(r['Edition'] for r in rows)):
 rs=[r for r in rows if r['Edition']==e];ps=[r for r in rs if r['Selection']=='probability' and r['Usable_baseline']]
 editions.append(dict(Edition=e,Paired_pages=len(rs),Probability_pages=len(ps),Median_practical_change=float(np.median([r['Practical_change'] for r in ps])) if ps else None,Median_confidence=float(np.median([r['OCR_confidence'] for r in ps])) if ps else None,Archived_rounds=sum(r['Archived_round_available'] for r in rs),Year=int(e.split('_')[-1])))
policies=[]
vp=[r for r in probes if r['baseline']['core_chars']>0 and r['baseline']['confidence_mean'] is not None]
for threshold in [.90,.95,.97,.98,.99]:
 er=[]
 for e in sorted(set(r['edition'] for r in vp)):
  rr=[r for r in vp if r['edition']==e];er.append(sum(r['baseline']['confidence_mean']<threshold for r in rr)/len(rr))
 selected=[r for r in primary if r['OCR_confidence']<threshold];large=[r for r in primary if r['Practical_change']>=.1]
 policies.append(dict(Policy=f'Mean confidence < {threshold:.2f}',Threshold=threshold,Scored_probes=len(vp),Selected_probe_pages=sum(r['baseline']['confidence_mean']<threshold for r in vp),Equal_edition_selected_fraction=float(np.mean(er)),Primary_selected=len(selected),Primary_total=len(primary),Large_change_primary_pages=len(large),Large_change_pages_selected=sum(r['OCR_confidence']<threshold for r in large),Measured_benefit_recall=None,Note='Change capture is not benefit recall; confidence is not calibrated.'))
# Correlation on representative pages only, and edition-cluster bootstrap interval.
x=np.array([1-r['OCR_confidence'] for r in primary]);y=np.array([r['Practical_change'] for r in primary]);rho=float(spearmanr(x,y).statistic)
rng=np.random.default_rng(20261114);es=sorted(set(r['Edition'] for r in primary));bs=[]
for _ in range(2000):
 rr=[r for e in rng.choice(es,len(es),replace=True) for r in primary if r['Edition']==e]
 bs.append(float(spearmanr([1-r['OCR_confidence'] for r in rr],[r['Practical_change'] for r in rr]).statistic))
summary=dict(pairs=len(rows),valid_pairs=len(valid),primary_pairs=len(primary),scored_probes=len(vp),archived_pairs=len(arch),correlation_confidence_deficit_vs_change=rho,cluster_bootstrap_95_interval=np.quantile(bs,[.025,.975]).tolist(),large_change_primary=sum(r['Practical_change']>=.1 for r in primary),text_page_sensitivity=dict(primary_pages=sum(r['OCR_characters']>=100 for r in primary),large_change_pages=sum(r['OCR_characters']>=100 and r['Practical_change']>=.1 for r in primary),selected_below_095=sum(r['OCR_characters']>=100 and r['Practical_change']>=.1 and r['OCR_confidence']<.95 for r in primary)),note='All numeric change metrics are disagreement, not OCR error rates, net improvement, or a causal LLM effect.')
(O/'analysis_tables.json').write_text(json.dumps(dict(page_measurements=rows,edition_summary=editions,confidence_policies=policies,reviewed_examples=json.loads((O/'review_cases.json').read_text()),budget_scenarios=json.loads((O/'budget_scenarios.json').read_text())),indent=2));(O/'analysis_summary.json').write_text(json.dumps(summary,indent=2))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'#faf9f6','axes.facecolor':'#faf9f6'})
fig,ax=plt.subplots(figsize=(10,5.5));ee=[r for r in editions if r['Probability_pages']];ee.sort(key=lambda r:r['Median_practical_change'])
for k,e in enumerate(ee):
 vals=[r['Practical_change']*100 for r in primary if r['Edition']==e['Edition']];ax.scatter(vals,[k]*len(vals),color='#2b7b89',alpha=.7,s=45);ax.plot([min(vals),max(vals)],[k,k],color='#a6c5c7',zorder=0);ax.scatter(e['Median_practical_change']*100,k,color='#df7956',marker='D',s=40)
ax.set_yticks(range(len(ee)),[r['Edition'].replace('_',' ') for r in ee]);ax.set_xlabel('Normalized character disagreement (%) — not error reduction');ax.set_title('How much the text changes varies within and between editions',loc='left',weight='bold',pad=15);fig.tight_layout();fig.savefig(O/'figures/edition_change.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,5));
for e in es:
 rr=[r for r in primary if r['Edition']==e];ax.scatter([r['OCR_confidence'] for r in rr],[r['Practical_change']*100 for r in rr],s=48,label=e.replace('_',' '))
ax.set_xlabel('OCR mean confidence (character-weighted from TEI line scores)');ax.set_ylabel('Practical character disagreement (%)');ax.set_title('High confidence does not guarantee small changes',loc='left',weight='bold');ax.legend(bbox_to_anchor=(1.02,1),loc='upper left',fontsize=8,frameon=False);fig.tight_layout();fig.savefig(O/'figures/confidence_change.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,4.5));xx=np.arange(len(policies));ax.bar(xx-.18,[r['Equal_edition_selected_fraction']*100 for r in policies],.36,label='Probe pages selected',color='#2b7b89');ax.bar(xx+.18,[r['Large_change_pages_selected']/max(r['Large_change_primary_pages'],1)*100 for r in policies],.36,label='Large-change primary pages selected',color='#df7956');ax.set_xticks(xx,[f"< {r['Threshold']:.2f}" for r in policies]);ax.set_xlabel('Mean-confidence cutoff');ax.set_ylabel('Percent');ax.set_ylim(0,105);ax.set_title('A cheap cutoff can miss substantial changes',loc='left',weight='bold');ax.legend(frameon=False);fig.tight_layout();fig.savefig(O/'figures/confidence_policies.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,4.5));ar=[r for r in primary if r['Archived_round_available']];ax.scatter([r['OCR_to_archived_change']*100 for r in ar],[r['Archived_to_edition_change']*100 for r in ar],color='#2b7b89',s=55);ax.set_xlabel('OCR → archived first-round output: disagreement (%)');ax.set_ylabel('Archived first-round → current edition (%)');ax.set_title('Archived outputs help separate stages of the workflow',loc='left',weight='bold');fig.tight_layout();fig.savefig(O/'figures/archived_stages.png',dpi=180);plt.close(fig)
print(json.dumps(summary,indent=2));print(json.dumps(policies,indent=2))

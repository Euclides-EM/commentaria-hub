"""Exploratory image-reference window errors; not independent human ground truth or whole-page CER."""
from pathlib import Path
import json,re,unicodedata,math
import numpy as np
from scipy.stats import spearmanr
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
O=Path(__file__).resolve().parents[1]
refs=json.loads((O/'reference_windows/manual_references.json').read_text());excluded=json.loads((O/'reference_windows/exclusions.json').read_text());wins=json.loads((O/'reference_window_manifest.json').read_text());pairs={(r['edition'],r['page']):r for r in json.loads((O/'pilot_pairs.json').read_text())};archive={(r['edition'],r['page']):r for r in json.loads((O/'archived_rounds.json').read_text())}
def norm(s):
 s=re.sub(r'[¬\-]\s*\n\s*','',s)
 s=s.replace('ſ','s').replace('æ','ae').replace('Æ','AE').replace('œ','oe').replace('Œ','OE')
 s=unicodedata.normalize('NFKD',s).replace('⁄','/')
 s=''.join(c for c in s if not unicodedata.combining(c)).casefold()
 return ''.join(c for c in s if not unicodedata.combining(c) and (c.isalnum() or c in '+−-=<>⊥△□√/'))
def mdcore(s):
 s=re.sub(r'\[(Margin|Footnote|Handwritten)\][\s\S]*?\[/\1\]','',s);s=re.sub(r'<!--[\s\S]*?-->','',s);s=re.sub(r'\[(?:Diagram|Figure|Illustration|Ornament)(?::[^\]\n]*)?\]','',s);s=re.sub(r'\[Curated heading[^\]\n]*\]','',s);s=re.sub(r'\{dropcap:([^|}]+)[^}]*\}',r'\1',s);s=re.sub(r'\{printer-error-correction:[^}]*\}','',s);s=re.sub(r'\[/?(?:Subhead|Margin|Footnote|Handwritten|Other|Calculation)(?:[^\]\n]*)\]','',s);s=re.sub(r'\[Blank page\]','',s);s=re.sub(r'^#+\s*','',s,flags=re.M);return s.replace('*','')
def match(query,text):
 # Exact semiglobal Levenshtein: candidate prefix/suffix are free; all query characters count.
 m=len(text);prev=[0]*(m+1);starts=list(range(m+1))
 for i,qi in enumerate(query,1):
  cur=[i]+[0]*m;ss=[0]*(m+1)
  for j,tj in enumerate(text,1):
   diag=prev[j-1]+(qi!=tj);delete=prev[j]+1;insert=cur[j-1]+1
   if diag<=delete and diag<=insert:cur[j]=diag;ss[j]=starts[j-1]
   elif delete<=insert:cur[j]=delete;ss[j]=starts[j]
   else:cur[j]=insert;ss[j]=ss[j-1]
  prev,starts=cur,ss
 best=min(prev);end=min((j for j in range(m+1) if prev[j]==best),key=lambda j:(abs(j-starts[j]-len(query)),j));start=starts[end]
 return dict(errors=best,cer=best/max(len(query),1),start=start,end=end,matched_normalized=text[start:end])
rows=[]
for w in wins:
 key=f"{w['edition']}:{w['page']}";r=pairs[w['edition'],w['page']];ref=refs.get(key)
 row=dict(Edition=w['edition'],Page=w['page'],Selection=w['selection'],Reference=ref,Status='Scored' if ref else 'Excluded',Exclusion_reason=excluded.get(key,''),Page_confidence=w.get('page_confidence'),Window_confidence=w.get('window_confidence'),Crop=w.get('crop'),Reference_source='Assistant transcription of scan crop; unblinded; not expert-validated')
 if ref:
  q=norm(ref);row['Reference_characters']=len(q);row['Reference_normalized']=q
  bodytext=lambda a:'\n'.join(l['text'] for l in a['lines'] if l['core'] and l['type'] not in ['margin','footnote','handwritten'])
  for label,txt in [('OCR',bodytext(r['baseline'])),('Edition',bodytext(r['corrected']))]:
   mm=match(q,norm(txt));row.update({label+'_'+k:v for k,v in mm.items()})
  block_ids={lid.rsplit('_',1)[0] for lid in w.get('line_ids',[])}
  block_text='\n'.join(l['text'] for l in r['baseline']['lines'] if l['core'] and l['id'].rsplit('_',1)[0] in block_ids)
  mm=match(q,norm(block_text));row.update({'OCR_block_'+k:v for k,v in mm.items()})
  a=archive.get((w['edition'],w['page']))
  if a:
   mm=match(q,norm(mdcore(Path(a['path']).read_text())));row.update({'Archived_'+k:v for k,v in mm.items()})
  if r.get('greek_alternative'):
   mm=match(q,norm(r['greek_alternative']['core_text']));row.update({'Greek_OCR_'+k:v for k,v in mm.items()})
  row['Errors_reduced']=row['OCR_errors']-row['Edition_errors'];row['CER_reduction']=row['OCR_cer']-row['Edition_cer'];row['Local_result']='Fewer errors' if row['Errors_reduced']>0 else ('More errors' if row['Errors_reduced']<0 else 'Same error count');row['Substantial_local_gain']=row['Errors_reduced']>=5 and row['CER_reduction']>=.05
  row['Recognition_errors_reduced']=row['OCR_block_errors']-row['Edition_errors'];row['Recognition_CER_reduction']=row['OCR_block_cer']-row['Edition_cer'];row['Recognition_substantial_local_gain']=row['Recognition_errors_reduced']>=5 and row['Recognition_CER_reduction']>=.05
  print(key,'N',len(q),'OCR',row['OCR_errors'],'ED',row['Edition_errors'],'RAW',row.get('Archived_errors'),flush=True)
 rows.append(row)
sc=[r for r in rows if r['Status']=='Scored'];primary=[r for r in sc if r['Selection']=='probability'];editions=[]
for e in sorted(set(r['Edition'] for r in rows)):
 rr=[r for r in primary if r['Edition']==e];allr=[r for r in sc if r['Edition']==e];n=sum(r['Reference_characters'] for r in rr)
 editions.append(dict(Edition=e,Primary_windows=len(rr),All_scored_windows=len(allr),Primary_reference_characters=n,OCR_window_CER=sum(r['OCR_errors'] for r in rr)/n if n else None,OCR_block_window_CER=sum(r['OCR_block_errors'] for r in rr)/n if n else None,Edition_window_CER=sum(r['Edition_errors'] for r in rr)/n if n else None,Primary_windows_fewer_errors=sum(r['Errors_reduced']>0 for r in rr),Primary_windows_more_errors=sum(r['Errors_reduced']<0 for r in rr)))
pol=[]
for threshold in [.90,.95,.97,.98,.99]:
 for selection,rr in [('Probability windows',primary),('All scored windows (biased controls)',sc)]:
  gain=[r for r in rr if r['Substantial_local_gain']];pol.append(dict(Policy=f'Mean confidence < {threshold:.2f}',Baseline_basis='Serialized TEI',Evaluation_set=selection,Scored_windows=len(rr),Selected_windows=sum(r['Page_confidence']<threshold for r in rr),Substantial_local_gains=len(gain),Gains_selected=sum(r['Page_confidence']<threshold for r in gain),Note='Window-based assistant reference; does not estimate whole-page material benefit recall.'))
for threshold in [.90,.95,.97,.98,.99]:
 for selection,rr in [('Probability windows',primary),('All scored windows (biased controls)',sc)]:
  gs=[r for r in rr if r['Recognition_substantial_local_gain']]
  pol.append(dict(Policy=f'Mean confidence < {threshold:.2f}',Baseline_basis='Grouped OCR',Evaluation_set=selection,Scored_windows=len(rr),Selected_windows=sum(r['Page_confidence']<threshold for r in rr),Substantial_local_gains=len(gs),Gains_selected=sum(r['Page_confidence']<threshold for r in gs),Note='Recognition gain after granting local OCR block grouping; assistant reference, not whole-page benefit recall.'))
def stats(rr):
 n=sum(r['Reference_characters'] for r in rr);return dict(windows=len(rr),reference_characters=n,OCR_errors=sum(r['OCR_errors'] for r in rr),Edition_errors=sum(r['Edition_errors'] for r in rr),OCR_CER=sum(r['OCR_errors'] for r in rr)/n,OCR_block_CER=sum(r['OCR_block_errors'] for r in rr)/n,recognition_gain_windows=sum(r['Recognition_substantial_local_gain'] for r in rr),block_fewer_error_windows=sum(r['Recognition_errors_reduced']>0 for r in rr),block_equal_error_windows=sum(r['Recognition_errors_reduced']==0 for r in rr),Edition_CER=sum(r['Edition_errors'] for r in rr)/n,fewer_error_windows=sum(r['Errors_reduced']>0 for r in rr),equal_error_windows=sum(r['Errors_reduced']==0 for r in rr),more_error_windows=sum(r['Errors_reduced']<0 for r in rr),substantial_local_gains=sum(r['Substantial_local_gain'] for r in rr))
raw_primary=[r for r in primary if 'Archived_errors' in r]
raw_n=sum(r['Reference_characters'] for r in raw_primary)
summary=dict(raw_probability_subset=dict(windows=len(raw_primary),reference_characters=raw_n,OCR_CER=sum(r['OCR_errors'] for r in raw_primary)/raw_n,OCR_block_CER=sum(r['OCR_block_errors'] for r in raw_primary)/raw_n,Archived_CER=sum(r['Archived_errors'] for r in raw_primary)/raw_n),non_Oxford_probability=stats([r for r in primary if r['Edition']!='Oxford_1703']),all=stats(sc),probability=stats(primary),exclusions=len(rows)-len(sc),primary_exclusions=48-len(primary),reference_status='Unblinded assistant-produced references; exploratory regional estimate. No independent expert ground truth. Exclusions are concentrated in difficult notation and early type.',confidence_vs_initial_window_error=float(spearmanr([1-r['Page_confidence'] for r in primary],[r['OCR_cer'] for r in primary]).statistic),confidence_vs_recognition_gain=float(spearmanr([1-r['Page_confidence'] for r in primary],[r['Recognition_CER_reduction'] for r in primary]).statistic),confidence_vs_window_gain=float(spearmanr([1-r['Page_confidence'] for r in primary],[r['CER_reduction'] for r in primary]).statistic))
probes=json.loads((O/'confidence_probes.json').read_text())
for fraction in [.25,.5]:
 for forced in [[],['Oxford_1703','Strasbourg_1566'],['Oxford_1703','Strasbourg_1566','Lyon_1603']]:
  def selected(r):
   cs=[p['baseline']['confidence_mean'] for p in probes if p['edition']==r['Edition'] and p['baseline'].get('confidence_mean') is not None and p['baseline']['core_chars']>=100]
   rank=sum(c<r['Page_confidence'] for c in cs)/len(cs)
   return r['Edition'] in forced or rank<fraction
  gs=[r for r in primary if r['Recognition_substantial_local_gain']]
  pol.append(dict(Policy=f'Within-edition bottom {fraction:.0%}'+(' + priority editions' if forced else ''),Baseline_basis='Grouped OCR',Evaluation_set='Probability windows; post-hoc candidate',Scored_windows=len(primary),Selected_windows=sum(selected(r) for r in primary),Substantial_local_gains=len(gs),Gains_selected=sum(selected(r) for r in gs),Forced_editions=forced,Note='Post-hoc rule developed on the same pilot; optimistic in-sample comparison, not validated savings.'))
(O/'reference_window_scores.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));(O/'reference_window_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2));(O/'reference_window_tables.json').write_text(json.dumps(dict(reference_window_scores=rows,reference_edition_summary=editions,reference_confidence_policies=pol),ensure_ascii=False,indent=2))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'#faf9f6','axes.facecolor':'#faf9f6'})
ee=[r for r in editions if r['Primary_windows']];ee.sort(key=lambda r:r['OCR_window_CER'],reverse=True);fig,ax=plt.subplots(figsize=(10,5.3));yy=np.arange(len(ee));ax.barh(yy-.24,[r['OCR_window_CER']*100 for r in ee],.24,label='OCR annotation',color='#df7956');ax.barh(yy,[r['OCR_block_window_CER']*100 for r in ee],.24,label='OCR within its selected block',color='#b8c8c3');ax.barh(yy+.24,[r['Edition_window_CER']*100 for r in ee],.24,label='Current edition',color='#2b7b89');ax.set_yticks(yy,[r['Edition'].replace('_',' ')+f" (n={r['Primary_windows']})" for r in ee]);ax.invert_yaxis();ax.set_xlabel('Character errors / reference characters (%) in scored image windows');ax.set_title('Image checks: text disagreement is not the same as error',loc='left',weight='bold');ax.legend(frameon=False);fig.tight_layout();fig.savefig(O/'figures/reference_window_errors.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,4.5));rr=[r for r in pol if r['Evaluation_set']=='Probability windows' and r['Baseline_basis']=='Grouped OCR'];xx=np.arange(len(rr));ax.bar(xx-.18,[r['Selected_windows']/r['Scored_windows']*100 for r in rr],.36,label='Scored windows selected',color='#2b7b89');ax.bar(xx+.18,[r['Gains_selected']/max(r['Substantial_local_gains'],1)*100 for r in rr],.36,label='Substantial recognition gains selected',color='#df7956');ax.set_xticks(xx,[r['Policy'].split('< ')[1] for r in rr]);ax.set_xlabel('Page mean confidence cutoff (<)');ax.set_ylabel('Percent');ax.set_ylim(0,105);ax.set_title('Confidence alone misses gains in image-checked passages',loc='left',weight='bold');ax.legend(frameon=False);fig.tight_layout();fig.savefig(O/'figures/reference_confidence_capture.png',dpi=180);plt.close(fig)
print(json.dumps(summary,indent=2))

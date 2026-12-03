from pathlib import Path
import json,collections,subprocess,re
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
O=Path(__file__).resolve().parents[1];rs=json.loads((O/'window_scores.json').read_text());ven=json.loads((O/'venice_anchor_scores.json').read_text());inv=json.loads((O/'output_inventory.json').read_text());primary=[r for r in rs if r['selection']not in ['high_confidence_control','low_confidence_challenge']]
def summarize(rr):
 return dict(windows=len(rr),pages=len(set((r['edition'],r['page'])for r in rr)),editions=len(set(r['edition']for r in rr)),characters=sum(r['characters']for r in rr),edits=sum(r['score']['errors']for r in rr))
summary=dict(date='2026-11-16',collection_started='2026-11-15',all=summarize(rs),primary=summarize(primary),providers={p:{'raw_primary':summarize([r for r in primary if r['provider']==p and r['tier']=='raw']),'extended_primary':summarize([r for r in primary if r['provider']==p]),'including_controls':summarize([r for r in rs if r['provider']==p])}for p in ['Fable','OpenAI']},venice=dict(anchors=len(ven),earlier_edits=sum(r['OpenAI_directory']['errors']for r in ven),later_edits=sum(r['Fable_page']['errors']for r in ven),reference_characters=sum(len(re.sub(r'\W','',r['reference']))for r in ven)),snapshots=len(inv),recovered_page_artifacts=sum(i['pages']for i in inv),caution='Short unblinded image references, observational cohorts, not whole-page CER or causal provider estimate.')
editions=[]
for e in sorted(set(r['edition']for r in primary)):
 rr=[r for r in primary if r['edition']==e];editions.append(dict(edition=e,provider=rr[0]['provider'],tier=rr[0]['tier'],languages=', '.join(sorted(set(r['language']for r in rr))),**summarize(rr)))
(O/'analysis_summary.json').write_text(json.dumps(summary,indent=2));(O/'edition_results.json').write_text(json.dumps(editions,indent=2));print(json.dumps(summary,indent=2))
# Freeze meaningful import/status joins for mixed editions. A single import containing both providers does not identify page ranges.
imports={'Antwerp_1654':'1a64c609e','Basel_1562':'c77825b95','Glasgow_1756':'8ea54178f','London_1570':'e22fd8d3a','Lyon_1672':'8975989f1','Oxford_1703':'7af0adc0c','Paris_1814_vol2':'6488048ab','Paris_1814_vol3':'d68311b4e','Pesaro_1572':'0c4bb29da','Strasbourg_1566':'0b56df1b3','The_Hague_1758':'17f63a653','Paris_1566':'17f63a653','Rome_1574_vol1':'d21b732fd'}
audit=[]
for e,c in imports.items():
 out=subprocess.check_output(['git','show',c+':docs/TRANSCRIPTION_STATUS.md'],text=True);key=e if'vol'not in e else e.replace('_vol','_vol');sections=re.split(r'(?=^## )',out,flags=re.M);matches=[s for s in sections if e in s.split('\n')[0]or(e.startswith('Paris_1814')and'Paris_1814'in s.split('\n')[0])or(e=='Rome_1574_vol1'and'Rome_1574'in s.split('\n')[0])];folder=O/'inputs/mixed_import_status';folder.mkdir(exist_ok=True);(folder/(e+'.md')).write_text('\n\n'.join(matches));files=subprocess.check_output(['git','ls-tree','-r','--name-only',c,'--',f"ocrflow/store/data/transcriptions/{'Rome_1574'if e=='Rome_1574_vol1'else e}"],text=True).splitlines();n=sum(x.endswith('/original.md')for x in files)
 audit.append(dict(edition=e,import_commit=c,original_files_at_import=n,status_excerpt=str((folder/(e+'.md')).relative_to(O)),mapping_status='Unresolved: no explicit per-page provider mapping in examined public rules or import/status evidence; aggregated counts cannot allocate individual pages'))
(O/'mixed_attribution_audit.json').write_text(json.dumps(audit,indent=2))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'#faf9f6','axes.facecolor':'#faf9f6'})
colors={'Fable':'#c36949','OpenAI':'#287987'}
fig,ax=plt.subplots(figsize=(10,4.9));yy=np.arange(len(editions));ax.barh(yy,[r['characters']for r in editions],color=[colors[r['provider']]for r in editions]);ax.set_yticks(yy,[r['edition'].replace('_',' ')+' · '+r['provider']for r in editions]);ax.invert_yaxis();ax.set_xlim(0,810);ax.set_xlabel('Normalized reference characters checked (central prose excerpts)');ax.set_title('Coverage is small and uneven across providers',loc='left',weight='bold')
for y,r in zip(yy,editions):ax.text(r['characters']+10,y,f"{r['windows']} excerpts; {r['edits']} edit"+('s'if r['edits']!=1 else''),va='center',fontsize=9)
fig.tight_layout();fig.savefig(O/'figures/coverage.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(10,4.5))
langs={'Latin':'o','French':'s','Spanish':'D','Greek':'^'}
for r in rs:
 y=['Fable','OpenAI'].index(r['provider']);year=int(re.search(r'\d{4}',r['edition'])[0]);dx={'Latin':-2,'French':2,'Spanish':0,'Greek':-4}[r['language']];ax.scatter(year+dx,y+(list(langs).index(r['language'])-1.5)*.07,s=115,marker=langs[r['language']],color=colors[r['provider']],alpha=.6)
for e in editions:
 year=int(re.search(r'\d{4}',e['edition'])[0]);y=['Fable','OpenAI'].index(e['provider']);ax.annotate(e['edition'].replace('_',' '),(year,y),xytext=((-35,-36)if e['edition']=='Paris_1794'else(20,-52)if e['edition']=='Paris_1814_vol1'else(0,23 if y==0 else -36)),textcoords='offset points',ha='center',fontsize=8)
ax.set_yticks([0,1],['Fable','OpenAI']);ax.set_ylim(-.5,1.5);ax.set_xlabel('Publication year');ax.set_title('Provider, language and edition are confounded',loc='left',weight='bold')
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([0],[0],marker=m,color='none',markerfacecolor='#65737a',label=l)for l,m in langs.items()],ncol=4,loc='upper left',frameon=False);fig.tight_layout();fig.savefig(O/'figures/cohort_map.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(10,4.7));y=np.arange(len(ven));ax.barh(y-.16,[r['OpenAI_directory']['errors']for r in ven],.3,label='Earlier OpenAI directory output',color=colors['OpenAI']);ax.scatter([0]*len(ven),y+.16,s=65,label='Later Fable page-by-page output',color=colors['Fable'],zorder=3);ax.set_yticks(y,[f"Scan {r['page']}: "+r['issue'].split(';')[0]for r in ven]);ax.invert_yaxis();ax.set_xlim(-.25,7);ax.set_xticks(range(7));ax.set_xlabel('Normalized edits in selected readable anchors; post-hoc examples');ax.set_title('Venice: the later workflow repairs all six selected anchors',loc='left',weight='bold');ax.legend(frameon=False,loc='lower right');fig.tight_layout();fig.savefig(O/'figures/venice_anchors.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,4.5));w=np.linspace(15,80,200);premium=.380856-.125434;ax.plot(w,3600*premium/w,lw=3,color=colors['Fable']);ax.scatter([20,30,50],[3600*premium/x for x in [20,30,50]],color=colors['Fable']);ax.set_xlabel('Assumed reviewer cost ($/hour)');ax.set_ylabel('Review time saved per scan image (seconds)');ax.set_title('A quality premium must save meaningful review work',loc='left',weight='bold');ax.text(40,45,'Illustration: $0.255 extra machine cost / image\nHistorical typical planning costs, not a paired price quote',fontsize=10);ax.set_ylim(0,65);fig.tight_layout();fig.savefig(O/'figures/break_even.png',dpi=180);plt.close(fig)

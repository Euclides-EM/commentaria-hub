from pathlib import Path
import json,collections
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
O=Path(__file__).resolve().parent;R=json.loads((O/'challenge_assessments.json').read_text());C=json.loads((O/'calibration_cards.json').read_text());out={}
for e in dict.fromkeys(r['edition']for r in R):
 rr=[r for r in R if r['edition']==e];out[e]=dict(provider=rr[0]['provider'],cohort=rr[0]['cohort'],regions=len(rr),statuses=dict(collections.Counter(r['provisional_assessment']for r in rr)))
summary=dict(date='2026-11-16',screened_images=60,image_selected_regions=len(R),primary_regions=sum(r['cohort'].startswith('Primary')for r in R),sensitivity_regions=sum(not r['cohort'].startswith('Primary')for r in R),editions=out,human_validated_cards=len(C),human_confirmed_material_failures=[c['id']for c in C if c.get('substantive')],human_accepted_cards=[c['id']for c in C if not c.get('substantive')],warning='Cards are scoped and deliberately selected; statuses describe checked features only. No provider-wide accuracy rate or causal superiority estimate is established.')
(O/'challenge_summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'#faf9f6','axes.facecolor':'#faf9f6'})
statuses=['Scoped pass','Partial check','Fail'];colors=['#3b8275','#b5c4c0','#cb7254'];fig,ax=plt.subplots(figsize=(10,4.2));ys=np.arange(len(out));left=np.zeros(len(out))
for s,c in zip(statuses,colors):
 vals=[v['statuses'].get(s,0)for v in out.values()];ax.barh(ys,vals,left=left,label={'Scoped pass':'No material error found in checked features','Partial check':'Unresolved / partial inspection','Fail':'Material failure confirmed'}[s],color=c)
 for y,v,l in zip(ys,vals,left):
  if v:ax.text(l+v/2,y,str(v),ha='center',va='center',color='white'if s!='Partial check'else'#243746',weight='bold')
 left+=vals
ax.set_yticks(ys,[e.replace('_',' ')+' · '+v['provider']+(' *'if not v['cohort'].startswith('Primary')else'')for e,v in out.items()]);ax.invert_yaxis();ax.set_xticks(range(5));ax.set_xlabel('Image-selected regions; four per edition. * Historical execution settings unknown.');ax.set_title('Scoped image checks: mathematical and layout challenges',loc='left',weight='bold');ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,-.21),fontsize=9);fig.tight_layout();fig.savefig(O/'inspection_status.png',dpi=180,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(10,4.3));labels=['A · altered prime','B · table grouping','C · radical terms','D · segment notation','E · missing working','F · segment in ratio','G · historical signs'];ys=np.arange(len(C));cc=['#cb7254'if c['substantive']else'#3b8275'for c in C];ax.scatter([0]*len(C),ys,s=160,c=cc);ax.set_yticks(ys,labels);ax.invert_yaxis();ax.set_xticks([]);ax.set_xlim(-.15,2.3)
for y,c in zip(ys,C):ax.text(.13,y,c['provider']+' · '+('Wrong'if c['substantive']else'Accepted'),va='center')
ax.set_title('Seven owner-validated judgments, each against its own scan',loc='left',weight='bold');ax.spines[['left','bottom']].set_visible(False);fig.tight_layout();fig.savefig(O/'human_judgments.png',dpi=180);plt.close(fig)

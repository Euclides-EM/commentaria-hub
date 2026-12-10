from pathlib import Path
import json,numpy as np
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
O=Path(__file__).resolve().parent;S=json.loads((O/'summary.json').read_text());C=json.loads((O/'owner_judgments.json').read_text());(O/'figures').mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'#faf9f6','axes.facecolor':'#faf9f6'})
rows=S['edition_results'];y=np.arange(len(rows));left=np.zeros(len(rows));fig,ax=plt.subplots(figsize=(10,4.8))
for key,label,color in [('no_material_error_found','No material error found in checked features','#3c8276'),('confirmed_failure','Owner-confirmed material failure','#ca7151'),('partial','Partial / unresolved','#b8c8c1')]:
 vals=[r[key]for r in rows];ax.barh(y,vals,left=left,color=color,label=label)
 for yy,v,l in zip(y,vals,left):
  if v:ax.text(l+v/2,yy,str(v),ha='center',va='center',color='white'if key!='partial'else'#243846',weight='bold')
 left+=vals
ax.set_yticks(y,[r['edition'].replace('_',' ')+' · '+r['provider']+(' *'if not r['cohort'].startswith('Primary')else'')for r in rows]);ax.invert_yaxis();ax.set_xticks(range(5));ax.set_xlabel('Selected regions, four per edition. * Historical execution settings unknown.');ax.set_title('Updated inspection results after all ten owner judgments',loc='left',weight='bold');ax.legend(frameon=False,bbox_to_anchor=(.5,-.2),loc='upper center',fontsize=9);fig.tight_layout();fig.savefig(O/'figures/updated_regions.png',dpi=180,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(10,5.8));y=np.arange(len(C));ax.scatter([0]*len(C),y,s=140,c=['#ca7151'if c['substantive']else'#3c8276'for c in C]);ax.set_yticks(y,[c['id']+' · '+c['category']for c in C]);ax.invert_yaxis();ax.set_xlim(-.1,2.2);ax.set_xticks([])
for yy,c in zip(y,C):ax.text(.1,yy,c['provider']+' · '+('Wrong'if c['substantive']else'Accepted'),va='center')
ax.set_title('Ten selected judgments against each edition’s own scan',loc='left',weight='bold');ax.spines[['left','bottom']].set_visible(False);fig.tight_layout();fig.savefig(O/'figures/owner_judgments.png',dpi=180);plt.close(fig)

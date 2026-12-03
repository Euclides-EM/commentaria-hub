import os
os.environ['MPLCONFIGDIR']='/tmp/elements-matplotlib'
import pathlib,json,csv,re,math,collections,html,base64
import numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import spearmanr
from sklearn.linear_model import Ridge
from sklearn.model_selection import LeaveOneGroupOut
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
OUT=pathlib.Path(__file__).resolve().parents[1];ROOT=OUT.parents[1];FIG=OUT/'figures';FIG.mkdir(exist_ok=True)
RNG=np.random.default_rng(20261114)
cost=pd.read_csv(OUT/'inputs/llm-curation-costs.csv')
raw=json.load(open(OUT/'inputs/usage_snapshot.json'));usage={r['edition']:r['usage'] for r in raw['audit']}
quality=json.load(open(OUT/'scan_quality_measurements.json'));qm={r['edition']:r for r in quality['editions']}
# Visual rubric: legibility, contrast, background cleanliness, text completeness, each 1-5.
# Assessed from all three sampled crops and page thumbnails before fitting costs.
visual={
'Antwerp_1654':([3,4,3,4],'Uneven sharpness; one sampled page nearly blank.'),
'Basel_1537':([4,4,3,5],'Readable dense type; toned paper and slight show-through.'),
'Basel_1562':([3,3,3,5],'Small blackletter; show-through and uneven impression.'),
'Glasgow_1756':([4,4,4,5],'Readable print; light show-through.'),
'Kiel_and_Leipzig_1699':([2,3,2,4],'Strong show-through, variable inking, dense blackletter.'),
'London_1570':([4,4,4,5],'Readable print; one sampled page blank.'),
'Lyon_1557':([4,4,4,5],'Clear print, light background noise.'),
'Lyon_1603':([4,4,4,5],'Clear text with scanner border.'),
'Lyon_1672':([4,4,4,5],'Clear large type; slight edge shadows.'),
'Nuremberg_1821':([4,5,5,5],'Clean high-contrast blackletter.'),
'Oxford_1703':([3,4,3,5],'Dense small Greek/Latin print in two columns; show-through.'),
'Paris_1566':([4,4,4,5],'Readable small print; light show-through.'),
'Paris_1615':([4,4,4,5],'Readable type; some show-through and ink spread.'),
'Paris_1634':([3,4,4,5],'Small print in a large scan canvas; scanner border.'),
'Paris_1639':([3,3,3,5],'Toned background and mild blur.'),
'Paris_1667':([3,3,4,5],'Pale small print; generally clean background.'),
'Paris_1685':([4,4,3,5],'Readable print with variable show-through.'),
'Paris_1794':([4,5,4,5],'Crisp high-contrast type.'),
'Paris_1814_vol1':([3,3,3,5],'Pale small bilingual/trilingual type; some show-through.'),
'Paris_1814_vol2':([4,4,3,5],'Readable print with variable density and show-through.'),
'Paris_1814_vol3':([3,3,3,5],'Pale small print and show-through on sampled pages.'),
'Pesaro_1572':([4,4,4,5],'Readable dense print; light shadows and ink spread.'),
'Rome_1574_vol1':([3,5,4,5],'High contrast, but coarse pixelated print at preview scale.'),
'Seville_1576':([3,4,3,5],'Readable type with show-through and uneven background.'),
'Strasbourg_1564':([3,3,2,5],'Toned paper, uneven lighting, small Greek/Latin type.'),
'Strasbourg_1566':([4,4,4,5],'Readable print with moderate show-through.'),
'The_Hague_1758':([3,3,3,5],'Pale type and show-through; scanner border.'),
'Venice_1482':([3,4,3,5],'Two-page spreads, dense early type, margins and decoration.')}
for name,(scores,note) in visual.items():
 qm[name].update(dict(zip(['legibility_1_5','contrast_1_5','background_1_5','completeness_1_5'],scores)))
 qm[name]['visual_score']=float(np.dot(np.array(scores)-1,[.4,.2,.2,.2])/4*100)
 qm[name]['visual_note']=note;qm[name]['pages_per_scan']=2 if name=='Venice_1482' else 1
records=[];exclusions=[]
for _,r in cost.iterrows():
 name=r.Edition
 for provider,p in [('OpenAI','o'),('Fable','f')]:
  amount=r[f'{provider} Estimated cost'];pages=r[f'{provider} pages count'];reason=''
  if pd.isna(amount):reason='No recorded cost'
  elif pd.isna(pages) or pages<=0:reason='Unique provider page count unresolved'
  elif name=='Rome_1574_vol1' and p=='f':reason='Tiny cost fragment cannot be paired with 734 pages'
  elif name=='Lyon_1557' and p=='f':reason='Partial log has a conflicting output-path edition; excluded'
  if reason:exclusions.append({'edition':name,'provider':provider,'reason':reason});continue
  u=usage[name][p];langs=str(r.Language).split(', ')
  rec={'edition':name,'group':re.sub(r'_vol\d+$','',name),'provider':provider,'cost_usd':float(amount),'processed_pages':float(pages),'cost_per_processed_page':float(amount/pages),'facsimile_pages':int(r['Facsimile pages']),'year':int(r['Publication year']),'language':r.Language,'language_group':'Multilingual' if len(langs)>1 else langs[0].title(),'greek':float('GREEK' in langs),'multilingual':float(len(langs)>1),'year_centred':(int(r['Publication year'])-1650)/100,'denominator_status':r[f'{provider} Count status'],'mode':'page_by_page_assumed','partial_log':name=='Paris_1794',**qm[name]}
  for k in ['input','cached','output','requests']:rec[k]=u.get(k,np.nan)
  rec['output_tokens_per_page']=rec['output']/pages
  rec['cache_hit_fraction']=rec['cached']/rec['input'] if p=='o' and rec['input']>0 else np.nan
  if p=='o':rec.update(uncached_input_cost=(rec['input']-rec['cached'])*4/1e6,cached_input_cost=rec['cached']*.4/1e6,output_cost=rec['output']*20/1e6)
  records.append(rec)
df=pd.DataFrame(records)
# Raw parser did not preserve shell-token metrics; supply the Paris_1667 summary explicitly.
mask=(df.edition=='Paris_1667')&(df.provider=='Fable');df.loc[mask,['input','cached','output','output_tokens_per_page']]=[796,3701775,296854,296854/388]
df['log_rate']=np.log(df.cost_per_processed_page);df['provider_fable']=(df.provider=='Fable').astype(float)
langs=['LATIN','FRENCH','GERMAN','GREEK','ENGLISH','SPANISH']
for lang in langs:df['lang_'+lang]=df.language.str.contains(lang).astype(float)
feature_sets={'Provider only':['provider_fable'],'+ publication year':['provider_fable','year_centred'],'+ language':['provider_fable']+['lang_'+l for l in langs],'+ visual scan quality':['provider_fable','visual_score'],'+ automated clarity':['provider_fable','clarity_score'],'+ ink density':['provider_fable','ink_fraction'],'Year + language + quality':['provider_fable','year_centred','visual_score']+['lang_'+l for l in langs]}
def evaluate(data,features):
 X=data[features].to_numpy();y=data.log_rate.to_numpy();groups=data.group.to_numpy();pred=np.zeros(len(data))
 for train,test in LeaveOneGroupOut().split(X,y,groups):
  if features==['provider_fable']:
   for i in test:pred[i]=np.median(y[train][data.provider.iloc[train].to_numpy()==data.provider.iloc[i]])
  else:
   model=make_pipeline(StandardScaler(),Ridge(alpha=5));model.fit(X[train],y[train]);pred[test]=model.predict(X[test])
 return pred
cv=[];predictions={}
for label,features in feature_sets.items():
 pred=evaluate(df,features);predictions[label]=pred;errs=np.abs(df.log_rate.to_numpy()-pred)
 grouped=pd.DataFrame({'group':df.group,'err':errs}).groupby('group').err.mean()
 cv.append({'model':label,'group_mean_absolute_log_error':float(grouped.mean()),'typical_error_factor':float(np.exp(grouped.mean())),'log_rmse':float(np.sqrt(np.mean((df.log_rate-pred)**2)))})
baseerr=np.abs(df.log_rate-predictions['Provider only']);cv_improvements=[]
for label,pred in predictions.items():
 if label=='Provider only':continue
 delta=pd.DataFrame({'group':df.group,'d':baseerr-np.abs(df.log_rate-pred)}).groupby('group').d.mean().to_numpy()
 boot=np.mean(RNG.choice(delta,(4000,len(delta))),axis=1)
 cv_improvements.append({'model':label,'improvement':float(np.mean(delta)),'ci_low':float(np.quantile(boot,.025)),'ci_high':float(np.quantile(boot,.975))})
rates=[];correlations=[]
for provider,g in df.groupby('provider',sort=True):
 y=g.log_rate.to_numpy();med=float(np.exp(np.median(y)))
 errors=np.abs(y-predictions['Provider only'][g.index]);k=min(len(errors)-1,math.ceil(.8*(len(errors)+1))-1);q=float(np.sort(errors)[k]);low=med*np.exp(-q);high=med*np.exp(q)
 clusters=[v.log_rate.to_numpy() for _,v in g.groupby('group')]
 boots=np.array([np.exp(np.median(np.concatenate([clusters[i] for i in RNG.integers(0,len(clusters),len(clusters))]))) for _ in range(4000)])
 rates.append({'provider':provider,'n':len(g),'edition_groups':g.group.nunique(),'median_rate':med,'planning_low':float(low),'planning_high':float(high),'median_ci_low':float(np.quantile(boots,.025)),'median_ci_high':float(np.quantile(boots,.975)),'empirical_p10':float(np.quantile(g.cost_per_processed_page,.1)),'empirical_p90':float(np.quantile(g.cost_per_processed_page,.9)),'min':float(g.cost_per_processed_page.min()),'max':float(g.cost_per_processed_page.max()),'error_band_log_quantile':q})
 for feature in ['year','visual_score','clarity_score','ink_fraction','output_tokens_per_page']:
  valid=g[[feature,'cost_per_processed_page']].dropna();rho,p=spearmanr(valid[feature],valid.cost_per_processed_page)
  correlations.append({'provider':provider,'factor':feature,'n':len(valid),'spearman_rho':float(rho),'p_unadjusted_exploratory':float(p)})
sens=[]
for label,subset in [('Primary',df),('Without Venice_1482',df[df.edition!='Venice_1482']),('Reconciled or explicit page counts only',df[df['denominator_status'].eq('Reported')|df['edition'].isin(['Basel_1562','Lyon_1603','Paris_1685','Paris_1814_vol2','Seville_1576','Strasbourg_1564','Strasbourg_1566','The_Hague_1758','Venice_1482'])]),('Exclude partial Paris_1794 log',df[df.edition!='Paris_1794'])]:
 for provider,g in subset.groupby('provider'):sens.append({'scenario':label,'provider':provider,'n':len(g),'median_rate':float(np.median(g.cost_per_processed_page))})
paired=df.pivot_table(index='edition',columns='provider',values='cost_per_processed_page').dropna();paired['ratio_Fable_to_OpenAI']=paired.Fable/paired.OpenAI
models=pd.DataFrame(cv);corr=pd.DataFrame(correlations)
summary={'n_observations':len(df),'n_editions':df.edition.nunique(),'n_groups':df.group.nunique(),'rates':rates,'cross_validation':cv,'cv_improvement_bootstrap':cv_improvements,'correlations':correlations,'sensitivity':sens,'exclusions':exclusions,'paired_n':len(paired),'paired_median_ratio':float(paired.ratio_Fable_to_OpenAI.median()),'max_year':int(df.year.max()),'min_year':int(df.year.min())}
(OUT/'analysis_summary.json').write_text(json.dumps(summary,indent=2))
# CSVs are written later through the spreadsheet authoring tool. These are JSON intermediates.
json_records=lambda x:json.loads(x.to_json(orient='records'))
tables={'observations':json_records(df),'scan_quality':list(qm.values()),'model_comparison':cv,'correlations':correlations,'sensitivity':sens,'paired':json_records(paired.reset_index()),'exclusions':exclusions}
combined=pd.read_csv(OUT/'inputs/editions-and-llm-costs.csv',encoding='utf-8-sig')
forecasts=[]
for _,r in combined.iterrows():
 # A separately logged volume uses its known volume scan count; parent rows use complete catalogue totals.
 pages=r['Cost analysis facsimile pages'] if r['Row scope']=='Volume' else r['Facsimile pages']
 if pd.isna(pages) and r['Row scope']=='Edition':pages=r['Cost analysis facsimile pages']
 year_match=re.search(r'\d{4}',str(r['Publication year']));year_value=int(year_match[0]) if year_match else None
 result={'Edition':r.Edition,'Parent edition':r['Parent edition'] if pd.notna(r['Parent edition']) else '', 'Scope':r['Row scope'],'Publication year':r['Publication year'],'Language':r.Language if pd.notna(r.Language) else '', 'Planning pages':None if pd.isna(pages) else int(pages),'Page count source':'Cost-analysis scan' if (r['Row scope']=='Volume' or pd.isna(r['Facsimile pages'])) and pd.notna(pages) else 'Catalogue complete facsimile' if pd.notna(pages) else 'Unknown; use per-100-page ranges','Budget unit':'One correction pass, USD','Training scope warning':'Outside observed years; unvalidated extrapolation' if year_value and (year_value<df.year.min() or year_value>df.year.max()) else ''}
 for rate in rates:
  p=rate['provider'];result.update({f'{p} low per 100 pages':round(rate['planning_low']*100,2),f'{p} typical per 100 pages':round(rate['median_rate']*100,2),f'{p} high per 100 pages':round(rate['planning_high']*100,2),f'{p} edition low':round(pages*rate['planning_low'],2) if pd.notna(pages) else None,f'{p} edition typical':round(pages*rate['median_rate'],2) if pd.notna(pages) else None,f'{p} edition high':round(pages*rate['planning_high'],2) if pd.notna(pages) else None})
 result['Aggregation warning']='Do not sum this volume with its parent edition row.' if r['Row scope']=='Volume' else 'Parent totals include separately listed volumes.' if r.Edition in ['Paris_1814','Rome_1574'] else ''
 forecasts.append(result)
tables['edition_forecasts']=forecasts
def clean(value):
 if isinstance(value,dict):return {k:clean(v) for k,v in value.items()}
 if isinstance(value,list):return [clean(v) for v in value]
 if isinstance(value,float) and not math.isfinite(value):return None
 return value
(OUT/'analysis_tables.json').write_text(json.dumps(clean(tables),indent=2,allow_nan=False))
# Visual language for all figures.
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':15,'axes.titleweight':'bold','axes.labelcolor':'#32445c','text.color':'#14283f','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#b8c3cf','grid.color':'#dce4eb','figure.facecolor':'white','savefig.facecolor':'white'})
colors={'OpenAI':'#176eaa','Fable':'#dd7044'}
def save(name):
 plt.savefig(FIG/f'{name}.png',dpi=190,bbox_inches='tight');plt.savefig(FIG/f'{name}.svg',bbox_inches='tight');plt.close()
fig,axes=plt.subplots(1,2,figsize=(12,4.6),gridspec_kw={'width_ratios':[1,1.2]})
for i,r in enumerate(rates):
 ax=axes[0];ax.hlines(i,r['planning_low'],r['planning_high'],color=colors[r['provider']],lw=12,alpha=.22);ax.plot(r['median_rate'],i,'o',color=colors[r['provider']],ms=9);ax.text(r['planning_high']+.015,i,f"${r['planning_low']:.2f}-${r['planning_high']:.2f}",va='center',fontsize=10)
axes[0].set(yticks=range(len(rates)),yticklabels=[r['provider'] for r in rates],xlabel='USD per corrected scan image',title='Planning rates for one correction pass');axes[0].set_xlim(0,max(r['planning_high'] for r in rates)*1.5);axes[0].grid(axis='x');axes[0].set_ylim(-.7,1.7)
for r in rates:
 x=np.linspace(50,1200,100);axes[1].fill_between(x,x*r['planning_low'],x*r['planning_high'],color=colors[r['provider']],alpha=.13);axes[1].plot(x,x*r['median_rate'],color=colors[r['provider']],label=r['provider'],lw=2.5)
axes[1].set(xlabel='Scan images to correct',ylabel='Estimated full-edition cost (USD)',title='Length scales the edition budget');axes[1].legend(frameon=False);axes[1].grid();fig.suptitle('A range is more useful than a single price',fontsize=18,fontweight='bold',y=1.04);fig.text(.01,-.045,'Bands: provider-specific 80th-percentile leave-one-edition-out log-error bands; exploratory, not guaranteed 80% coverage.',fontsize=9,color='#586a80');fig.tight_layout();save('01_budget_ranges')
fig,ax=plt.subplots(figsize=(12,7));order=df.groupby('edition').cost_per_processed_page.max().sort_values().index.tolist()
for p,g in df.groupby('provider'):
 ax.scatter(g.cost_per_processed_page,[order.index(e)+(.12 if p=='Fable' else -.12) for e in g.edition],s=58,color=colors[p],label=p,edgecolor='white',zorder=3)
ax.set(yticks=range(len(order)),yticklabels=order,xlabel='USD per provider-corrected scan image',title='Observed correction rates vary substantially');ax.set_xscale('log');ax.legend(frameon=False);ax.grid(axis='x');fig.tight_layout();save('02_observed_rates')
fig,axes=plt.subplots(1,2,figsize=(12,4.6))
for p,g in df.groupby('provider'):
 axes[0].scatter(g.year,g.cost_per_processed_page,c=colors[p],s=55,label=p,alpha=.85,edgecolor='white')
 axes[1].scatter(g.visual_score,g.cost_per_processed_page,c=colors[p],s=55,label=p,alpha=.85,edgecolor='white')
for ax in axes:ax.set_yscale('log');ax.set_ylabel('USD per corrected scan image');ax.grid(alpha=.6)
axes[0].set(xlabel='Publication year',title='Year: an association, not a causal effect');axes[1].set(xlabel='Visual scan score (0-100)',title='Scan clarity: weak or unstable cost signal');axes[0].legend(frameon=False)
v=df[df.edition=='Venice_1482'].iloc[0];axes[0].annotate('Venice 1482\n(two-page scans)',(v.year,v.cost_per_processed_page),xytext=(1498,.7),arrowprops={'arrowstyle':'-','color':'#a97657'},fontsize=9)
fig.tight_layout();save('03_year_quality')
fig,ax=plt.subplots(figsize=(11,4.6));cats=['Latin','French','Multilingual','German','English','Spanish']
for i,cat in enumerate(cats):
 for j,p in enumerate(['OpenAI','Fable']):
  vals=df[(df.language_group==cat)&(df.provider==p)].cost_per_processed_page.to_numpy()
  if len(vals):
   xx=i+(j-.5)*.23;ax.scatter(xx+np.linspace(-.055,.055,len(vals)),vals,c=colors[p],s=50,alpha=.8,label=p if i==0 else None);ax.plot([xx-.07,xx+.07],[np.median(vals)]*2,color=colors[p],lw=3);ax.text(xx,.043,f'n={len(vals)}',ha='center',fontsize=8,color=colors[p])
ax.set(xticks=range(len(cats)),xticklabels=cats,yscale='log',ylabel='USD per corrected scan image',title='Language groups are small and unevenly represented');ax.set_ylim(.04,1.45);ax.legend(frameon=False);ax.grid(axis='y');fig.tight_layout();save('04_languages')
fig,ax=plt.subplots(figsize=(11,4.8));modeldf=models.sort_values('group_mean_absolute_log_error',ascending=True)
ax.barh(modeldf.model,modeldf.typical_error_factor,color=['#176eaa' if n=='Provider only' else '#a8bbc9' for n in modeldf.model]);ax.axvline(models.loc[models.model=='Provider only','typical_error_factor'].iloc[0],color='#dd7044',ls='--',lw=1.4);ax.set(xlabel='Typical multiplicative prediction error (lower is better)',title='Do extra predictors help on editions held out of training?');ax.set_xlim(1,max(modeldf.typical_error_factor)*1.1);ax.invert_yaxis();ax.grid(axis='x');fig.tight_layout();save('05_model_validation')
fig,axes=plt.subplots(1,2,figsize=(12,4.6))
for p,g in df.groupby('provider'):
 valid=g.dropna(subset=['output_tokens_per_page']);axes[0].scatter(valid.output_tokens_per_page,valid.cost_per_processed_page,color=colors[p],s=55,label=p,edgecolor='white')
axes[0].set(xlabel='Output tokens per corrected scan image',ylabel='USD per corrected scan image',xscale='log',yscale='log',title='Output length is closely tied to the bill');axes[0].legend(frameon=False);axes[0].grid()
o=df[df.provider=='OpenAI'];components=[o.uncached_input_cost.sum(),o.cached_input_cost.sum(),o.output_cost.sum()];axes[1].barh(['Uncached input','Cached input','Output'],np.array(components)/sum(components)*100,color=['#7296b1','#b8cbd8','#176eaa']);axes[1].set(xlabel='Share of estimated OpenAI cost (%)',title='Where the estimated OpenAI budget went');axes[1].invert_yaxis()
for i,v in enumerate(components):axes[1].text(v/sum(components)*100+1,i,f'{v/sum(components):.0%}',va='center')
axes[1].set_xlim(0,100);fig.tight_layout();save('06_tokens_cost')
fig,ax=plt.subplots(figsize=(10,4.8));paired=paired.sort_values('OpenAI')
for i,(name,r) in enumerate(paired.iterrows()):ax.plot([r.OpenAI,r.Fable],[i,i],color='#d3dce5',lw=2)
ax.scatter(paired.OpenAI,range(len(paired)),color=colors['OpenAI'],s=55,label='OpenAI');ax.scatter(paired.Fable,range(len(paired)),color=colors['Fable'],s=55,label='Fable');ax.set(yticks=range(len(paired)),yticklabels=paired.index,xlabel='USD per corrected scan image',title='Same editions, different provider subsets');ax.set_xscale('log');ax.legend(frameon=False);ax.grid(axis='x');fig.tight_layout();save('07_paired_providers')
print(json.dumps(summary,indent=2))

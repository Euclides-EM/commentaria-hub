import pathlib,json,html,base64,re,math,shutil,hashlib
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4,landscape
from reportlab.platypus import Paragraph,Table,TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
OUT=pathlib.Path(__file__).resolve().parents[1];ROOT=OUT.parents[1];FIG=OUT/'figures'
s=json.load(open(OUT/'analysis_summary.json'));tables=json.load(open(OUT/'analysis_tables.json'));rates={r['provider']:r for r in s['rates']};obs=tables['observations'];qualities=tables['scan_quality']
O=rates['OpenAI'];F=rates['Fable'];NAVY='#152b44';BLUE='#176eaa';ORANGE='#dd7044';MUTED='#52677e';LIGHT='#eef3f7'
money=lambda x:f'${x:,.0f}'
def budget(n,p):r=rates[p];return f"{money(n*r['planning_low'])}-{money(n*r['planning_high'])}"
def image_html(name):return '<img class="chart" src="data:image/png;base64,'+base64.b64encode((FIG/f'{name}.png').read_bytes()).decode()+'" alt="'+name+'">'
def table_html(headers,rows):return '<div class="tablewrap"><table><thead><tr>'+''.join('<th>'+html.escape(str(h))+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(v))+'</td>' for v in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def para(text):return '<p>'+text+'</p>'
def bullets(items):return '<ul>'+''.join('<li>'+v+'</li>' for v in items)+'</ul>'
sections=[]
def add(title,intro,figure=None,more='',pdf=None):sections.append({'title':title,'intro':intro,'figure':figure,'more':more,'pdf':pdf})
mainpoints=[
f"Use <b>provider + number of scan images</b> as the primary budgeting rule. Typical rates are <b>${O['median_rate']:.3f}/image for OpenAI</b> and <b>${F['median_rate']:.3f}/image for Fable</b>.",
"Language and publication year show a plausible signal, but the held-out improvements remain uncertain. They do not yet justify fixed surcharges or discounts.",
"The measured scan-quality scores do not improve cost prediction reliably. This is not evidence that scan quality does not matter for transcription accuracy.",
"Output length, input-context overhead, and cache reuse are more directly linked to the bill. Page layout is a promising missing predictor: a scan may contain two printed pages.",
"Directory mode cannot be costed from these records. Its only documented completed case lacks usage costs; the user's poor-result assessment is qualitative, not a measured error rate."]
add('What to budget',para('A practical forecast for one full-edition correction job under the historical page-by-page workflow. Costs below exclude human review, infrastructure, and any new full correction pass. The training records include run overhead where it was captured.'),'01_budget_ranges',bullets(mainpoints))
add('The observations behind the estimate',para(f"The primary analysis contains <b>{s['n_observations']} provider-edition observations</b>: 17 OpenAI and 16 Fable, covering 22 logged editions/volumes and 20 parent-edition groups. We divide each provider's cost by its own processed-page count, never by the entire mixed-provider facsimile."),'02_observed_rates',bullets([
"Three cost records are excluded: Rome_1574_vol1 Fable has only a tiny cost fragment; Lyon_1672 Fable has 790 requests but unresolved unique-page coverage; Lyon_1557 has a partial log whose output path conflicts with its section heading.",
"Paris_1794's partial OpenAI log is retained only as a matched cost/page fragment. Its low rate is checked in sensitivity analysis. Nuremberg's 72-page denominator is inferred from completion.",
"Most provider page counts remain estimates from requests, assuming one round without repeated pages. Current scans may differ from the ones originally processed. The report therefore supports broad planning ranges, not precise invoices."]),pdf='The rates use provider-specific page counts. Cost fragments are paired only with their matching page fragments. See exclusions.csv and observations.csv for the complete audit.')
add('Publication year: suggestive, not decisive',para("Older editions tend to cost more per corrected scan image in this sample, especially for OpenAI. That association can reflect typography, language, layout, OCR quality, or run configuration rather than age itself."),'03_year_quality',table_html(['Provider','Year / cost correlation','Visual quality / cost correlation'],[['OpenAI','Spearman rho = -0.54','rho = +0.05'],['Fable','rho = -0.32','rho = +0.10']])+para('Adding publication year reduces mean held-out absolute log error by about <b>10%</b>, but its bootstrap error-improvement interval crosses zero. Treat year as a pilot-sampling guide, not a validated pricing multiplier. All correlations are exploratory; they are not causal effects or adjusted significance claims.'))
language_counts=[]
for lang in ['Latin','French','Multilingual','German','English','Spanish']:
 language_counts.append([lang,sum(r['provider']=='OpenAI' and r['language_group']==lang for r in obs),sum(r['provider']=='Fable' and r['language_group']==lang for r in obs)])
add('Language: plausible, but thin comparisons',para('Language alone improves held-out absolute log error by about <b>13%</b>. Greek is found only within multilingual editions, so the records cannot separate a Greek effect from mixed-language layout or dense text. English, Spanish, and German have very few observations.'),'04_languages',table_html(['Language group','OpenAI observations','Fable observations'],language_counts)+para('Multi-language metadata is assigned at edition level; it does not say which language appears on the pages assigned to a provider. Do not treat these groups as matched experiments. The Fable multilingual rates are high, but a reliable language-specific forecast requires more independently logged editions.'))
rubric=[['Legibility','Can small letters and diacritics be distinguished?','40%'],['Contrast','Is ink distinct from the paper?','20%'],['Background','Are shadows, stains and show-through limited?','20%'],['Text completeness','Is the visible text free of clipping or obstruction?','20%']]
add('A transparent scan-quality score',para('Three current Huma-Num previews per edition were sampled at approximately 25%, 50%, and 75% through each scan: <b>84 images across 28 editions</b>. Full-page thumbnails and central text crops were visually reviewed. Each dimension is graded 1 (poor) to 5 (clear/intact), then mapped to a weighted 0-100 score.'),None,table_html(['Dimension','Question','Weight'],rubric)+para('<b>Visual score = 100 x [0.4(L-1) + 0.2(C-1) + 0.2(B-1) + 0.2(T-1)] / 4.</b> This is an assistant visual assessment, not a blinded specialist rating or validated OCR-quality scale. Previews have a maximum side of 1,800 pixels; they cannot measure original scan resolution.')+para('A second automated relative-clarity score combines sharpness (35%), contrast (25%), background uniformity (25%), and foreground/background separation (15%). Components are ranked within the 84-image cohort; the edition score is the median of its three samples. Ink fraction is tested separately as a layout-density proxy. It is not a word count.')+para('<b>Finding:</b> neither the visual score nor automated clarity reliably improves held-out cost prediction. Three samples miss difficult or blank pages, typography affects the image metrics, and these images are not necessarily the billed provider subsets. Use the scores to stratify a pilot and inspect accuracy, not to apply a price surcharge.'))
cvrows=[]
for r in s['cross_validation']:
 ci=next((x for x in s['cv_improvement_bootstrap'] if x['model']==r['model']),None)
 cvrows.append([r['model'],f"{r['group_mean_absolute_log_error']:.3f}",f"{r['typical_error_factor']:.2f}x",'Baseline' if ci is None else f"{ci['ci_low']:+.3f} to {ci['ci_high']:+.3f}"])
add('Do the factors predict a new edition?',para('Every test holds out an entire parent edition, including all its volumes and both providers. This prevents a Paris_1814 volume in training from leaking into another Paris_1814 test volume. Predictors are compared on log cost per corrected image.'),'05_model_validation',table_html(['Model','Mean absolute log error','Typical error factor','95% interval: improvement vs baseline'],cvrows)+para('The combined model improves the point estimate by <b>18%</b>, but every factor model has an error-improvement interval spanning zero. With only 20 parent-edition groups, selecting the best of seven models would overstate confidence. The delivered budgets therefore retain the broad provider-only rule.'))
add('What is more directly tied to cost?',para('Output length is strongly associated with cost per image: <b>rho = 0.99 for OpenAI and 0.95 for Fable</b>. This is largely an accounting relationship, not an independent causal discovery: output tokens are billed. It suggests that text amount and output requirements should be measured before fitting more historical metadata.'),'06_tokens_cost',bullets([
"Estimated OpenAI cost is 51% output, 33% uncached input, and 15% cached input across the usable logs. Caching therefore matters, but it cannot remove the output bill.",
"Venice_1482 costs $1.10 per scan image in Fable and has about 13,669 output tokens per image. Its sampled scans show two facing printed pages. Count scan images and printed-page equivalents separately in future logs.",
"Other plausible drivers are OCR baseline quality, text density, Greek/blackletter and abbreviations, marginal notes, prompt context size, extra candidate transcriptions, repeated rounds, resumptions, and the fraction of blank pages. These records cannot isolate their effects.",
"A fixed one-pass token tariff does not capture manual repair or a failed output's cost. Lower cost is not evidence of equal transcription quality."]))
add('Provider comparison, with the right caveat',para(f"Eleven editions have usable observations from both providers. Their median Fable/OpenAI rate ratio is <b>{s['paired_median_ratio']:.2f}x</b>. This is an observed workflow difference, not a controlled model benchmark."),'07_paired_providers',bullets([
"Providers usually processed different page subsets, at different times, potentially with different context lengths or difficulty. There is no common page-level accuracy evaluation.",
"OpenAI amounts are API-equivalent estimates for GPT-5.6 Sol at Standard short-context pricing: $4/M uncached input, $0.40/M cached input, and $20/M output. Cached input is already included in input totals and is not double charged. Longer contexts or faster service tiers can change the amount.",
"Fable uses provider-reported dollar costs. Its underlying model/version is not established by the label in the status document. Neither figure reconstructs actual subscription billing.",
"Use the observed difference for provisional budgeting; choose a provider using cost per accepted page after accuracy review."]))
example_rows=[]
for n in [100,300,500,1000]:example_rows.append([n,budget(n,'OpenAI'),money(n*O['median_rate']),budget(n,'Fable'),money(n*F['median_rate'])])
add('Edition budgets and how to use the range',para(f"Multiply the planned scan-image count by <b>${O['planning_low']:.3f}-${O['planning_high']:.3f} for OpenAI</b> or <b>${F['planning_low']:.3f}-${F['planning_high']:.3f} for Fable</b>. These are approximately 80th-percentile leave-one-edition-out error bands around the historical median rate."),None,table_html(['Images','OpenAI range','OpenAI typical','Fable range','Fable typical'],example_rows)+para('These are <b>exploratory planning bands</b>, not hard caps or guaranteed 80% prediction coverage. They reflect historical variation and denominator assumptions, not all possible future failures. The observed maximum rates are $0.289/image for OpenAI and $1.100/image for Fable; both exceed their planning upper bounds.')+para('A separate edition_forecasts.csv contains all 360 catalogue/volume rows. Fifty-six have a page count and therefore a full-edition range. The others receive per-100-image ranges without an invented total. Parent edition totals must not be added to their separately listed volumes. Years outside 1482-1821 are flagged as unvalidated extrapolation.')+para('Most importantly, these are budgets for the historical correction workflow, not promises of accepted transcription quality. A further full correction pass scales costs roughly with the additional pages and tokens processed; human review is additional.'))
add('Execution mode and the next useful experiment',para('Directory mode is not estimable here: Paris_1615 is documented as a full directory run, but no token or dollar log exists. The user reports poor results; there is no measured character-error rate or acceptance test. All usable cost observations are treated as page-by-page runs, an assumption rather than a complete run-history fact.'),None,bullets([
"Compare both providers on the same 10-20 pages per edition, chosen across dense text, Greek/Latin mixture, marginal notes, diagrams, pale print, and one easy page. The pilot's provider-specific cost/image can then replace the broad baseline.",
"For directory vs page-by-page, hold the selected pages, model, prompts, input candidates, and quality threshold constant. Measure cost per accepted page, omissions, and character/word error against a manually checked sample.",
"Log: run ID; provider and exact model version; execution mode; requested and successfully completed page keys; skipped/retried pages; rounds; scan-image vs printed-page count; context/input/cache/output tokens; dollar cost; and failure status.",
"Retain page-level token and quality data, not only edition totals. It allows us to separate image clarity from text length and workflow overhead.",
"Avoid multiplying every edition by a language or age surcharge until the pilot shows that the adjustment improves prediction on new editions at the same quality standard."]))
qrows=[[q['edition'],f"{q['visual_score']:.0f}",f"{q['clarity_score']:.0f}",str(q['pages_per_scan'])] for q in sorted(qualities,key=lambda q:q['edition'])]
add('Scan grades: complete audit',para('Visual scores use the fixed rubric above; automated scores are relative to this sample. The two measures answer different questions and should not be interpreted as transcription accuracy. Each edition has three sampled preview images.'),None,table_html(['Edition / volume','Visual score /100','Automated clarity /100','Printed pages / scan'],qrows),pdf='quality_table')
methodparas=[
"Unit: a provider-edition or provider-volume aggregate. Response: log(provider cost / provider-processed scan images). Most denominators are request-based estimates; overlapping provider subsets are permitted. Records are not randomized, and marginal rates need not equal a full-book run's rate.",
"Validation: leave-one-parent-edition-out cross-validation. Baseline predicts the training-provider median log rate. Candidate models use standardized predictors and Ridge regression with fixed alpha=5; no hyperparameter search was performed. Factor-specific results compare prediction algorithms, not isolated causal coefficients. Errors are averaged within held-out parent edition and then across groups.",
"Uncertainty: 4,000 parent-edition bootstrap resamples of held-out error differences give exploratory improvement intervals. Their fold dependence and model comparison selection prevent treating them as confirmatory hypothesis tests. Median-rate intervals use cluster bootstrap resampling within provider. The wider budget band is median rate x exp(+/- q), where q is the finite-sample 80th-percentile absolute leave-one-group-out log error for that provider. Reusing cross-validation residuals does not provide a formal conformal coverage guarantee.",
"Sensitivity: dropping Venice moves the Fable median from about $0.381 to $0.367/image. Restricting to reported or reconciled provider counts gives about $0.333 Fable and $0.140 OpenAI. Excluding the partial Paris_1794 log moves OpenAI to $0.132. These checks support broad provider ranges while exposing denominator uncertainty.",
"Quality: image previews are standardized to a maximum side of 1,800 pixels; central 84% crops feed automated measurements. Rank-weighted contrast, normalized Laplacian variance, background-tile uniformity, and Otsu separation form the automated proxy. The assistant visually graded all three samples per edition. The assessor was not blinded to edition identity or historical data. Current scans can be replacements, so this is not verified historical image quality.",
"Known limits: only one pre-1500 edition; very few monolingual German, English or Spanish cases; correlated Paris_1814 volumes; no directory cost observation; no accuracy ground truth; no exact provider-page provenance in public applied_rules histories. The images are page samples rather than a census of billed subsets. No language/year adjustment is applied to final budgets."]
add('Methods, exclusions and sources',''.join(para(x) for x in methodparas),None,para('Local sources: docs/TRANSCRIPTION_STATUS.md; llm_cost_analysis/llm-curation-costs.csv; page-count-evidence.csv; editions-and-llm-costs.csv. Prices: <a href="https://developers.openai.com/api/docs/pricing">official OpenAI pricing</a>, checked 2026-11-14. Images: public Huma-Num dataset preview endpoints, with exact URLs and sample page numbers in scan_sample_manifest.json. Code references: ocrflow/pkg/transcriptioncorrector/corrector.go and ocrflow/internal/service/annotation_rule_applier.go.'))
# Standalone HTML includes graphics, findings and a searchable budget table.
nav=''.join(f'<a href="#s{i}">{html.escape(sec["title"])}</a>' for i,sec in enumerate(sections))
body=''.join(f'<section id="s{i}"><span class="eyebrow">{i+1:02d} / ANALYSIS</span><h2>{html.escape(sec["title"])}</h2>{sec["intro"]}{image_html(sec["figure"]) if sec["figure"] else ""}{sec["more"]}</section>' for i,sec in enumerate(sections))
forecast_js=json.dumps(tables['edition_forecasts'],ensure_ascii=True).replace('</','<\\/')
body+='''<section id="budgets"><span class="eyebrow">EDITION LOOKUP</span><h2>Find an edition's planning range</h2><p>Search the 360 edition/volume rows. Blank full-edition budgets mean the page count is unknown. Do not add a parent total to its separately listed volumes.</p><input id="search" placeholder="Search edition, language or year" aria-label="Search editions"><div class="tablewrap"><table><thead><tr><th>Edition</th><th>Scope</th><th>Images</th><th>OpenAI low-high</th><th>OpenAI typical</th><th>Fable low-high</th><th>Fable typical</th></tr></thead><tbody id="budgets-body"></tbody></table></div><p id="matches"></p></section>'''
css='''*{box-sizing:border-box}body{margin:0;background:#f1f4f7;color:#152b44;font:17px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}header{background:#152b44;color:white;padding:70px max(7vw,28px) 56px}header h1{font-size:clamp(36px,5vw,66px);line-height:1.08;max-width:1000px;margin:15px 0 24px;letter-spacing:-2px}header p{max-width:850px;color:#c5d6e6;font-size:20px}.eyebrow{font-size:12px;letter-spacing:2px;font-weight:700;color:#dd7044}.cards{display:grid;grid-template-columns:1fr 1fr;gap:20px;max-width:1000px;margin-top:32px}.card{border:1px solid #58728d;border-radius:12px;padding:22px}.card strong{display:block;font-size:34px;color:white}.card small{color:#c5d6e6}nav{display:flex;flex-wrap:wrap;gap:8px;padding:24px 7vw;background:white}nav a{font-size:13px;text-decoration:none;color:#176eaa;background:#eef3f7;padding:7px 12px;border-radius:20px}main{max-width:1260px;margin:auto;padding:30px 28px}section{background:white;border-radius:15px;padding:36px 44px;margin:0 0 26px;border:1px solid #e1e7ec}h2{font-size:31px;line-height:1.2;margin:10px 0 20px;letter-spacing:-.6px}p{margin:14px 0}li{margin:12px 0}.chart{width:100%;height:auto;margin:20px 0}.tablewrap{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.45;margin:18px 0}th{text-align:left;background:#152b44;color:white;padding:12px}td{padding:10px 12px;border-bottom:1px solid #e3e9ee}tr:nth-child(even){background:#f5f8fa}input{font:inherit;border:1px solid #acbfce;border-radius:8px;padding:12px;width:100%;max-width:650px}a{color:#176eaa}.small{font-size:13px;color:#52677e}footer{padding:25px 7vw 60px;color:#52677e}@media(max-width:650px){section{padding:24px 20px}.cards{grid-template-columns:1fr}main{padding:20px 12px}}@media print{nav,input{display:none}body{background:white}section{break-inside:avoid;box-shadow:none;border:0}}'''
js='''const rows=DATA;const el=document.getElementById('budgets-body');const fmt=x=>x==null?'—':'$'+Math.round(x).toLocaleString();const esc=x=>String(x??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');function render(){const q=document.getElementById('search').value.toLowerCase();const found=rows.filter(r=>[r.Edition,r.Language,r['Publication year']].join(' ').toLowerCase().includes(q));el.innerHTML=found.map(r=>'<tr>'+[r.Edition,r.Scope,r['Planning pages']??'Unknown',r['OpenAI edition low']==null?'Use per-100-page rate':fmt(r['OpenAI edition low'])+'–'+fmt(r['OpenAI edition high']),fmt(r['OpenAI edition typical']),r['Fable edition low']==null?'Use per-100-page rate':fmt(r['Fable edition low'])+'–'+fmt(r['Fable edition high']),fmt(r['Fable edition typical'])].map(x=>'<td>'+esc(x)+'</td>').join('')+'</tr>').join('');document.getElementById('matches').textContent=found.length+' matching rows';}document.getElementById('search').addEventListener('input',render);render();'''.replace('DATA',forecast_js)
document=f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>LLM correction costs: evidence and edition budgets</title><style>{css}</style><header><span class="eyebrow">EUCLID EDITIONS / 14 NOVEMBER 2026</span><h1>What does an edition<br>cost to correct?</h1><p>Language, age, scan quality and workflow tested against the logged correction runs. An evidence-based planning range for Fable and OpenAI.</p><div class="cards"><div class="card"><small>OPENAI / GPT-5.6 SOL</small><strong>${O["planning_low"]:.2f}–${O["planning_high"]:.2f} per image</strong><small>Typical ${O["median_rate"]:.3f}; 17 usable observations</small></div><div class="card"><small>FABLE / LOGGED COSTS</small><strong>${F["planning_low"]:.2f}–${F["planning_high"]:.2f} per image</strong><small>Typical ${F["median_rate"]:.3f}; 16 usable observations</small></div></div></header><nav>{nav}<a href="#budgets">Edition lookup</a></nav><main>{body}</main><footer>33 observations · 20 parent-edition groups · 84 sampled scan images. Broad planning estimates; no claim of equal transcription accuracy.</footer><script>{js}</script></html>'
(OUT/'report.html').write_text(document,encoding='utf8')
# Designed landscape PDF: one coherent topic per page.
W,H=landscape(A4);C=canvas.Canvas(str(OUT/'report.pdf'),pagesize=(W,H));C.setTitle('LLM correction costs: evidence and edition budgets');C.setAuthor('Elements DH cost analysis')
style=ParagraphStyle('Body',fontName='Helvetica',fontSize=10.3,leading=14.1,textColor=colors.HexColor(NAVY),spaceAfter=8)
small=ParagraphStyle('Small',parent=style,fontSize=8.2,leading=11)
heading=ParagraphStyle('Heading',parent=style,fontSize=23,leading=26,fontName='Helvetica-Bold')
def pdfpara(text,x,y,w,sty=style):
 text=re.sub(r'<a[^>]*>(.*?)</a>',r'\1',text)
 p=Paragraph(text,sty);_,h=p.wrap(w,H);p.drawOn(C,x,y-h);return y-h-7
def header(title,page):
 C.setFillColor(colors.HexColor(NAVY));C.rect(0,H-30,W,30,fill=1,stroke=0);C.setFillColor(colors.white);C.setFont('Helvetica-Bold',8);C.drawString(35,H-19,'ELEMENTS DH  /  CORRECTION COST ANALYSIS');C.setFont('Helvetica',8);C.drawRightString(W-35,H-19,'14 NOVEMBER 2026')
 C.setFillColor(colors.HexColor(ORANGE));C.rect(35,H-54,24,3,fill=1,stroke=0)
 y=pdfpara(title,35,H-64,W-70,heading)
 C.setStrokeColor(colors.HexColor('#dce4eb'));C.line(35,30,W-35,30);C.setFillColor(colors.HexColor(MUTED));C.setFont('Helvetica',7.5);C.drawString(35,18,'Costs per scan image, not per printed page. Estimates exclude human review.');C.drawRightString(W-35,18,str(page))
 return y-3
def pdftable(headers,rows,x,y,width,fontsize=8.3):
 data=[[Paragraph(html.escape(str(v)),small) for v in headers]]+[[Paragraph(html.escape(str(v)),ParagraphStyle('Cell',parent=small,fontSize=fontsize,leading=fontsize+3)) for v in r] for r in rows]
 n=len(headers);weights=[1]*n
 if n==4:weights=[2.6,1.7,1.5,3]
 if n==3:weights=[1.5,3.5,1]
 widths=[width*a/sum(weights) for a in weights]
 t=Table(data,colWidths=widths,repeatRows=1);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor(LIGHT)),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LINEBELOW',(0,0),(-1,0),.8,colors.HexColor('#9eb2c2')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f7f9fb')])]))
 _,h=t.wrap(width,H);t.drawOn(C,x,y-h);return y-h-8
def drawchart(name,y,maxheight=300):
 p=FIG/f'{name}.png';im=ImageReader(str(p));iw,ih=im.getSize();w=min(W-70,maxheight*iw/ih);h=w*ih/iw;C.drawImage(im,(W-w)/2,y-h,width=w,height=h);return y-h-8
def text_from_markup(markup):
 chunks=re.findall(r'<p>(.*?)</p>|<li>(.*?)</li>',markup,re.S)
 return [(a or ('<b>-</b> '+b)) for a,b in chunks]
for i,sec in enumerate(sections):
 y=header(sec['title'],i+1)
 if i==0:
  y=pdfpara('Planning range per corrected scan image: <b>OpenAI $0.065-$0.240</b> (typical $0.125), <b>Fable $0.147-$0.987</b> (typical $0.381).',35,y,W-70)
  y=drawchart(sec['figure'],y,235)
  for t in mainpoints[:4]:y=pdfpara(t,35,y,W-70)
 elif i==1:
  y=pdfpara(re.sub(r'^<p>|</p>$','',sec['intro']),35,y,W-70)
  y=drawchart(sec['figure'],y,345)
  y=pdfpara(sec['pdf'],35,y,W-70,small)
 elif i in [2,3]:
  y=pdfpara(re.sub(r'^<p>|</p>$','',sec['intro']),35,y,W-70)
  y=drawchart(sec['figure'],y,260)
  if i==2:
   y=pdftable(['Provider','Year / cost rho','Visual score / cost rho'],[['OpenAI','-0.54','+0.05'],['Fable','-0.32','+0.10']],35,y,W-70)
   y=pdfpara('Year improves held-out log error by about 10%; language alone improves it by about 13%. Their bootstrap improvement intervals cross zero. These are exploratory associations, not established independent effects.',35,y,W-70)
  else:
   y=pdfpara('OpenAI: Latin n=6; multilingual n=6; French n=3; German n=1; English n=1. Fable: Latin n=5; multilingual n=4; French n=3; German n=2; English n=1; Spanish n=1. Greek never appears alone. Provider subsets are not matched page samples.',35,y,W-70)
 elif i==4:
  y=pdfpara(re.sub(r'^<p>|</p>$','',sec['intro']),35,y,W-70)
  y=pdftable(['Dimension','Assessment question','Weight'],rubric,35,y,W-70,9)
  for t in text_from_markup(sec['more']):y=pdfpara(t,35,y,W-70)
 elif i==5:
  y=pdfpara(re.sub(r'^<p>|</p>$','',sec['intro']),35,y,W-70)
  y=drawchart(sec['figure'],y,210)
  y=pdftable(['Model','Log error','Error factor','95% improvement interval'],cvrows,35,y,W-70,7.8)
  y=pdfpara('All improvement intervals span zero. Use provider-only planning bands until more independent, consistently logged editions are available.',35,y,W-70)
 elif i in [6,7]:
  y=pdfpara(re.sub(r'^<p>|</p>$','',sec['intro']),35,y,W-70)
  y=drawchart(sec['figure'],y,250 if i==6 else 265)
  for t in text_from_markup(sec['more'])[:3]:y=pdfpara(t,35,y,W-70,small if i==7 else style)
 elif i==8:
  y=pdfpara(re.sub(r'^<p>|</p>$','',sec['intro']),35,y,W-70)
  y=pdftable(['Scan images','OpenAI range','OpenAI typical','Fable range','Fable typical'],example_rows,35,y,W-70,10)
  for t in text_from_markup(sec['more']):y=pdfpara(t,35,y,W-70)
 elif i==9:
  y=pdfpara(re.sub(r'^<p>|</p>$','',sec['intro']),35,y,W-70)
  for t in text_from_markup(sec['more']):y=pdfpara(t,35,y,W-70)
 elif i==10:
  y=pdfpara('Scores are assistant assessments of three present-day preview pages, not historical OCR accuracy. Left and right tables list all 28 editions/volumes.',35,y,W-70)
  for half in range(2):
   vals=qrows[half*14:(half+1)*14]
   yy=pdftable(['Edition','Visual','Auto','Pages/scan'],vals,35+half*(W-55)/2,y,(W-90)/2,7.7)
  y=yy
 else:
  for t in methodparas:y=pdfpara(t,35,y,W-70,small)
  y=pdfpara('Sources: docs/TRANSCRIPTION_STATUS.md and the analysis CSVs; https://developers.openai.com/api/docs/pricing; Huma-Num preview image URLs in scan_sample_manifest.json. Full tables, predictions, sensitivity checks and image measurements accompany this report.',35,y,W-70,small)
 if y<38:raise RuntimeError(f'Page {i+1} overflows: final y={y:.1f}')
 C.showPage()
C.save()
readme=f'''# LLM correction cost report\n\nAnalysis date: 2026-11-14.\n\n- report.pdf: designed 12-page report with seven figures.\n- report.html: standalone version, including a searchable table of all 360 forecast rows.\n- edition_forecasts.csv: full-edition ranges where page counts exist; per-100-image rates otherwise. Parent/volume rows must not be summed together.\n- observations.csv: 33 usable provider-edition observations, with denominator status and quality features.\n- scan_quality.csv: visual rubric grades and automated clarity for all 28 sampled editions.\n- model_comparison.csv, correlations.csv, sensitivity.csv, paired.csv, exclusions.csv: audit tables.\n- scan_sample_manifest.json and scan_samples/: exact image evidence.\n- figures/: standalone PNG/SVG plots.\n\nRates are in USD, based on the historical page-by-page workflow. OpenAI is estimated API-equivalent spend for GPT-5.6 Sol at Standard short-context prices. Provider page denominators are frequently inferred from request counts. The budget bands are exploratory leave-one-parent-edition-out error bands, not guaranteed prediction intervals. No measured transcription accuracy or directory-mode cost comparison is available.\n'''
(OUT/'README.md').write_text(readme)
print('Created report.html and 12-page report.pdf')

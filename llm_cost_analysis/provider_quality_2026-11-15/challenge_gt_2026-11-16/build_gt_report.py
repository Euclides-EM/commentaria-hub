from pathlib import Path
import json,html,re,hashlib
from xml.sax.saxutils import escape
O=Path(__file__).resolve().parent;P=O.parent;R=json.loads((O/'challenge_assessments.json').read_text());C=json.loads((O/'calibration_cards.json').read_text());S=json.loads((O/'challenge_summary.json').read_text());esc=html.escape
lead='The GT-focused review confirms consequential OpenAI failures in mathematical symbols and completeness, alongside successful readings by both providers. It supports the concern about difficult mathematics, but does not yet establish how much better Fable is overall.'
rules=[('Changed quantity, prime, operator or geometric identifier','Wrong when the printed meaning changes. Card A: n′ replaces printed n.'),('Missing mathematical working','Wrong even when the final result is retained. Card E: printed division working is omitted.'),('Different table formatting','Acceptable when data relationships remain recoverable. Card B: shared climate rows and interval.'),('Historical mathematical notation','Do not declare a reading wrong just because its appearance is unfamiliar. Cards C and D accepted.'),('Mathematics versus the printed source','Printed readings govern; do not substitute the segment the proof seems to require. Card F accepted.'),('Approximate historical signs','Can be acceptable when distinct names preserve meaning. Card G accepted.'),('Unresolved reading or association','Leave unresolved; do not turn uncertainty into an error, a success, or an invented GT.')]
sections=[('What changed',[
'This study grades each transcription against its own scan. No output is treated as ground truth for another provider. Confirmed directory-mode outputs are excluded. Only the later Fable individual-page Venice artifact is used; there is no comparison with its earlier directory run.',
'The question is preservation of mathematical meaning and printed working: quantities, primes, denominators, radicals, geometric identifiers, tables, logical text streams, and completeness around diagrams. Ordinary prose error averages are not the principal outcome. A page can have excellent prose and still fail through one wrong symbol or an omitted calculation.',
'Ground truth has two levels. Seven short, provider-label-withheld cards were judged by the edition owner in chat. The separate challenge screen used provisional image-derived references written before inspecting the sampled outputs. Those assistant checks are explicitly provisional and limited to the named features; they are not independent expert certification of entire pages.'
]),('Validated findings',[
'OpenAI — Paris 1794, scan 328 (A): the model puts n′ where the printed continued fraction has n. The owner judged it wrong. This is a mathematical-identifier error, not punctuation or TEI formatting.',
'OpenAI — Lyon 1603, scan 77 (E): the model preserves 2025/64 and the final 5 5/8 but omits printed intermediate division working and 45/8. The owner judged it wrong: the working is important. Algebraic equivalence of final values does not establish faithful transcription.',
'OpenAI — Lyon 1603, scan 25 (C): the displayed historical radical/fraction terms were judged right. This is a direct success on difficult notation, but it validates only the two terms shown—not the rest of the dense calculation.',
'Fable — Basel 1537 (B, D, G): the owner accepts the merged-climate table representation, the displayed Greek-label sentence, and approximate historical fraction signs where distinct names preserve meaning. Fable — Venice 1482, scan 205 (F): the displayed e.f ratio reading is accepted. These are positive scoped findings; historical execution settings for Basel are unknown, so its evidence is separate from the primary cohort.',
'The seven cards yield two confirmed material failures and five accepted readings. Provider breakdown: the three OpenAI cards contain two wrong readings and one right; all four Fable cards are accepted. These were chosen to resolve particular questions and acceptance criteria. They are not random provider samples: 2/3 and 0/4 must not be presented as error rates or as a Fable advantage estimate.'
]),('The separate image-selected challenge screen',[
'A reproducible screening pool contains 60 new scan images: 12 per edition for Lyon 1603, Paris 1794, Seville 1576, Venice 1482 and Basel 1537. Previously reviewed pages and initial diagnostic pages were excluded from the pool. Image categories were assigned from contact sheets before opening the sampled outputs. Four detailed target regions per edition were then locked, giving 20 regions.',
'The primary set has 16 regions: eight OpenAI artifacts (Lyon/Paris) and eight Fable artifacts (Seville/Venice). Four explicitly unedited Fable Basel regions form a sensitivity set because original execution settings are unknown. Exact commit/file/image hashes are retained. No new LLM correction jobs were submitted.',
'On the eight OpenAI regions, six have no material error found in the checked features, one has a human-confirmed completeness failure, and one remains a partial check. On the eight Fable regions, six have no material error found in the checked features and two remain partial checks, chiefly for diagram/proposition association. These counts describe a limited inspection inventory, not whole-page accuracy. A positive scoped check does not mean every symbol or line was correct.',
'Two Paris numerical examples are lower-complexity mathematical controls, not equivalent to Lyon’s dense stacked radicals. The editions differ in language, age, typography and mathematical content. The partial cases are not random missing data. Therefore the unresolved cases must not be silently counted as successes, and pooled percentages cannot identify a model effect.'
]),('Where each provider succeeds',[
'OpenAI preserves 4×4 label/value pairs in Lyon scan 69, and a two-row table plus wrapped explanation in scan 67, in the scoped image checks. This demonstrates that a claim of universal inability to handle tables or wrapped mathematical layouts would be too strong. The faint first cell on scan 69 and full-page content remain limitations.',
'OpenAI’s Paris checks preserve the roles of the half coefficient in the triangle-area expressions, numerical cube products, a separate footnote stream, and single/double-prime geometric identifiers. These are successful checked features, with the numerical examples serving as easier controls.',
'Fable’s Seville checks preserve the named construction steps and reading continuity around large diagrams: drawing equal segments (29), removing proportional parts (187), constructing a square (69), and the similar-parallelogram construction (233). The inspected point pairs and paragraph continuation remain intelligible.',
'Fable’s Venice checks preserve difficult early-type statements and checked proportional identifiers. The user validated the e.f reading on scan 205. However, the diagram objects on scans 187 and 248 are placed before the relevant heading or deferred to the page end; whether their proof association is adequately recoverable has not been established. Those cases remain partial instead of being awarded clean passes.'
]),('What can be concluded about the hypothesis?',[
'The revised evidence directly supports a narrower concern: an OpenAI transcription can look competent while failing on a consequential mathematical symbol or losing working. Those failures are confirmed against scans under the owner’s criteria. The earlier easy-prose comparison was not a sufficient test of that concern.',
'The inspected Fable examples show useful preservation of mathematical relationships and complex layouts. They do not establish a universal error-free result. OpenAI also has a user-confirmed success on difficult radical notation and scoped successes on numerical tables. The pattern suggests feature-specific weaknesses worth investigating, rather than a clean winner in every kind of complex page.',
'A defensible provider-wide effect size is not yet identifiable. No matched distribution of mathematical difficulty exists across the attributed editions; exact model versions/configurations are incomplete; several checks remain provisional or unresolved. Three Fable validation cards come from Basel with unknown historical execution settings. There is no attributed Fable Greek comparison here. No year, language or quality interaction, quality multiplier, or general error-rate ratio is estimated.',
'For management: “We can demonstrate that mathematical correction quality matters: symbols and printed working can be lost even in readable output. Our first GT checks reveal such failures in OpenAI and successful mathematical/layout readings in Fable. That supports careful use of Fable for high-risk work, but the size of its overall advantage still needs validation on comparable challenge types.”',
'The next useful validation is short right/wrong review of the unresolved and representative challenge cards, not a new paid inference experiment. Preserve each judgment’s exact scope. If sufficient regions are independently reviewed, compare failures per complete mathematical object or proof segment within each difficulty category, with uncertainty at edition level. Do not pool isolated characters, simple products and multi-column derivations into one unqualified accuracy percentage.'
]),('Limits and audit trail',[
'The owner’s seven judgments validate specific displayed claims. They do not certify whole pages, every variable in a proof, or all cells in a table. Card E is enough to establish a failure in its chosen region because a required piece of working is missing. Positive cards C, D and F validate only the respective terms/sentence/ratio shown.',
'Assistant image references and assessments are unblinded and may contain mistakes. Some initial suspected Greek-letter or segment errors were not errors under the owner’s judgments; the owner’s decisions are retained and take precedence. This is why uncertain historical notation is not automatically graded against a modern reconstruction of the mathematics.',
'Exact raw/initial artifact provenance comes from the preceding Git audit. The primary four editions use saved individual-page round files; Basel’s commit explicitly identifies unedited Fable output but its original settings are unknown. None of the current human-curated edition texts is substituted for the scored artifact. Public Huma-Num links show today’s image/context, while local historical files preserve the text actually assessed.',
'The 60-page pool is seeded from eligible archived-output page indices, with ends restricted and known diagnostic/reviewed pages excluded. It is a challenge-screening frame, not a representative sample of the entire catalogue. Detailed regions were chosen by image features from that pool; category quotas and difficulty equivalence were not achieved. Diagnostic cards A, B, C and G are outside the quantitative challenge selection; D, E and F validate subfeatures of selected challenges.',
'Important omissions cannot be detected by best-substring matching alone. This revision therefore uses explicit feature/structure checks and owner adjudication, rather than relying on normalized character error rates. Any additional absence claim should be checked against the complete model page and printed context, as done for Card E.'
])]
# Editable manager-facing summary.
brief='''# Mathematics and complex layouts: GT-focused findings\n\nThe revised check compares each provider’s output with its own printed scan. Confirmed directory-mode outputs are excluded.\n\n**Two substantive OpenAI failures are owner-confirmed:**\n\n- Paris 1794, scan 328: a continued-fraction denominator is changed from n to n′.\n- Lyon 1603, scan 77: printed intermediate calculation working is missing, although the final answer survives.\n\n**Both providers also succeed on difficult content.** The owner accepts OpenAI’s displayed radical terms in Lyon 1603. Fable’s reviewed table grouping, historical notation and geometric ratio are accepted. Approximate formatting/signs are acceptable where meaning survives; omitted mathematical working is not.\n\nSeven deliberately selected validation cards contain two wrong and five accepted readings. The three OpenAI cards have two wrong/one right; four Fable cards are accepted. **These are scoped examples, not provider error rates.** Three Fable cards come from an unedited historical Basel import whose execution settings are unknown.\n\nA separate 60-image screen produced 20 image-selected target regions across five editions. In the 16-region primary cohort, both providers have six regions with no material error found in the checked features. OpenAI has one confirmed failure and one partial check; Fable has two partial checks. These are provisional inspection counts, not whole-page accuracy, and difficulty is not matched.\n\nThe evidence now supports the concern that mathematical content can fail even when prose looks good. It does not establish a numerical general Fable advantage. For funding, the defensible argument is that high-risk mathematics needs reliable correction and review, supported by concrete failures—not that every edition has a measured Fable quality multiplier.\n\nThe full report and review cards preserve the images, exact claims, judgments, provisional references, unresolved cases and historical outputs. No new correction runs were purchased.\n'''
(O/'manager_brief.md').write_text(brief)
css='''body{margin:0;background:#faf9f6;color:#253947;font:17px/1.6 -apple-system,BlinkMacSystemFont,Segoe UI,sans-serif}main{max-width:1100px;margin:auto;padding:42px 30px}h1{font-size:43px;line-height:1.15}h2{font-size:28px;margin-top:45px;border-top:2px solid #cedbd5;padding-top:24px}h3{font-size:22px}a{color:#287987}nav{display:flex;flex-wrap:wrap;gap:18px;background:#e5efea;padding:17px}table{border-collapse:collapse;width:100%;font-size:14px}td,th{padding:10px;border-bottom:1px solid #ccd8d3;text-align:left;vertical-align:top}th{background:#e5efea}article,details{background:white;border:1px solid #d2dfd8;padding:20px;margin:25px 0}img{max-width:100%}.scan{max-height:440px;display:block;margin:15px auto}.chart{width:100%}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.45 monospace}details pre{max-height:480px;overflow:auto}.lead{font-size:22px;color:#287987}.muted{font-size:13px;color:#637980}.two{display:grid;grid-template-columns:1fr 1fr;gap:20px}.buttons{display:flex;gap:12px;flex-wrap:wrap}button{padding:9px 16px;font:inherit;cursor:pointer;background:#e5efea;border:1px solid #8ba49b}.rated{border:3px solid #287987}textarea{width:100%;height:150px}summary{cursor:pointer;font-weight:600}@media(max-width:750px){.two{display:block}h1{font-size:32px}main{padding:20px}}'''
def paras(pp):return ''.join('<p>'+esc(p)+'</p>'for p in pp)
def table(head,rows):return '<table><tr>'+''.join('<th>'+esc(str(x))+'</th>'for x in head)+'</tr>'+''.join('<tr>'+''.join('<td>'+esc(str(x))+'</td>'for x in row)+'</tr>'for row in rows)+'</table>'
body='<div class="muted">ELEMENTS DH · 16 NOVEMBER 2026 · REVISED GT-FOCUSED STUDY</div><h1>Mathematics and complex layouts: does each corrector preserve the source?</h1><p class="lead">'+esc(lead)+'</p><nav><a href="output/pdf/report.pdf">PDF</a><a href="manager_brief.md">Manager brief</a><a href="review_cards.html">Review the 20 challenges</a><a href="calibration_cards.json">Owner judgments</a></nav>'
for k,(title,pp)in enumerate(sections):
 body+='<h2>'+esc(title)+'</h2>'+paras(pp)
 if k==1:body+='<img class="chart" src="human_judgments.png">'+table(['Card','Edition / scan','Provider','Judgment','Scope'],[(c['id'],c['edition']+' / '+str(c['page']),c['provider'],c['judgment'],c['judgment_scope'])for c in C])
 if k==2:body+='<img class="chart" src="inspection_status.png">'
body+='<h2>Your acceptance criteria</h2>'+table(['Feature','How it is scored'],rules)+'<h2>All seven owner-validated examples</h2>'
for c in C:
 ds=next(r['dataset_id']for r in json.loads((P/'server_rule_audit.json').read_text())if r['edition']==c['edition']);hub=f'https://euclides.huma-num.fr/hub/?datasetId={ds}&currentPageOrKey={c["page"]}&annotationTab=text';body+=f'<article><h3>{c["id"]} · {esc(c["provider"])} · {esc(c["edition"])} · scan {c["page"]}</h3><p><b>{esc(c["claim"])}</b></p><img class="scan" src="{c["crop"]}"><p>Owner judgment: <b>{esc(c["judgment"])}</b></p><p>{esc(c["judgment_scope"])}</p><a href="{hub}">Huma-Num</a> · <a href="{esc(c["artifact"])}">Saved historical output</a></article>'
(O/'report.html').write_text('<!doctype html><meta charset="utf-8"><title>Mathematics and layout versus ground truth</title><style>'+css+'</style><main>'+body+'</main>')
md=['# Mathematics and complex layouts versus ground truth','16 November 2026',lead]
for t,pp in sections:md+=['## '+t,*pp]
md+=['## Owner-validated cards']
for c in C:md += [f"### {c['id']} · {c['provider']} · {c['edition']} · scan {c['page']}",c['claim'],'Judgment: '+c['judgment'],'Scope: '+c['judgment_scope']]
(O/'report.md').write_text('\n\n'.join(md))
# Blind cards offer short verdicts, show exact artifacts, and export responses locally. No network submission.
packet='<h1>Mathematics / layout review cards</h1><p>Judge the AI text against the scan. You do not need to transcribe. Provider labels are withheld until you reveal provenance. “Right” means the displayed target features preserve meaning and required working; it does not certify the full page.</p><nav><a href="report.html">Report</a><button onclick="exportRatings()">Download my judgments</button><button onclick="showRatings()">Show judgments as text</button></nav><p class="muted">Selections are stored only in this browser and can be downloaded as JSON. Nothing is sent to a server.</p><textarea id="ratingsText" hidden></textarea>'
def short_excerpt(r,text):
 calcs=re.findall(r'\[Calculation\][\s\S]*?\[/Calculation\]',text)
 key=(r['edition'],r['page'])
 if key==('Lyon_1603',77):return '\n\n'.join(calcs[:2])
 if key==('Lyon_1603',31):return calcs[-1]
 if key in [('Lyon_1603',69),('Lyon_1603',67)]:
  a=text.find(calcs[0]);return text[a:text.find('\n## ',a+1)]
 if key==('Paris_1794',93):return next(p for p in text.split('\n\n')if p.startswith('Car le triangle'))
 if key==('Paris_1794',212):return next(p for p in text.split('\n\n')if p.startswith('si le côté'))
 if key==('Paris_1794',308):return text[text.rfind('[Footnote]'):]
 if key==('Paris_1794',191):return next(p for p in text.split('\n\n')if p.startswith('Ayant pris'))
 anchors={('Seville_1576',29):'Tireſe',('Seville_1576',187):'¶Sea que como toda',('Seville_1576',69):'¶Sea la linea recta. A B',('Seville_1576',233):'De el parallelogr',('Venice_1482',187):'## Pꝛopoſitio .103.',('Venice_1482',248):'## Propoſitio .15.',('Venice_1482',92):'## Propoſitio .4.',('Venice_1482',205):'## Propoſitio .27.',('Basel_1537',72):'CAMPANVS Si enim',('Basel_1537',61):'THEON ex Zamb.',('Basel_1537',159):'CAMPANVS.',('Basel_1537',366):'CAMPANVS.'}
 a=text.find(anchors.get(key,''));a=max(a,0);words=text[a:].split();return ' '.join(words[:140])+(' …'if len(words)>140 else'')
for r in R:
 text=(P/r['output_path']).read_text();parts=re.split(r'\n\s*\n',text)
 # Strip leading page furniture only. Full original text is kept in the expandable source panel.
 display=re.sub(r'<!--[^>]*-->','',short_excerpt(r,text))
 packet+=f'<article id="{r["id"]}"><h2>{r["id"]} · {esc(r["GT"]["kind"])}</h2><p><b>Target:</b> {esc(r["target"])}</p><div class="two"><img class="scan" loading="lazy" src="{r["crop_path"]}"><div><details open><summary>Short AI excerpt (judge only what is shown)</summary><pre>{esc(display)}</pre></details><details><summary>Show complete historical output</summary><pre>{esc(text)}</pre></details></div></div><div class="buttons"><button onclick="rate(\'{r["id"]}\',\'Right\')">Right</button><button onclick="rate(\'{r["id"]}\',\'Wrong\')">Wrong</button><button onclick="rate(\'{r["id"]}\',\'Cannot tell\')">Cannot tell</button></div><p id="status-{r["id"]}">Not yet rated</p><details><summary>Reveal reference notes and provenance after judging</summary><p>{esc(r["edition"])} · {r["page"]} · {esc(r["provider"])} · {esc(r["cohort"])}</p><p><b>Provisional assessment:</b> {esc(r["provisional_assessment"])}</p><p>{esc(r["assessment_basis"])}</p><pre>{esc(json.dumps(r["GT"],ensure_ascii=False,indent=2))}</pre><a href="../{r["output_path"]}">Historical output</a> · <a href="{r["image_url"]}">Full scan</a></details></article>'
js='''const KEY='elements-math-layout-gt-2026-11-16';let ratings={};try{ratings=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}function render(){Object.entries(ratings).forEach(([id,r])=>{let s=document.getElementById('status-'+id);if(s){s.textContent='Your judgment: '+r.judgment;document.getElementById(id).classList.add('rated')}})}function rate(id,judgment){ratings[id]={judgment,scope:'Displayed selected target only',recorded_at:new Date().toISOString()};try{localStorage.setItem(KEY,JSON.stringify(ratings))}catch(e){}render()}function showRatings(){let t=document.getElementById('ratingsText');t.hidden=false;t.value=JSON.stringify(ratings,null,2)}function exportRatings(){let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(ratings,null,2)],{type:'application/json'}));a.download='math-layout-gt-judgments.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}render();'''
(O/'review_cards.html').write_text('<!doctype html><meta charset="utf-8"><title>Blind mathematics and layout cards</title><style>'+css+'</style><main>'+packet+'</main><script>'+js+'</script>')
# Illustrated PDF.
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph,Table,TableStyle
from reportlab.lib.styles import ParagraphStyle
from PIL import Image
pdfmetrics.registerFont(TTFont('Body','/System/Library/Fonts/Supplemental/Arial Unicode.ttf'));pdfmetrics.registerFont(TTFont('Bold','/System/Library/Fonts/Supplemental/Arial Bold.ttf'))
W,H=842,595;M=40;Y=0;N=0;out=O/'output/pdf/report.pdf';out.parent.mkdir(parents=True,exist_ok=True);c=canvas.Canvas(str(out),pagesize=(W,H));c.setTitle('Mathematical and layout fidelity against ground truth');c.setAuthor('Elements DH GT audit')
styles={k:ParagraphStyle(k,fontName='Bold'if k=='h'else'Body',fontSize=s,leading=l,textColor=HexColor('#287987'if k=='h'else'#253947'))for k,s,l in [('p',11,16),('small',9.3,13),('h',15,19)]}
def page(title):
 global N,Y
 if N:c.showPage()
 N+=1;c.setFillColor(HexColor('#faf9f6'));c.rect(0,0,W,H,fill=1,stroke=0);c.setFillColor(HexColor('#287987'));c.setFont('Bold',8);c.drawString(M,H-29,'ELEMENTS DH · GROUND-TRUTH REVIEW · 16 NOVEMBER 2026');c.setFillColor(HexColor('#253947'));c.setFont('Bold',22);c.drawString(M,H-61,title);c.setStrokeColor(HexColor('#ccd9d3'));c.line(M,35,W-M,35);c.setFillColor(HexColor('#687b81'));c.setFont('Body',8);c.drawString(M,21,'Against each edition’s own scan · Scoped checks, not whole-page accuracy');c.drawRightString(W-M,21,str(N));Y=H-86

def para(t,style='p'):
 global Y
 q=Paragraph(escape(t.replace('⚡⚡⚡','three identical lightning symbols').replace('—',' - ').replace('–','-').replace('‑','-')),styles[style]);_,h=q.wrap(W-2*M,1000)
 if Y-h<45:raise ValueError(f'Overflow page {N}: {t[:60]} Y={Y},h={h}')
 q.drawOn(c,M,Y-h);Y-=h+9

def pic(path,maxh=210,maxw=700):
 global Y
 im=Image.open(O/path);h=min(maxh,maxw*im.height/im.width);w=h*im.width/im.height;c.drawImage(str(O/path),M,Y-h,width=w,height=h);Y-=h+9

def tbl(head,rows,widths):
 global Y
 cells=[[Paragraph(escape(str(x).replace('—',' - ').replace('–','-').replace('‑','-')),styles['small'])for x in row]for row in [head]+list(rows)];t=Table(cells,colWidths=widths);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HexColor('#e5efea')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.3,HexColor('#cbd8d2')),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]));_,h=t.wrap(W-2*M,1000)
 if Y-h<45:raise ValueError(f'Table overflow {N}')
 t.drawOn(c,M,Y-h);Y-=h+12
def source_link(x):
 global Y
 ds=next(a['dataset_id']for a in json.loads((P/'server_rule_audit.json').read_text())if a['edition']==x['edition']);url=f"https://euclides.huma-num.fr/hub/?datasetId={ds}&currentPageOrKey={x['page']}&annotationTab=text"
 q=Paragraph(f'<link href="{url.replace("&","&amp;")}" color="#287987">Open Huma-Num scan {x["page"]}</link> · Historical artifact and full scope are linked in report.html.',styles['small']);_,h=q.wrap(W-2*M,100);q.drawOn(c,M,Y-h);Y-=h+9
page('Do the correctors preserve mathematics and complex layouts?');para(lead)
for p in sections[0][1]:para(p)
para('Owner-validated examples: two material failures, five accepted readings. Separate challenge screen: 60 images, 20 selected regions, 16 in the primary cohort. These are limited observational findings—not a provider-wide error-rate estimate.')
page('Seven judgments against the printed source')
tbl(['Card','Provider / edition','Owner judgment','What was checked'],[(x['id'],x['provider']+' / '+x['edition'],x['judgment'],x['category'])for x in C],[45,230,225,262]);para(sections[1][1][-1]);para('Provider labels were withheld on the questions. Each judgment applies only to the shown claim. Positive acceptance of two terms or a table representation does not certify every symbol on that page.',style='small')
page('The separate image-selected challenge sample');pic('inspection_status.png',maxh=245)
for p in [sections[2][1][0],sections[2][1][2],sections[2][1][3]]:para(p)
page('Confirmed failures: symbols and missing mathematical working')
for cid in ['A','E']:
 x=next(x for x in C if x['id']==cid);para(x['provider']+' · '+x['edition'].replace('_',' ')+f' · scan {x["page"]}',style='h');para(x['claim']);pic(x['crop'],maxh=100,maxw=660);para('Owner judgment: '+x['judgment']+'. Scope: '+x['judgment_scope']+'.',style='small');source_link(x)
page('Difficult notation can also be transcribed correctly')
x=next(x for x in C if x['id']=='C');para('OpenAI · Lyon 1603 · scan 25',style='h');para(x['claim']);pic('cards/C_detail.png',maxh=115,maxw=680);para('Owner judgment: Right. This validates only the displayed two terms—not all the terms or calculation streams in the crop.',style='small');source_link(x);para('Scoped image check · OpenAI · Lyon 1603, scan 69: the checked numerical table remains separate from the explanatory prose. The first G6 cell is faint; this is provisional, not owner-certified.',style='small');pic('cards/numeric_table_detail.png',maxh=150,maxw=500)
page('Fable: accepted table grouping and named historical signs')
for cid in ['B','G']:
 x=next(x for x in C if x['id']==cid);para(x['edition'].replace('_',' ')+f' · scan {x["page"]} · '+x['category'],style='h');para(x['claim']);pic(x['crop'],maxh=100,maxw=680);para('Owner judgment: '+x['judgment']+'.',style='small');source_link(x)
para('These Basel artifacts are explicitly unedited Fable output, but historical execution settings are unknown; they belong to the sensitivity evidence.',style='small')
page('Fable: source fidelity in mathematical labels')
for cid in ['D','F']:
 x=next(x for x in C if x['id']==cid);para(x['edition'].replace('_',' ')+f' · scan {x["page"]}',style='h');para(x['claim']);pic(x['crop'],maxh=100,maxw=680);para('Owner judgment: Right. '+x['judgment_scope']+'.',style='small');source_link(x)
para('Do not replace the printed segment merely because a different segment seems mathematically expected. The transcription target is the source edition.',style='small')
page('Fable: mathematical text around a large diagram')
para('Scoped image check · Seville 1576, scan 69',style='h');pic('cards/square_wrap_detail.png',maxh=210,maxw=650)
for p in sections[3][1][2:]:para(p)
para('Primary individual-page artifacts: OpenAI has six scoped passes, one material failure and one partial check; Fable has six scoped passes and two partial checks. The failures, unknowns, easier controls and differing challenge types prevent a provider-wide accuracy interpretation.',style='small')
page('Your ground-truth acceptance rules');tbl(['Feature','Decision rule'],rules,[225,537]);para('The rule is material preservation, not visual identity. Missing mathematical working is material even when the final answer is equivalent. Source printer’s errors and unfamiliar notation should not be silently “corrected” by the evaluator.',style='small')
page('What this says about the Fable hypothesis')
for p in sections[4][1]:para(p)
page('Limits, provenance and reproducibility')
for p in sections[5][1]:para(p)
para('Files: report.html, review_cards.html, calibration_cards.json, screening_classification.json, selected_challenges.json, provisional_image_gt.json, challenge_assessments.json, challenge_summary.json. The complete outputs and source hashes are retained; the review HTML lets the owner submit right/wrong/uncertain judgments without transcribing.',style='small')
c.save();print('PDF pages',N,'path',out)

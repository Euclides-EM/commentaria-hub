from pathlib import Path
import json,html,re,hashlib
from xml.sax.saxutils import escape
O=Path(__file__).resolve().parents[1];S=json.loads((O/'analysis_summary.json').read_text());E=json.loads((O/'edition_results.json').read_text());R=json.loads((O/'window_scores.json').read_text());I=json.loads((O/'output_inventory.json').read_text());C=json.loads((O/'review_cases.json').read_text());V=json.loads((O/'venice_anchor_scores.json').read_text());A=json.loads((O/'server_rule_audit.json').read_text());esc=html.escape
lead='Fable’s later Venice workflow clearly improves the inspected examples. The available evidence does not establish that Fable is generally a much better corrector than OpenAI, or quantify a provider-wide quality premium.'
sections=[
('What the evidence supports',[
lead,
'The closest available check of untouched outputs contains 14 short prose excerpts from four editions: Fable has zero normalized edits in 845 reference characters across eight excerpts; OpenAI has zero in 569 characters across six excerpts. Both perform well in these selected passages. This is a ceiling in a small, readable-prose sample, not evidence of equal whole-page accuracy.',
'An extended comparison adds first-import artifacts whose pre-import curation is unknown: 29 excerpts on 26 scan pages across seven editions. Fable has 0 edits / 1,185 characters; OpenAI has 1 / 1,513. The single OpenAI discrepancy is a verb-form difference. That tiny observed difference cannot support “Fable is much better”. Including five deliberately selected control excerpts changes the totals to 3 / 1,470 for Fable and 1 / 1,616 for OpenAI; the extra Fable differences concern a historical numeral shape and abbreviation. The apparent ranking is therefore sensitive to what gets counted.',
'Consequential failures sit outside these reassuring prose totals. One saved Codex output reads a printed 4 as ¼ in a calculation. Conversely, a Fable round repairs a wrong geometric label. The decision should be based on omitted reasoning, wrong quantities and identifiers, and review effort—not fluent appearance or XML differences.',
'Funding recommendation: retain OpenAI as an eligible option for individually processed pages; reserve Fable for demonstrably failed workflows and cases where scan review finds a material advantage. Do not promise a universal Fable accuracy gain, or a Greek-specific provider advantage, from this evidence.'
]),
('Recovering who produced what',[
'Following the suggested audit, all 28 cost-study datasets were checked through the public Huma-Num annotation API. No examined applied rule identifies Fable, Codex, OpenAI or an LLM correction run. The histories contain OCR, detection, segmentation and layout operations. This is an absence in the public histories inspected on 15 November, not proof that private server logs never recorded the runs.',
'Git is more informative. Nine historical snapshots preserve 3,116 numbered page artifacts across eight edition keys, including both Venice runs. This is an inventory of saved files, not a count of correct pages, unique facsimile images or chargeable requests. Basel’s original import has 602 numbered files against today’s 599 scan images; the four scored pages were individually aligned to the current images.',
'Three evidence levels remain separate. Raw: archived round-01 outputs, or Basel’s commit explicitly saying “purely what I got from Fable, no edits yet”. First import: the earliest relevant committed transcription, potentially edited before commit. Current edition: useful for navigation and context, but not counted as untouched model output.',
'Import/status joins were also inspected for 13 mixed editions, including Oxford, The Hague and Strasbourg 1566. They do not resolve individual-page attribution. Oxford’s import already contains the combined Codex/Fable usage record; The Hague’s import already reports both providers “in parts”. Requests and completion progress do not establish which numbered pages belong to each provider. No page was allocated by writing style, file order or request-count arithmetic.',
'“Fable” and “GPT-5.6 Sol” are the project’s recorded historical labels. Exact underlying model versions, prompts, image resolutions, retry policies and settings are incompletely preserved. The result concerns these recorded workflows, not every model offered by either vendor.'
]),
('The quantitative comparison',[
'The raw comparison uses Basel 1537 and Seville 1576 for Fable, and Lyon 1603 and Paris 1794 for OpenAI. Basel has explicit unedited-output provenance but its execution settings are unknown. Other raw artifacts are saved first rounds; a round-01 response is not necessarily the final response after retries or later rounds.',
'Latin gives 0 / 418 normalized edits for Fable’s Basel excerpts and 0 / 230 for OpenAI’s Lyon excerpts. French gives 0 / 340 for the Fable-associated Paris 1685 first import and 0 / 339 for the raw OpenAI Paris 1794 excerpts. These are comparisons within language, across different editions and centuries. Spanish supplies Fable-only evidence. Greek supplies OpenAI-associated first-import evidence, with no securely attributed Fable counterpart.',
'The extended table below excludes deliberately selected confidence controls. It includes seven excerpts on four Paris 1814 volume-one pages because the selected images contain multiple languages. Those excerpts are not independent pages. Neither characters nor excerpts are independent experimental units; no character-level significance test, provider odds ratio or falsely precise confidence interval is reported.',
'The prose metric deliberately suppresses whitespace, punctuation, case, most diacritics, long-s and common ligature variants. It retains normalized letters, digits and selected mathematical symbols. Thus zero edits means agreement under this content-oriented normalization, not diplomatic transcription perfection. The method can miss accents, spatial calculations, omitted text outside the window and falsely inserted text elsewhere.'
]),
('Can language, date or scan quality explain a provider difference?',[
'The observed corpus cannot separate a general provider effect from edition difficulty. Each edition’s attributed cohort has only one provider. Latin dates differ substantially between Basel 1537 and Lyon 1603; the French comparison is Paris 1685 versus 1794. Spanish has no OpenAI counterpart. Greek has no confidently assigned Fable-only cohort. A multivariable regression on these few, nearly error-free windows would create precision rather than identify the answer.',
'Greek is still a strong reason to budget for correction in the earlier value study. That does not identify the better provider. The present study finds accurate Greek propositions in OpenAI-associated first imports for Strasbourg 1564 and Paris 1814 volume one, but cannot rule out pre-import human edits. These examples justify examining OpenAI output rather than assuming it unusable; they do not prove raw-model parity in Greek.',
'The earlier scan-quality pilot can help prioritize inspection, but cannot repair this design. An edition-level image-quality score is also entangled with provider, OCR model, typeface, script and era. With only two raw editions per provider, no defensible adjusted “Fable advantage after controlling for scan quality” is estimable.',
'Other likely influences deserve equal attention: execution mode; prompt and model version; OCR candidates and their block order; page density and mathematical notation; whether the image was supplied at sufficient resolution; retries; and human curation. Confidence belongs to the OCR system and does not measure the LLM’s fidelity. None of these factors is held constant here.'
]),
('Venice: an existing same-page comparison, with an important confound',[
'Git preserves Venice 1482’s September OpenAI directory output and its October Fable page-by-page first-round output. The earlier status explicitly records provider codex, model gpt-5.6-sol, execution_mode directory, 284 pages and one request. The later status records 284 Fable requests; its saved round files document the replacement run. No new experiment or paid correction run was launched.',
'Six small, readable anchors were selected after inspecting differences in the six previously sampled crop regions. Four come from the previous probability page sample; one is a low-confidence challenge and one a high-confidence control. They contain 21 normalized edits in the earlier output and zero in the later output. These are diagnostic anchors selected because they expose repairs—not a representative CER estimate or a “100% better” result.',
'The important repairs include k.c replacing a wrong R.c on scan 100, restoration of 72 bases on scan 234, and restoration of definition 16 from the garbled “is” on scan 109. The other inspected anchors repair ordinary words or geometric identifiers. This supports replacing this particular failed directory workflow.',
'Provider and execution mode changed together; so did date, and potentially prompt, model version, OCR candidates and context. The later run may also have had access to an earlier transcription. Therefore Venice estimates a workflow contrast, not a model-only treatment effect. It does not show that page-by-page Fable would beat page-by-page OpenAI on these images.'
]),
('What would justify paying more?',[
'The previous cost report’s historical typical planning values were about $0.125 per scan image for OpenAI and $0.381 for Fable. These are cross-edition planning summaries, not a matched quote, current vendor pricing, or the observed cost of the examples here. Used only as an illustration, the $0.255 premium is about $128 for a 500-image edition.',
'At an assumed reviewer rate of $30/hour, that premium breaks even if Fable saves about 31 seconds of review per image. At $20/hour it is 46 seconds; at $50/hour it is 18 seconds. This calculation assumes equal coverage and counts only machine price versus review time. A consequential mathematical error may have value beyond a simple time saving, but the present study does not estimate that value.',
'An economical operational choice is to inspect the existing output first, use individually processed OpenAI output where it is adequate, and pay for Fable replacement where examples demonstrate material failures or where a failed bulk workflow must be replaced. A Fable-first option for difficult pages remains a plausible policy, not a validated optimum or a guaranteed saving.',
'For the next already-funded production jobs, retain provider, exact model, execution mode, prompt revision, image/input hashes and all raw rounds per page. Record substantive review corrections and review time. This adds auditability without requiring a separate paid head-to-head experiment. Natural retries and replacements can then provide better matched evidence.',
'For management: “We have strong examples that a carefully run correction workflow matters. We have not yet established that Fable deserves its premium on every edition. We can justify targeted Fable use and mathematical review now, while measuring the premium on future production work.”'
]),
('Methods, exclusions and limits',[
'Data collection began 15 November 2026; report completed 16 November. Existing outputs were read from Git and Huma-Num public metadata. No correction requests were submitted to Fable, OpenAI or the Huma-Num Ollama service. Source snapshots, URLs, full output inventories and SHA-256 hashes accompany this report.',
'New image sampling: Basel 1537, Paris 1794, Strasbourg 1564 and Paris 1814 volume one each contribute one seeded page per page-index quarter, with covers/ends restricted by the recorded range. Seed: provider-quality-2026-11-15:<edition>. Readable central prose excerpts were chosen from the images before opening the model output; extra language windows were taken on selected multilingual pages. The full 16-page manifest is retained. Paris 1794 scan 403 is a diagram plate and is excluded from prose scoring, without replacing it.',
'Reused excerpts: the previous study’s image references for sole-provider Lyon 1603, Seville 1576 and Paris 1685 were rescored against historical artifacts, rather than copied from current-edition scores. Its probability selection and confidence controls remain labeled. Lyon scan 64’s complex calculation and scan 88’s historical notation remain outside prose scoring. The scan-64 severe error is retained as a qualitative case. Difficult Venice abbreviations remain excluded from broad prose CER; the new narrow anchors are explicitly post-hoc diagnostics.',
'Normalization and matching: NFKD decomposition removes combining marks before case folding, long-s becomes s, ae/oe ligatures expand, and ordinary spacing/punctuation is ignored. Exact semiglobal Levenshtein matching aligns each complete normalized reference to the best substring on the model page; unmatched page prefix/suffix is free. This can select a repeated passage and is optimistic about local placement. It is not a page completeness or hallucination metric. Diagram descriptions, editorial metadata and non-core zones are removed for scoring.',
'All references and case judgments were produced by this assistant, unblinded, without independent expert validation. Disagreements prompted image rechecks; six reference/representation revisions are recorded. Greek abbreviation expansion and glyph normalization are scoring choices only: source transcriptions were not edited. Edition selection, readable-window exclusions and lack of a second reader can bias results toward easy material.',
'No causal provider effect, general error-rate ratio, per-edition accuracy guarantee, Greek-specific winner or language/date/scan-quality interaction is established. The useful output is an auditable observational pilot, several substantive historical examples, and a narrower funding claim.'
])]
# Manager brief and portable Markdown report.
brief='''# Does Fable justify its quality premium?\n\n**The evidence supports targeted Fable use, but does not establish that Fable is generally much better than OpenAI.**\n\nWe recovered original outputs and checked scan images, rather than comparing today’s human-curated editions. Fourteen short prose excerpts from four editions provide the strongest raw-output comparison: Fable has **0 normalized edits in 845 reference characters**, and OpenAI **0 in 569**. These small, readable excerpts cannot measure whole-page accuracy.\n\nAn extended analysis covers 29 excerpts on 26 pages across seven editions. It finds 0/1,185 edits for Fable-associated outputs and 1/1,513 for OpenAI-associated outputs; some are first imports that may already contain human edits. This tiny difference cannot establish a provider advantage. Including deliberately selected controls changes the numerical ordering.\n\nThe strongest positive Fable evidence is **Venice 1482**. An existing September OpenAI directory run and October Fable page-by-page rerun cover the same images. Six post-hoc diagnostic anchors contain 21 normalized edits in the earlier output and none in the later output. Repairs include a geometric point, the number **72**, and definition **16**. This is a clear improvement in that workflow; provider and execution mode changed together, so it is not a fair model-only comparison.\n\nMathematical review remains necessary. A raw OpenAI output changes a printed **4 to ¼** in Lyon 1603. A raw Fable output repairs **BO to BD** in Seville 1576. These examples establish real risks and benefits, not their frequency.\n\n**Greek remains important for correction, but we cannot name the better provider for it.** OpenAI-associated first imports contain accurate Greek excerpts; no securely attributed Fable Greek comparison is available. Mixed-edition page attribution could not be recovered from public applied rules or the examined Git/status records.\n\nFor funding, retain OpenAI as an eligible option, inspect existing output, and reserve Fable for demonstrated failures or high-risk work where review supports its value. The previous cost report’s historical typical values imply an illustrative Fable premium of about **$128 per 500 images**. At $30/hour, saving roughly **31 seconds of review per image** would cover that premium. The study does not establish that this saving occurs.\n\nNext, preserve per-page provenance and review effort in already-funded production jobs. No new paid correction experiment was run for this report.\n\nThe full report contains graphs, nine image-backed examples, Huma-Num links and historical source links. The review page exposes all 34 scored excerpts, controls and six Venice anchors. References are unblinded assistant readings, not expert gold.\n'''
(O/'manager_brief.md').write_text(brief)
md=['# Is Fable a better transcription corrector?','15–16 November 2026','**'+lead+'**']
for title,pp in sections:md+=['## '+title,*pp]
md+=['## Extended excerpt results','| Edition | Provider | Evidence | Excerpts | Characters | Edits |','|---|---|---|---:|---:|---:|']
for e in E:md.append(f"| {e['edition']} | {e['provider']} | {e['tier']} | {e['windows']} | {e['characters']} | {e['edits']} |")
for c in C:md+=['## '+c['title'],c['conclusion'],c['detail'],f"[Huma-Num scan {c['page']}]({c['hub_url']})",f"![Scan detail]({c['crop']})"]
(O/'report.md').write_text('\n\n'.join(md))
css='''body{margin:0;background:#faf9f6;color:#243746;font:17px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}main{max-width:1080px;margin:auto;padding:48px 34px}h1{font-size:48px;line-height:1.12}h2{font-size:29px;border-top:2px solid #d4ddda;padding-top:25px;margin-top:48px}h3{font-size:23px;line-height:1.3}a{color:#246c7b}p{max-width:1000px}.eyebrow,.muted{color:#687780;font-size:13px}.lead{font-size:23px;color:#246c7b}nav{background:#e7efec;padding:18px;display:flex;gap:18px;flex-wrap:wrap}table{border-collapse:collapse;width:100%;font-size:14px}td,th{padding:10px;border-bottom:1px solid #ccd8d5;text-align:left}th{background:#e7efec}img.chart{width:100%;max-height:550px;object-fit:contain}article,details{background:white;border:1px solid #d4ddda;padding:22px;margin:24px 0;break-inside:avoid}.evidence{max-width:100%;max-height:370px;display:block;margin:18px auto}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.55 Georgia,serif;max-height:500px;overflow:auto}summary{cursor:pointer;font-weight:600}.tag{display:inline-block;background:#e7efec;padding:4px 10px;margin-right:10px}.two{display:grid;grid-template-columns:1fr 1fr;gap:20px}@media(max-width:700px){main{padding:20px}h1{font-size:34px}.two{display:block}}@media print{nav{display:none}h2{break-before:page}}'''
def table(head,rows):return '<table><thead><tr>'+''.join('<th>'+esc(str(h))+'</th>'for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(str(x))+'</td>'for x in r)+'</tr>'for r in rows)+'</tbody></table>'
def paras(pp):return ''.join('<p>'+esc(p)+'</p>'for p in pp)
body='<div class="eyebrow">ELEMENTS DH · OBSERVATIONAL QUALITY AUDIT · 15–16 NOVEMBER 2026</div><h1>Is Fable a better transcription corrector?</h1><p class="lead">'+esc(lead)+'</p><nav><a href="output/pdf/report.pdf">Illustrated PDF</a><a href="manager_brief.md">Manager brief</a><a href="review_packet.html">Inspect every excerpt</a><a href="README.md">Methods and rebuild</a></nav>'
charts={2:'coverage.png',3:'cohort_map.png',4:'venice_anchors.png',5:'break_even.png'}
for k,(title,pp)in enumerate(sections):
 body+='<section><h2>'+esc(title)+'</h2>'+paras(pp)
 if k in charts:body+='<img class="chart" src="figures/'+charts[k]+'">'
 if k==1:body+=table(['Edition / run','Provider','Artifacts','Evidence'],[(i['edition']+' / '+i['commit'][:9],i['provider'],i['pages'],i['basis'])for i in I])
 if k==2:body+=table(['Edition','Provider','Evidence','Excerpts','Characters','Edits'],[(e['edition'],e['provider'],e['tier'],e['windows'],e['characters'],e['edits'])for e in E])
 if k==4:body+=table(['Scan','Substantive/recognition issue','Earlier edits','Later edits'],[(v['page'],v['issue'],v['OpenAI_directory']['errors'],v['Fable_page']['errors'])for v in V])
 body+='</section>'
body+='<h2>Image-backed examples</h2><p>Huma-Num links show today’s edition. Choose Source = edition or annotation in the viewer. Historical-output links below preserve the actual artifact scored here; current edition text may have changed.</p>'
for c in C:
 body+='<article><div class="eyebrow">'+esc(c['edition'])+' · SCAN '+str(c['page'])+'</div><h3>'+esc(c['title'])+'</h3><p><b>'+esc(c['conclusion'])+'</b></p><img class="evidence" src="'+c['crop']+'"><p>'+esc(c['detail'])+'</p><p><a href="'+c['hub_url']+'">Open Huma-Num</a> · <a href="'+c['output']+'">Saved historical output</a></p></article>'
(O/'report.html').write_text('<!doctype html><meta charset="utf-8"><title>Is Fable a better transcription corrector?</title><style>'+css+'</style><main>'+body+'</main>')
packet='<h1>Inspect the quality evidence</h1><p>34 scored windows on 31 pages across seven editions, plus six Venice diagnostic anchors. Twenty-nine windows on 26 pages form the extended comparison; five are deliberately selected confidence controls. References and matching are unblinded and locally optimistic. No whole-page accuracy is inferred.</p><nav><a href="report.html">Report</a><a href="inputs/new_exclusions.json">New exclusion</a><a href="reference_revision_log.json">Reference revisions</a><a href="mixed_attribution_audit.json">Mixed-provider audit</a><a href="server_rule_audit.json">Server audit</a></nav>'
for r in R:
 packet+='<details><summary>'+esc(f"{r['edition']} · {r['page']} · {r['language']} · {r['provider']} · {r['tier']} · {r['score']['errors']} edits / {r['characters']} chars")+'</summary><p>'+esc(r['selection'])+'</p><img class="evidence" loading="lazy" src="'+r['crop']+'"><h3>Image-derived reference</h3><pre>'+esc(r['reference'])+'</pre><h3>Best matched normalized model text</h3><pre>'+esc(r['score']['matched_normalized'])+'</pre><p><a href="'+r['hub_url']+'">Huma-Num</a> · <a href="'+r['image_url']+'">Public image</a> · <a href="'+r['source_path']+'">Saved artifact</a></p><p class="muted">Commit '+esc(r['commit'])+' · '+esc(r['reference_status'])+'</p><h3>Full historical output</h3><pre>'+esc((O/r['source_path']).read_text())+'</pre></details>'
for r in V:
 crop=f'review/venice_anchor_{r["page"]}.png';src=O.parent/'value_study_2026-11-14/reference_windows'/f'Venice_1482_{r["page"]:04}.png';(O/crop).write_bytes(src.read_bytes());packet+='<details><summary>Venice '+str(r['page'])+' · diagnostic anchor</summary><p>'+esc(r['selection'])+'</p><img class="evidence" src="'+crop+'"><pre>'+esc(r['reference'])+'</pre><p>'+esc(r['issue'])+'</p><div class="two">'
 for label,d in [('OpenAI directory','openai_028e6481c'),('Fable page-by-page','fable_f0a68e97e')]:packet+='<div><h3>'+label+'</h3><pre>'+esc((O/'data/Venice_1482'/d/f'page-{r["page"]:04}.md').read_text())+'</pre></div>'
 packet+='</div></details>'
(O/'review_packet.html').write_text('<!doctype html><meta charset="utf-8"><title>Provider quality evidence</title><style>'+css+'</style><main>'+packet+'</main>')
# PDF with explicit page composition; all dimensions verified after rendering.
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph,Table,TableStyle
from reportlab.lib.styles import ParagraphStyle
from PIL import Image
font='/System/Library/Fonts/Supplemental/Arial Unicode.ttf';pdfmetrics.registerFont(TTFont('Body',font));pdfmetrics.registerFont(TTFont('Bold','/System/Library/Fonts/Supplemental/Arial Bold.ttf'))
W,H=842,595;M=40;Y=0;N=0;styles={'p':ParagraphStyle('p',fontName='Body',fontSize=10.6,leading=15,textColor=HexColor('#243746'),spaceAfter=8),'small':ParagraphStyle('small',fontName='Body',fontSize=8.7,leading=12,textColor=HexColor('#526775')),'h':ParagraphStyle('h',fontName='Bold',fontSize=16,leading=20,textColor=HexColor('#287987'))}
output=O/'output/pdf/report.pdf';output.parent.mkdir(parents=True,exist_ok=True);c=canvas.Canvas(str(output),pagesize=(W,H));c.setTitle('Is Fable a better transcription corrector?');c.setAuthor('Elements DH research audit')
def page(title,kicker='OBSERVATIONAL AUDIT · 15–16 NOVEMBER 2026'):
 global Y,N
 if N:c.showPage()
 N+=1;c.setFillColor(HexColor('#faf9f6'));c.rect(0,0,W,H,fill=1,stroke=0);c.setFillColor(HexColor('#287987'));c.setFont('Bold',8);c.drawString(M,H-30,kicker);c.setFillColor(HexColor('#243746'));c.setFont('Bold',23);c.drawString(M,H-62,title);c.setStrokeColor(HexColor('#cbd8d3'));c.line(M,35,W-M,35);c.setFont('Body',8);c.setFillColor(HexColor('#657780'));c.drawString(M,21,'Elements DH · Provider quality · Short image checks, not whole-page accuracy');c.drawRightString(W-M,21,str(N));Y=H-86

def para(text,w=None,x=M,style='p'):
 global Y
 p=Paragraph(escape(text),styles[style]);ww=w or W-2*M;_,h=p.wrap(ww,1000)
 if Y-h<44:raise RuntimeError(f'Overflow page {N}: {Y} - {h}: {text[:60]}')
 p.drawOn(c,x,Y-h);Y-=h+9

def chart(name,width=680,maxh=280):
 global Y
 p=O/'figures'/name;im=Image.open(p);h=min(maxh,width*im.height/im.width);w=h*im.width/im.height;c.drawImage(str(p),(W-w)/2,Y-h,width=w,height=h);Y-=h+10

def pdf_table(head,rows,widths):
 global Y
 data=[[Paragraph(escape(str(x)),styles['small'])for x in head]]+[[Paragraph(escape(str(x)),styles['small'])for x in r]for r in rows];t=Table(data,colWidths=widths,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HexColor('#e3ede8')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.35,HexColor('#ccd8d3')),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]));ww,hh=t.wrap(W-2*M,1000)
 if Y-hh<44:raise RuntimeError(f'Table overflow page {N}: {hh},Y={Y}')
 t.drawOn(c,M,Y-hh);Y-=hh+12
page('Is Fable a better transcription corrector?')
for p in sections[0][1]:para(p)
page('What can be attributed to a provider?')
for p in [sections[1][1][0],sections[1][1][2],sections[1][1][3]]:para(p)
para('Git preserves 3,116 numbered artifacts across nine snapshots; these are not unique scan counts. Fable and GPT-5.6 Sol are recorded project labels. Exact underlying model versions and historical settings are incompletely preserved.',style='small')
pdf_table(['Historical artifact','Provider','Files','Evidence'],[(i['edition']+' · '+i['commit'][:9],i['provider'],i['pages'],'Raw round'if i['filename']=='round-01.md'else'Explicitly unedited'if i['edition']=='Basel_1537'else'First import')for i in I],[260,85,55,362])
page('Short prose checks: no broad superiority signal')
pdf_table(['Edition','Provider','Evidence','Excerpts','Characters','Edits'],[(e['edition'],e['provider'],e['tier'],e['windows'],e['characters'],e['edits'])for e in E],[190,90,130,85,145,122])
para('Extended comparison, excluding deliberately selected confidence controls. Raw-only totals: Fable 0 / 845 characters; OpenAI 0 / 569. Basel’s raw provenance is explicit, but its original execution mode is unknown. Multiple language excerpts can share one scan image.',style='small')
chart('coverage.png',maxh=210)
page('The main confounds cannot be adjusted away')
chart('cohort_map.png',maxh=245)
for p in [sections[3][1][0],sections[3][1][1],sections[3][1][3]]:para(p)
page('Venice: strong workflow improvement, confounded model effect')
chart('venice_anchors.png',maxh=235)
for p in [sections[4][1][0],sections[4][1][1],sections[4][1][3]]:para(p)
# Five illustrated evidence pages, two cases each.
for start in range(0,len(C),2):
 page('Evidence from the facsimiles',f'IMAGE-BACKED EXAMPLES {start+1}–{min(start+2,len(C))} · HISTORICAL OUTPUTS')
 for cc in C[start:start+2]:
  para(cc['edition'].replace('_',' ')+f" · scan {cc['page']} · "+cc['title'],style='h');para(cc['conclusion'])
  im=Image.open(O/cc['crop']);hh=min(92,650*im.height/im.width);ww=hh*im.width/im.height;c.drawImage(str(O/cc['crop']),M,Y-hh,width=ww,height=hh);Y-=hh+7;para(cc['detail'],style='small')
  link=f'<link href="{escape(cc["hub_url"])}" color="#287987">Huma-Num current scan and edition</link> · <link href="https://github.com/MiaMish/elements-dh/blob/{next(i["commit"]for i in I if any(a["path"]==cc["output"]for a in i["outputs"]))}/{next(a["git_path"]for i in I for a in i["outputs"]if a["path"]==cc["output"])}" color="#287987">Historical Git artifact</link>'
  p=Paragraph(link,styles['small']);_,hh=p.wrap(W-2*M,100);p.drawOn(c,M,Y-hh);Y-=hh+17
page('When might a quality premium pay for itself?')
chart('break_even.png',maxh=235)
for p in [sections[5][1][0],sections[5][1][1],sections[5][1][2]]:para(p)
page('Methods, exclusions and practical limits')
for p in sections[6][1]:para(p)
para('Full sources and every scored excerpt: report.html, review_packet.html, window_scores.json, output_inventory.json, mixed_attribution_audit.json and reference_revision_log.json. Rebuild instructions and source hashes are in README.md and evidence_sha256.json.',style='small')
c.save();print('PDF pages',N,'output',output)

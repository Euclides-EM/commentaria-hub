from pathlib import Path
import json,re
from text_metrics import norm,mdcore,match
O=Path(__file__).resolve().parents[1];rr=json.loads((O/'inputs/venice_diagnostic_anchors.json').read_text())
for r in rr:
 for p,d in [('OpenAI_directory','openai_028e6481c'),('Fable_page','fable_f0a68e97e')]:
  s=(O/'data/Venice_1482'/d/f"page-{r['page']:04}.md").read_text();r[p]=match(norm(r['reference']),norm(mdcore(s)))
 print(r['page'],r['OpenAI_directory']['errors'],r['Fable_page']['errors'])
(O/'venice_anchor_scores.json').write_text(json.dumps(rr,ensure_ascii=False,indent=2))

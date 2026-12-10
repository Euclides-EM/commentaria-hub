from pathlib import Path
import json
from PIL import Image
O=Path(__file__).resolve().parent;rr=json.loads((O/'selected_challenges.json').read_text());ranges={'Lyon_1603':{77:(.08,.42),31:(.58,.94),69:(.05,.3),67:(.15,.44)},'Paris_1794':{93:(.46,.7),212:(.07,.28),308:(.68,.86),191:(.1,.32)},'Seville_1576':{29:(.13,.65),187:(.4,.77),69:(.22,.76),233:(.15,.7)},'Venice_1482':{187:(.1,.4),248:(.43,.68),92:(.12,.43),205:(.43,.69)},'Basel_1537':{72:(.1,.43),61:(.4,.75),159:(.1,.57),366:(.1,.54)}}
(O/'challenge_crops').mkdir(exist_ok=True)
for r in rr:
 im=Image.open(O/r['image_path']);w,h=im.size;lo,hi=ranges[r['edition']][r['page']];box=(0,int(h*lo),w,int(h*hi));p=O/'challenge_crops'/f"{r['edition']}_{r['page']:04}.png";im.crop(box).save(p);r['crop_path']=str(p.relative_to(O));r['crop_box']=box
(O/'selected_challenges.json').write_text(json.dumps(rr,indent=2))

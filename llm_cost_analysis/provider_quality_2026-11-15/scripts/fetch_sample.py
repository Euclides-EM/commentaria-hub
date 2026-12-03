from pathlib import Path
import json,random,urllib.request,concurrent.futures,shutil
from PIL import Image
O=Path(__file__).resolve().parents[1];API='https://euclides.huma-num.fr/commentaria/api/v1';spec=[('Basel_1537','ds_yp3x8a',599),('Paris_1794','ds_fcnxho',419),('Strasbourg_1564','ds_ypncw4',221),('Paris_1814_vol1','ds_mz3oph',577)]
manifest=[]
for e,ds,n in spec:
 rng=random.Random('provider-quality-2026-11-15:'+e)
 for q in range(4):
  lo=max(12,1+q*n//4);hi=min(n-10,(q+1)*n//4);page=rng.randint(lo,hi)
  manifest.append(dict(edition=e,dataset_id=ds,page=page,quarter=q+1,selection='Seeded quarter sample; first two complete main-text lines beginning at or below 45% image height; both columns if bilingual',image_url=f'{API}/datasets/{ds}/images/{page}?variant=preview'))
def fetch(r):
 folder=O/'data'/r['edition']/f"page-{r['page']:04}";folder.mkdir(exist_ok=True);p=folder/'image.jpg'
 if not p.exists():
  with urllib.request.urlopen(r['image_url'],timeout=60)as f:p.write_bytes(f.read())
 im=Image.open(p);w,h=im.size;box=(int(w*.04),int(h*.41),int(w*.96),int(h*.64));im.crop(box).save(folder/'reference_crop.png');r.update(image_path=str(p.relative_to(O)),crop=str((folder/'reference_crop.png').relative_to(O)),crop_box=box,image_size=[w,h]);print(r['edition'],r['page'],flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=5)as pool:list(pool.map(fetch,manifest))
(O/'new_sample_manifest.json').write_text(json.dumps(manifest,indent=2))

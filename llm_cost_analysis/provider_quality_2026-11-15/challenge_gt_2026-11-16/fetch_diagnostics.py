from pathlib import Path
import urllib.request,concurrent.futures,json
from PIL import Image,ImageDraw
O=Path(__file__).resolve().parent;API='https://euclides.huma-num.fr/commentaria/api/v1';spec=[('Basel_1537','ds_yp3x8a',136),('Basel_1537','ds_yp3x8a',469),('Seville_1576','ds_uwclpr',247),('Seville_1576','ds_uwclpr',248),('Paris_1794','ds_fcnxho',328),('Lyon_1603','ds_69jfii',25)]
def f(x):
 e,d,p=x;dst=O/'diagnostic_images'/f'{e}_{p:04}.jpg';dst.parent.mkdir(exist_ok=True)
 if not dst.exists():
  with urllib.request.urlopen(f'{API}/datasets/{d}/images/{p}?variant=preview',timeout=60)as q:dst.write_bytes(q.read())
 print(e,p,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4)as pool:list(pool.map(f,spec))

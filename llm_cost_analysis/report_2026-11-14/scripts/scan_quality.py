import pathlib,json,numpy as np,cv2
from PIL import Image,ImageOps,ImageDraw,ImageFont
from scipy.stats import rankdata
out=pathlib.Path(__file__).resolve().parents[1]
manifest=json.load(open(out/'scan_sample_manifest.json'));samples=[]
for r in manifest:
 if 'path' not in r:continue
 image=Image.open(r['path']).convert('L'); image.thumbnail((1800,1800))
 a=np.asarray(image,dtype=np.float32)/255;h,w=a.shape
 a=a[int(.08*h):int(.92*h),int(.08*w):int(.92*w)]
 threshold,_=cv2.threshold((a*255).astype('uint8'),0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
 ink=a[a<threshold/255];bg=a[a>=threshold/255]
 separation=float(np.mean(bg)-np.mean(ink)) if len(ink) and len(bg) else 0
 sharpness=float(np.var(cv2.Laplacian(a,cv2.CV_32F)))/(separation**2+.001)
 tiles=[np.percentile(t,90) for row in np.array_split(a,8,axis=0) for t in np.array_split(row,8,axis=1)]
 uniformity=1-float(np.std(tiles));contrast=float(np.percentile(a,95)-np.percentile(a,5))
 samples.append({**r,'preview_width':w,'preview_height':h,'contrast':contrast,'sharpness':sharpness,'background_uniformity':uniformity,'separation':separation,'ink_fraction':float(len(ink)/a.size)})
# Rank components in the entire 84-page cohort. This is a relative proxy, not an absolute OCR quality score.
for key,weight in [('contrast',.25),('sharpness',.35),('background_uniformity',.25),('separation',.15)]:
 ranks=(rankdata([r[key] for r in samples],method='average')-1)/(len(samples)-1)
 for r,value in zip(samples,ranks):r['relative_clarity_score']=r.get('relative_clarity_score',0)+100*weight*float(value)
qualities=[]
for name in sorted({r['edition'] for r in samples}):
 rs=[r for r in samples if r['edition']==name];score=float(np.median([r['relative_clarity_score'] for r in rs]))
 qualities.append({'edition':name,'clarity_score':score,'clarity_grade':min(5,int(score//20)+1),'sample_count':len(rs),'ink_fraction':float(np.median([r['ink_fraction'] for r in rs])),'min_score':min(r['relative_clarity_score'] for r in rs),'max_score':max(r['relative_clarity_score'] for r in rs)})
(out/'scan_quality_measurements.json').write_text(json.dumps({'samples':samples,'editions':qualities},indent=2))
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',22)
for group in range(4):
 names=[r['edition'] for r in qualities][group*7:(group+1)*7]
 canvas=Image.new('RGB',(1550,7*285),'#f1f4f8');draw=ImageDraw.Draw(canvas)
 for i,name in enumerate(names):
  rs=[r for r in samples if r['edition']==name];q=next(q for q in qualities if q['edition']==name)
  y=i*285;draw.text((12,y+5),f"{name}  | relative clarity {q['clarity_score']:.0f}/100",font=font,fill='#192b46')
  for j,r in enumerate(rs):
   image=Image.open(r['path']).convert('RGB');w,h=image.size
   # Central text-area crop, with a separate small full-page view.
   crop=image.crop((int(w*.20),int(h*.30),int(w*.80),int(h*.65)))
   crop=ImageOps.contain(crop,(380,225));canvas.paste(crop,(j*510+5,y+42))
   thumb=ImageOps.contain(image,(110,210));canvas.paste(thumb,(j*510+390,y+42))
   draw.text((j*510+390,y+250),f"p{r['page']}",font=font,fill='#192b46')
 canvas.save(out/f'scan_contact_sheet_{group+1}.jpg',quality=88)
print([(q['edition'],round(q['clarity_score']),round(q['ink_fraction'],3)) for q in qualities])

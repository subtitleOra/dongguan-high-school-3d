from pathlib import Path
import cv2, numpy as np,subprocess as sp
from PIL import Image,ImageDraw
root=next(d for d in Path(__file__).resolve().parents if (d/'originals').is_dir())/'originals'
vs=sorted([p for p in root.iterdir() if p.suffix.lower()=='.mp4'],key=lambda p:p.name.lower())
if __name__=='__main__':
 for i,v in enumerate(vs):print(i,v.name,flush=True)
 sheet=Image.new('RGB',(1500,1100))
 for i,v in enumerate(sorted(root.glob('*.jpg'))):
  im=Image.open(v);im.thumbnail((500,365));sheet.paste(im,(i%3*500,i//3*366))
 sheet.save('photos.jpg')
 for k in range(3):
  sheet=Image.new('RGB',(1536,9*218));d=ImageDraw.Draw(sheet)
  for i,v in enumerate(vs[k*9:k*9+9]):
   c=cv2.VideoCapture(str(v));n=c.get(7)
   for j,f in enumerate([.04,.35,.67,.94]):
    c.set(1,int(n*f));ok,im=c.read()
    if ok:
     cv2.imwrite(f'v{i+k*9}_{j}.jpg',cv2.resize(im,(1920,1080),interpolation=cv2.INTER_AREA))
     sheet.paste(Image.fromarray(cv2.resize(im,(384,216))[:,:,::-1]),(384*j,218*i))
   d.text((5,218*i+6),str(i+k*9),fill='white',stroke_width=2,stroke_fill='black',font_size=25)
   c.release()
  sheet.save(f'vs{k}.jpg',quality=90)


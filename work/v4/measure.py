from proj import *
def scatter():
 im=np.zeros((920,760,3),np.uint8)
 for u,w,h in sorted(p,key=lambda r:r[2]):
  if 5<h<36 and abs(u-87.5)<34 and abs(w+110.5)<45:
   cv2.circle(im,(round(380+(u-87.5)*10),round(460-(w+110.5)*10)),2,((230,120,30) if h<15 else (40,195,70) if h<18 else (224,210,206) if h<22.6 else (60,62,245) if h<27 else (80,230,245)),-1)
 for a in range(30,760,50):
  for b in range(10,920,50):
   cv2.drawMarker(im,(a,b),(95,95,95),0,8,1)
   if b==460 or a==380: cv2.putText(im,str((a-380)//10 if b==460 else (460-b)//10),(a,b),0,.36,(230,180,160))
 cv2.imwrite('scatter.jpg',im)
scatter()
for k in ['05_024','05_025','05_026','05_035','05_047','05_013','05_011','05_022']:
 print(k,v[k+'.jpg'][:3,3].round(2))
for y1 in range(-18,21):
 a=p[(abs(x-70.3)<2.3)&(abs(y-y1)<.54)&(z>.18)&(z<7.3)]
 if len(a):print(y1,len(a), np.percentile(a[:,2],[10,50,90]).round(2))


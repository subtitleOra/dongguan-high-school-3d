import cv2,numpy as np
from functools import lru_cache
views={k:m for k,m in np.load('views.npz').items() if m[2,2]<-.995 and m[2,3]>46 and m[2,3]<112}
H=np.load('hz.npy');H=cv2.medianBlur(np.uint8(np.clip(H*4,0,200)),9)/4
# normalize heightfield in areas without reliable matches
Y,X=np.indices(H.shape);Y=180-Y/4;X=X/4-180
H[(abs(X)<46)&(Y<-7)&(Y>-192)]=.1
H[(abs(Y)<8)&(X>-110)&(X<140)]=.1
H[(X>61)&(X<118)&(Y<-9)&(Y>-69)]=.14
H[(X>44)&(X<58)&(Y<-9)&(Y>-160)]=.14
H[(X>-1)&(X<108)&(Y>31)&(Y<52)]=32.6
H[(X>34)&(X<75)&(Y>42)&(Y<52)]=37.7
H[(X>18)&(X<67)&(Y>61)&(Y<97)]=.32
for y in [66.4,82.9,99.4]:
 m=(abs(X-85)<13.4)&(abs(Y-y)<5.9)
 H[m]=11.2-np.abs(Y[m]-y)*.44
x,y=X-87.6,Y+110.2
sq=(x/27)**2+(y/26)**2
H[sq<1]=33.4-8*sq[sq<1]
H=cv2.bilateralFilter(H.astype(np.float32),9,2.2,3)
np.save('clean.npy',H)
@lru_cache(maxsize=50)
def read(k):return cv2.imread('frames/'+k)
a=np.zeros((5040,4560,3),np.uint8)
for j in range(21):
 for i in range(19):
  s=np.s_[j*80:j*80+80,i*80:i*80+80]
  z=cv2.resize(H[s],(240,240));u,v=np.meshgrid((np.arange(240)+.5)/12+i*20-180,180-j*20-(np.arange(240)+.5)/12)
  P=np.stack([u,v,z],axis=2).astype(np.float32)
  opts=sorted(views,key=lambda k:np.linalg.norm((views[k][:2,3]-[i*20-170,170-j*20])*[1,1.5])/(views[k][2,3]-np.median(z)))[:8]
  b=np.zeros_like(P);best=np.zeros_like(u)-1
  for k in opts:
   m=views[k].astype(np.float32)
   Q=(P-m[:3,3])@m[:3,:3].T
   w=Q[:,:,:2]/np.maximum(Q[:,:,2:],1)
   uv=(1146.2*w*(1+.010782*(w*w).sum(2,keepdims=True))+np.float32([800,450]))
   quality=1-np.sum(w*w,axis=2)-m[2,3]*.00075
   ok=(quality>best)&(np.abs(uv[:,:,0]-800)<796)&(np.abs(uv[:,:,1]-450)<446)
   if ok.any():
    F=cv2.remap(read(k),uv,None,cv2.INTER_LINEAR)
    b[ok]=F[ok];best[ok]=quality[ok]
  a[j*240:j*240+240,i*240:i*240+240]=b
 print(j,flush=True)
cv2.imwrite('geo.jpg',a,[1,96])

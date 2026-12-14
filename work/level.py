import numpy as np,cv2
a=np.load('cloud.npz');p=a['points'];c=a['colors']
x,y,z=p.T
A=np.stack([x,y,np.ones(len(z))],axis=1)
mask=((abs(y)<6)|((abs(x)<42)&(y<-15)&(y>-174))|((x>43)&(x<118)&(y<-10)&(y>-65)))
b=[.027,-.006,-2.7]
for w in [4,2,1,.8,.6]:
 i=mask&(abs(z-A@b)<w)
 b=np.linalg.lstsq(A[i],z[i],rcond=None)[0]
 print(i.sum(),b)
R=cv2.Rodrigues(np.array([-b[1],b[0],0.]))[0]
def tr(p):return (p-[0,0,b[2]])@R.T
P=tr(p)
np.savez('level.npz',points=P,colors=c)
poses={}
for k,m in np.load('poses.npz').items():
 m[:3,:3]=m[:3,:3]@R.T
 m[:3,3]=tr(m[:3,3])
 poses[k]=m
np.savez('views.npz',**poses)
X,Y,Z=P.T
for x,y in [(0,-70),(0,0),(40,0),(40,50),(-65,-60),(85,-110),(80,90),(-55,55),(-70,24),(-65,100),(80,117)]:
 t=Z[(abs(X-x)<16)&(abs(Y-y)<9)]
 if len(t):print(x,y,len(t),np.percentile(t,[5,30,50,80,95]).round(1))
print(poses['00_009.jpg'])

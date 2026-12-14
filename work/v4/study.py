import numpy as np,cv2
from collections import Counter
v=dict(np.load('../views.npz'))
print(Counter(i[:3] for i in v))
print(list(v)[-4:])
p=np.load('../level.npz')['points']
for x,y,w,l in [(69,0,16,24),(87,-110,40,50)]:
 a=p[(abs(p[:,0]-x)<w)&(abs(p[:,1]-y)<l)&(p[:,2]>1)]
 print('hits',len(a),np.percentile(a,[5,50,95],axis=0))
 opts=[]
 for k,m in v.items():
  u=([x,y,5 if not y else 14]-m[:3,3])@m[:3,:3].T
  if u[2]<10:continue
  a,b=u[:2]/u[2]
  if abs(a)<.62 and abs(b)<.37:opts.append((round(u[2]+(a*a+b*b)*82),k,m[:3,3].round().astype(int)))
 print(sorted(opts)[:8])
 for i in range(3):
  ss=[(r,k,c) for r,k,c in sorted(opts) if (2 if abs(v[k][2,2])>.975 else 1 if c[0]>x else 0)==i]
  print([(k[:6],c.tolist()) for _,k,c in ss[:5]])


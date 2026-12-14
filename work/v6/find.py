import sys
sys.path.append('../v4')
from proj import *
for cy in [-6.8,11.6]:
 view={}
 for k,m in v.items():
  if k.startswith('05_0') and k<'05_010':continue
  a,b,c=m[:3,3]-[52.9,cy,3.3]
  if c<.3 or abs(b)<3 or abs(a/b)>1.5:continue
  u,w=proj(k[:-4],52.9,cy,3.3)
  if not(180<u<1420 and 100<w<800):continue
  cost=np.linalg.norm([a,b,c])*(1+abs(a/b)+abs(c/b))
  key=(k[:2],np.sign(b))
  if key not in view or view[key][0]>cost:view[key]=cost,k,m[:3,3].round(1)
 print(cy,[(k,xyz.tolist())for d,k,xyz in sorted(view.values())[:14]])
plan('04_016',32,72,4,20,0,30,'na')
plan('04_016',32,72,4,20,7,30,'nb')
plan('04_017',32,72,-18,0,7,30,'sa')

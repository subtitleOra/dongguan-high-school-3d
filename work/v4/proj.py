import cv2,numpy as np
v=dict(np.load('../views.npz')); p=np.load('../level.npz')['points'];x,y,z=p.T
def proj(k,x,y,z):
 m=v[k+'.jpg'];u=(np.stack(np.broadcast_arrays(x,y,z),-1)-m[:3,3])@m[:3,:3].T
 w=u[...,:2]/u[...,2:]
 return np.float32(w*1146.2*(1+.010782*(w*w).sum(-1,keepdims=True))+[800,450])
def ray(k,u,vv,z):
 m=v[k+'.jpg'];u=np.float64([(u-800)/1146.2,(vv-450)/1146.2]);d=m[:3,:3].T@np.r_[u/(1+.010782*u@u),1]
 return m[:3,3]+d*((z-m[2,3])/d[2])
def plan(k,x1,x2,y1,y2,h,sc,n,step=5):
 j,i=np.mgrid[0:int((y2-y1)*sc),0:int((x2-x1)*sc)]
 uv=proj(k,x1+i/sc,y2-j/sc,h)
 out=cv2.remap(cv2.imread('../frames/'+k+'.jpg'),uv,None,cv2.INTER_CUBIC)
 for t in range(0,out.shape[0],step*sc):
  for a in range(0,out.shape[1],step*sc):
   cv2.drawMarker(out,(a,t),(80,255,230),0,7,1)
   cv2.putText(out,'%d,%d'%(a/sc+x1,y2-t/sc),(a+1,t+12),0,.36,(44,188,255),1)
 cv2.imwrite(n+'.jpg',out)
if __name__=='__main__':
 for u in range(-20,23,2):
  a=p[(x>59)&(x<79)&(y>=u)&(y<u+2)&(z>.65)&(z<8)]
  if len(a):print(u,len(a),np.percentile(a,[20,80],axis=0).round(1).flatten())
 for u in range(-152,-64,2):
  a=p[(abs(x-87.6)<24)&(y>=u)&(y<u+2)&(z>9)]
  if len(a):print(u,len(a),np.percentile(a[:,2],[10,50,90]).round(2),[a[:,0].min().round(1),a[:,0].max().round(1)])
 plan('04_017',55,85,-22,8,5.8,26,'south')
 plan('04_016',55,85,-5,25,4.5,26,'north')
 plan('00_118',55,125,-145,-75,28,14,'dome')


from coords import *
import pycolmap as p,sys
m=p.Reconstruction(sys.argv[1] if len(sys.argv)>1 else 'model/0')
print(m.summary(),m.cameras)
ims={im.name:im for im in m.images.values() if im.has_pose}
print([k for k in ims if not k[0].isdigit()])
q=ims['v18_3.jpg']
R=q.cam_from_world().rotation.matrix()
C=q.projection_center()
P=np.array([v.xyz for v in m.points3D.values()])
color=np.array([v.color for v in m.points3D.values()])
T=(P-C)@R.T
D=T[:,2]
print('depth pct',np.percentile(D,[5,25,50,75,95]))
h,b=np.histogram(D,400,range=np.percentile(D,[1,97]))
d=b[h.argmax()]
print('mode',d)
f=q.camera.focal_length*1.2
scale=f/d/4.02
U=np.eye(3);U[:2,:2]=M[:,:2]*4.02/5;U[1]*=-1;U[2]*=-1
V=U@R
O=np.r_[(M@np.array([960,540,1])-[700,450])*[.2,-.2],d*scale]
W=(P-C)@V.T*scale+O
X,Y,Z=W.T
print('mode Z',np.percentile(Z,[5,25,50,75,95]))
for x,y in [(0,-70),(0,0),(40,0),(40,50),(-65,-60),(85,-110),(80,90)]:
 t=Z[(abs(X-x)<19)&(abs(Y-y)<19)]
 if len(t):print(x,y,len(t),np.percentile(t,[5,30,50,80,95]))
np.savez('cloud.npz',points=W,colors=color)
poses={k:np.r_[np.c_[im.cam_from_world().rotation.matrix()@V.T,(im.projection_center()-C)@V.T*scale+O],im.camera.params[None,:]] for k,im in ims.items()}
np.savez('poses.npz',**poses)
a=np.zeros((2100,1800,3),np.uint8)
for i in Z.argsort():
 if -20<Z[i]<60 and -140<X[i]<160 and -190<Y[i]<160:cv2.circle(a,(int((X[i]+140)*6),int((160-Y[i])*6)),2,tuple(map(int,color[i,::-1])), -1)
grid(a,'points',140,160,6)

from survey import *
Path('tex').mkdir(exist_ok=True)
def save(k,a):
 cv2.imwrite('tex/'+k+'.jpg',a,[1,98])
def frame(i,t):
 cap=cv2.VideoCapture(str(vs[i]));cap.set(1,int(cap.get(7)*t));ok,a=cap.read();cap.release();return a
def rect(a,p,w,h):
 t=cv2.getPerspectiveTransform(np.float32(p)*2,np.float32([[0,0],[w,0],[w,h],[0,h]]))
 return cv2.warpPerspective(a,t,(w,h))
a=frame(25,.35)
save('clwin',rect(a,[(540,312),(1832,314),(1832,352),(540,350)],2550,78))
save('stone',a[569:600,1620:2530])
save('door',a[835:869,2148:2450])
save('glass2',a[947:978,2220:2460])
a=frame(24,.67)
save('dormD',rect(a,[(306,226),(1512,314),(1366,1076),(391,924)],2000,1520))
save('redtile',rect(a,[(211,147),(814,184),(811,232),(221,187)],920,80))
a=frame(24,.04)
save('dormA',rect(a,[(60,215),(346,299),(457,883),(175,609)],1180,800))
a=frame(23,.94)
save('old',rect(a,[(868,369),(1067,365),(1158,653),(849,659)],380,540))
def take(i,j):
 cap=cv2.VideoCapture(str(vs[i]));cap.set(1,round((j-.5)*4*cap.get(5)));ok,a=cap.read();cap.release();return a
a=take(0,65)
save('turf',a[60:420,1725:2205])
save('track',a[48:460,1180:1206])
a=take(0,37);save('rubber',a[184:389,2530:2662])
a=take(0,43)
save('paving',rect(a,[(456,229),(583,231),(575,346),(448,342)],256,236))
a=take(0,85)
save('roof',rect(a,[(82,478),(328,502),(313,570),(74,549)],504,148))
a=take(0,96)
save('green',rect(a,[(568,203),(738,221),(737,245),(557,232)],358,59))
a=take(2,29)
save('metal',a[594:805,2285:2764])
# courtyard, facade and pavement rectification from calibrated cameras
vs2=np.load('views.npz')
def proj(k,x1,y1,x2,y2,z,t):
 m=vs2[k+'.jpg'];A=take(*map(int,k.split('_')))
 u,v=np.meshgrid(np.linspace(x1,x2,round((x2-x1)*t)),np.linspace(y2,y1,round((y2-y1)*t)))
 P=(np.stack([u,v,u*0+z],axis=2)-m[:3,3])@m[:3,:3].T;w=P[:,:,:2]/P[:,:,2:]
 w=(1146.2*w*(1+.010782*(w*w).sum(2,keepdims=True))+[800,450])*2.4
 return cv2.remap(A,w.astype(np.float32),None,cv2.INTER_CUBIC)
save('court',proj('00_096',17,61,68,102,.25,25))
save('roofmain',proj('00_085',-1,32.5,54,51.5,32.6,32))
save('roofeast',proj('00_098',54,32.5,108,51.5,32.6,32))
save('tile',proj('02_019',72,78.4,98,87.4,11,42))
save('sr',proj('00_009',-83,53,-31,64,20.4,30))
save('solar',proj('00_004',-97,-84,-59,-77,35,26))
save('court2',proj('00_009',-77,34,-35,51,.5,25))


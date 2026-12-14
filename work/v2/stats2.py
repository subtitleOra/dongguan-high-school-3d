import numpy as np
a=np.load('level.npz')['points']
x,y,z=a.T
for name,reg in [('main',(x>0)&(x<108)&(y>25)&(y<55)),('senior',(x>-85)&(x<-19)&(y>51)&(y<70)),('dorm',(x<-49)&(x>-101)&(y>-43)&(y<-11)),('gate',(x>31)&(x<65)&(y>7)&(y<16)&(z>4))]:
 r=a[reg&(z>1)]
 print(name)
 for i in [0,1,2]:
  c,b=np.histogram(r[:,i],np.arange(-120,122,.5));print('xyz'[i],[(b[j].item(),int(c[j]))for j in c.argsort()[-10:][::-1]])
 for k in range(1,39,4):
  t=r[(r[:,2]>=k)&(r[:,2]<k+4)]
  if len(t): print(k,len(t),np.round(np.percentile(t[:,:2],(1,99),axis=0).flatten(),1))

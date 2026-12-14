from pathlib import Path
def setpart(file,a,b,src):
 p=Path(file+'.py')
 t=p.read_text('utf-8-sig')
 j=t.index(a);k=t.index(b,j) if b else len(t)
 p.write_text(t[:j]+src+'\n'+t[k:],'utf-8-sig')
setpart('room','f=G();B=f.box\nfor x in [-1.46','g=G();B=g.box\nfor x in [-1.46',"""f=G()
def cushion(x,y,z,w,d,h,m,rot,power):
 def pow2(t):return math.copysign(abs(t)**power,t)
 v=[];pol=[]
 for i in range(15):
  p=(i+.002)/14.004*pi-pi/2
  for j in range(36):
   a=2*pi*j/36
   xx=pow2(cos(p)*cos(a));yy=pow2(cos(p)*sin(a));zz=pow2(sin(p))
   H=h*(1-.08*cos(xx*14+yy*2)*sin(yy*9.8+xx*.8)*(abs(xx)**3+abs(yy)**3))
   u=xx*w*.5;l=yy*d*.5
   v.append((x+u*cos(rot)-l*sin(rot),y+u*sin(rot)+l*cos(rot),z+H*zz*.5+.45*h+.003*sin(j*2.39+i)))
   if i:
    t=i*36+j;r=i*36+(j+1)%36
    pol.append((t-36,r-36,r,t))
 f.add(v,pol,m)
 if power>.3:
  for j in range(36):
   rod(f,v[7*36+j],v[7*36+(j+1)%36],.0028,'寝具灰',5)
for x in [-1.46,1.46]:
 for y in [-2.09,.17]:
  for j in range(2):
   z=.35+1.28*j
   cushion(x,y+.668,z+.179,.709,.379,.149,'纸页',rnd(-.14,.123),.56)
   m=random.choice(['寝具蓝','寝具绿','寝具灰'])
   for l in range(3):cushion(x+rnd(-.016,.016),y-.546+rnd(-.012,.012),z+.184+.066*l,.826,.587,.087,m,rnd(-.03,.03),.219)
   cushion(x,y-.576,z+.396,.694,.38,.049,random.choice(['白墙','寝具灰','寝具蓝']),.03,.244)
bedding=f.mesh('床褥 · 折被与软枕')
for poly in bedding.polygons:poly.use_smooth=True""")
setpart('land',' for j in [-1,0,1]:\n  g.cyl(48',' for k in [-1,1]:label',""" for j in [-2,-1,0,1,2]:
  x=48+j*1.07
  g.cyl(x,s*10.2,6.82,.033,2.27,'不锈钢')
  for jj in range(8):
   for kk in range(8):
    def fold(v,t):
     return (x+.76*v*(.87-.24*t),s*10.2+.16*v*sin(6*v+t+j),8.98-1.57*t-.18*v+.117*v*sin(v*5+j+t))
    g.quad(fold(jj/8,kk/8),fold((jj+1)/8,kk/8),fold((jj+1)/8,(kk+1)/8),fold(jj/8,(kk+1)/8),'赤')""")


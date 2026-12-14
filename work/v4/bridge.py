c=group(D.collections['08 东正路 · 校门与街景'],'17 · 东正路天桥')
remove('人行天桥与两侧踏步')
cut('细部 · 连桥钢构、屋面机电与场边设施',lambda x,y,z:66.8<x<73.2 and -14.2<y<14.2 and z>5.7)
cut('东正路 · 路面与围栏',lambda x,y,z:64.64<x<75.4 and 8.35<abs(y)<9.5)
cut('细部 · 高三楼梯、花台、连廊和校门',lambda x,y,z:66<x<70 and 9.3<abs(y)<10.1 and z<1)
# Leave a clear landing on the southern red apron
def generate():
 exec('def basket('+Path('../v3/gym.py').read_text('utf-8-sig').split('def basket(')[1].split('g=G()')[0],globals())
 exec('def rect('+src('sport').split('def rect(')[1].split('g=G();B=g.box')[0],globals())
 def hoop(g,x,y,z,s):
  if abs(x-73.4)<.01 and y>-20:return
  basket(g,x,y,z,s,False)
 globals()['hoop']=hoop
 code=src('sport').split("g.put('六道环形跑道 · 八道直道与足球场',sc)")[1].split("g.put('篮球场 · 半场")[0]
 code=code.replace('g.box(91,-40.35,.06,55.4,60,.07','g.box(91,-42,.06,55.4,64,.07').replace('for y in [-54.4,-25.6]:court(g,x,y,.144)','for y in [-60.1,-31.84]:court(g,x,y,.144)')
 exec(code,globals())
 for i,(u,v,h) in enumerate(g.v):
  if 65<u<99.1 and -78.1<v<-10:g.v[i]=(u,-20+(v+17.84)*.91,h)
 D.objects['篮球场 · 半场 · 排球与网球'].data=g.mesh('天桥南梯外 · 球场退距')
generate()
o=D.objects.get('乔木 · 照片补植.006')
if o:o.location.x=78.69;o.location.y=-13.81;o.scale*=1.147
o=D.objects.get('乔木.009')
if o:o.location.x=83.3;o.location.y=13.88
origin=(70.24,0,0);g=G();B=g.box
h=5.59;L=6.55;W=2.45
B(0,0,h-.62,W*2,2*L,.59,'钢蓝灰')
for i in range(8):
 for j in range(20):B((i-3.5)*.601,(j-9.5)*.655,h-.055,.596,.65,.055,random.choice(['灰麻石','桥面浅灰','桥面浅灰']))
for s in [-1,1]:
 for k in [-1,1]:
  x=k*2.223;y=s*6.76
  B(x,y,.138,.301,.81,4.98,'钢蓝灰')
  B(x,y,.137,.401,1.09,.28,'暗铜')
  for t in [-1,1]:B(x+t*.17,y,.39,.075,.914,4.55,'暗铜')
  g.beam((x,s*5.52,4.97),(x,s*6.76,3.78),.174,.143,'暗铜')
  g.beam((x,s*9.76,3.14),(x,s*6.76,3.78),.174,.143,'暗铜')
 B(0,6.59*s,4.803,4.94,.42,.27,'暗铜')
 B(2.489*s,0,4.83,.167,13.23,.089,'暗铜')
 B(2.494*s,0,4.912,.119,13.194,.105,'灰银边')
 B(2.508*s,0,6.717,.331,13.29,.065,'灰银边')
 for j in range(7):
  y=(j-3)*2.183
  B(s*2.494,y,4.928,.154,.097,1.83,'灰银边')
  if j in (0,6):
   B(s*2.421,y,6.641,.103,.099,1.175,'钢蓝灰');B(s*2.421,y,7.816,.389,.338,.084,'花格')
   B(s*2.421,y,7.773,.31,.29,.044,'暖釉')
 for z in [5.78,6.068,6.332,6.622]:rod(g,(s*2.235,-L,z),(s*2.235,L,z),.023 if z<6.6 else .036,'灰银边')
 for y in np.linspace(-L,L,14):B(s*2.249,y,5.58,.048,.057,1.065,'钢蓝灰')
g.put('桥面 · 灰麻石分缝、双横梁和四角方灯',c,origin)
# stamped six-bay fascia
g=G();B=g.box
for s in [-1,1]:
 for j in range(6):
  y=(j-2.5)*2.183;x=s*2.581
  B(s*2.491,y,4.99,.074,2.112,1.72,'花格')
  for d in [-1,1]:
   B(x,y+d*1.004,5.038,.032,.036,1.623,'灰银边')
   B(x,y,5.845+d*.786,.036,2.021,.032,'灰银边')
  for r in [.149,.209]:
   chain(g,[(x+.021*s,y+r*cos(a),5.84+r*sin(a)) for a in np.linspace(0,2*pi,25)],.021,'灰银边')
  for k in range(8):
   a=k*pi/4;pts=[]
   for t in np.linspace(0,2*pi,21):
    u=.49+.276*cos(t);w=.127*sin(t)*(1+.21*cos(t))
    pts.append((x,y+1.26*(u*cos(a)-w*sin(a)),5.84+(u*sin(a)+w*cos(a))))
   chain(g,pts,.021,'灰银边',6)
  for k in range(13):B(x-.039*s,y+.147*(k-6),5.061,.015,.017,1.58,'铁')
g.put('桥侧双面 · 十二幅放射花格',c,origin)
# straight flights, trapezoid landings then two sweeping flights
def railing(g,path):
 for j,(x,y,z) in enumerate(path):
  if j%4==0 or j==len(path)-1:g.box(x,y,z-.204,.063,.061,1.258,'钢蓝灰')
 for h in [.126,.31,.494,.678,.861,1.041]:chain(g,[(x,y,z+h) for x,y,z in path],.033 if h>1 else .014,'灰银边')
for s in [-1,1]:
 g=G();B=g.box;N=15;K=17;D1=4.016;R1=5.144;R2=10.04;Y=L+D1+1.475;Z=3.041;end=.177
 for j in range(N):
  t=(j+1)/N;z=h-(h-Z)*t
  y=s*(L+D1*(j+.5)/N)
  B(0,y,z-.245,4.823,D1/N+.002,.246,'灰麻石')
  B(0,y+s*(D1/N*.5-.011),z-.019,4.819,.027,.022,'灰银边')
 g.beam((0,s*L,h-.66),(0,s*(L+D1),Z-.66),4.89,.55,'钢蓝灰')
 B(0,s*(L+D1+.744),Z-.522,4.92,1.50,.522,'灰麻石')
 for k in [-1,1]:
  B(k*1.86,s*(L+D1+.76),.086,.438,.783,Z-.36,'石柱')
  railing(g,[(k*2.412,s*(L+D1*j/N),h-(h-Z)*j/N) for j in range(N+1)])
  railing(g,[(k*2.412,s*(L+D1+t),Z) for t in [0,.774,1.48]])
 def polar(r,a,z):return (r*sin(a),s*(Y-R1*cos(.488)+r*cos(a)),z)
 for j in range(24):
  a,b=np.linspace(-.488,.488,25)[j:j+2]
  p=polar(R1,a,Z);q=polar(R1,b,Z)
  cap(g,[(p[0],s*(Y-.02),Z),p,q,(q[0],s*(Y-.02),Z)],.38,'灰麻石')
 for j in range(K):
  z=Z+(end-Z)*(j+1)/K;r=R1+(R2-R1)*j/K;u=R1+(R2-R1)*(j+1)/K
  for i in range(28):
   a,b=np.linspace(-.488,.488,29)[i:i+2]
   cap(g,[polar(r,a,z),polar(u,a,z),polar(u,b,z),polar(r,b,z)],z-.09,'灰麻石' if j%3 else '桥面浅灰')
   g.beam(polar(u,a,z-.016),polar(u,b,z-.016),.03,.023,'灰银边')
 for k in [-1,1]:
  for a in [.488,.066]:
   path=[polar(R1+(R2-R1)*j/K,k*a,Z+(end-Z)*j/K) for j in range(K+1)]
   railing(g,path)
 for j in range(5):
  r=R1+.484+j*.94;z=Z+(end-Z)*(r+.49-R1)/(R2-R1)
  cw=.119*r
  B(0,s*(Y-R1*cos(.488)+r),z-.135,cw,.953,.582,'芝麻灰')
  for k in range(71):
   x=rnd(-.47,.47)*cw;y=s*(Y-R1*cos(.488)+r)+rnd(-.43,.43);v=rnd(.12,.31)
   m=random.choice(['叶2','叶3','叶1','苹果绿'])
   for t in range(5):
    a=rnd(0,6.28);u=x+.123*cos(a);w=y+.123*sin(a)
    g.quad((x,y,z+.335),(u-.036*sin(a),w+.036*cos(a),z+.418+v*.69),(u+.033*cos(a),w+.033*sin(a),z+.394+v),(u+.036*sin(a),w-.036*cos(a),z+.418+v*.69),m)
 g.put(('北' if s==1 else '南')+'阶 · 直跑、平台、扇形踏步及五级花槽',c,origin)
# roadside bollards and median
g=G();B=g.box
for s in [-1,1]:
 for x in np.arange(55,96,.963):
  if 66<x<74:continue
  g.cyl(x,6.22*s,.139,.162,.233,'云石',10)
  g.cyl(x,6.22*s,.37,.123,.041,'云石',10)
for x in np.arange(62,101,2.46):
 B(x,0,.03,.141,.139,.689,'枪黑');B(x,0,.106,.179,.169,.123,'黄')
 for z in [.225,.645]:B(x+1.23,0,z,2.46,.064,.064,'枪黑')
 for k in range(1,13):B(x+k*.189,0,.23,.019,.024,.428,'枪黑')
for s in (-1,1):
 for k in (-1,1):
  for t in range(3):B(70.24+k*3.476,9.01*s,.159+.513*t,2.09,.157,.128,'钢蓝灰')
  for t in range(10):B(70.24+k*(2.594+.194*t),9.01*s,.157,.035,.06,1.116,'钢蓝灰')
for i in range(5):
 B(61.018+i*1.089,-10.61,2.83,.035,2.413,.13,'白铝')
B(63.196,-10.68,2.87,4.37,2.33,.051,'雨棚')
for s in [-1,1]:B(63.198+2.162*s,-11.683,.134,.065,.063,2.74,'白铝')
B(63.196,-11.594,1.157,4.239,.083,1.196,'场绿')
g.put('桥下 · 路侧石墩和分隔栏',c)



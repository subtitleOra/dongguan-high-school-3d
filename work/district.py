hood='11 街区 · 周边民房（近似）'
data=np.load('clean.npy')
atlas=bpy.data.images.load(str(root/'geo.jpg'));atlas.pack()
def geoMat(n,p,fac):
 m=material(n,p,noise=1.6);nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 t=nt.nodes.new('ShaderNodeTexImage');t.image=atlas;t.location=(-630,-199)
 mx=nt.nodes.new('ShaderNodeMixRGB');mx.location=(-292,-199);mx.inputs[0].default_value=fac
 nt.links.new(bs.inputs[0].links[0].from_socket,mx.inputs[1]);nt.links.new(t.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],bs.inputs[0]);return m
geoMat('旧城屋面','887b73',.79);geoMat('老街灰瓦','874437',.58)
# approximate local colours
pixels=np.empty(4560*5040*4,dtype=np.float32)
atlas.pixels.foreach_get(pixels);pixels=pixels.reshape((5040,4560,4))[::-1]
def project(me):
 u=me.uv_layers.new();idx=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',idx)
 v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v)
 c=(v.reshape(-1,3)[idx,:2]+np.float32([180,240]))/np.float32([380,420])
 u.data.foreach_set('uv',c.ravel())
def house(g,x,y,w,d):
 j,i=round(4*(180-y)),round(4*(x+180))
 zz=data[j-int(d*1.65):j+int(d*1.65),i-int(w*1.65):i+int(w*1.65)]
 z=np.percentile(zz,57)
 if z<1.35:return
 c=np.median(pixels[j*3-14:j*3+14,i*3-14:i*3+14,:3],axis=(0,1))
 if c[1]>1.19*c[0] and c[1]>1.23*c[2]:tree(x,y,min(14,max(5,z)));return
 count=max(1,min(7,round(z/3.3)));h=count*3.22
 wallm=random.choice(['灰砖','灰墙','石柱','旧红','米黄','灰墙','灰墙','瓷砖'])
 tiledroof=c[0]>c[1]*1.41 and count<=4
 B=g.box
 B(x,y,0,w,d,h,wallm)
 for k in range(count):
  for s in [-1,1]:
   p=y+s*(d/2+.04)
   for r in range(3):
    xx=x+(r-1)*w*.295
    B(xx,p,k*3.22+.96,w*.2,.116,1.53,'玻璃' if r==1 else '框')
    B(xx,p,k*3.22+.89,w*.22,.22,.088,'灰墙')
    B(xx,p,k*3.22+.94,.044,.14,1.62,'灰墙')
   if k and s==-1 and random.random()<.49:
    B(x,p-.42,k*3.22,w*.93,.94,.19,'石柱')
    for t in range(3):B(x,p-.85,k*3.22+.42+.35*t,w*.93,.056,.057,'铁')
    for t in range(9):B(x+w*.105*(t-4),p-.85,k*3.22,.04,.05,1.12,'框')
   for r in [-1,0,1]:B(x+s*(w/2+.027),y+r*d*.29,k*3.22+.94,.1,d*.155,1.52,'玻璃')
 if tiledroof:
  for s in [-1,1]:
   a=(x-w*.52,y+s*d*.53,h);b=(x+w*.52,y+s*d*.53,h)
   g.quad(a,b,(b[0],y,h+1.59),(a[0],y,h+1.59),'老街灰瓦')
   g.add([(x+s*w/2,y-d/2,h),(x+s*w/2,y+d/2,h),(x+s*w/2,y,h+1.59)],[(0,1,2)],wallm)
  B(x,y,h+1.59,w+.55,.21,.15,'灰砖')
 else:
  B(x,y,h,w+.17,d+.17,.146,'旧城屋面');parapet(g,x,y,h+.15,w,d,.47,wallm)
  if random.random()<.53:
   B(x-w*.22,y+d*.24,h+.14,w*.47,d*.37,2.3,wallm);B(x-w*.22,y+d*.24,h+2.44,w*.49,d*.39,.19,random.choice(['灰砖','蓝玻','旧红','旧城屋面']))
  if random.random()<.36:g.cyl(x+w*.21,y-d*.21,h+.16,.7,1.44,'钛银',12)
def district(name,bounds):
 g=G();n=0
 for x0,x1,y0,y1 in bounds:
  g.box((x0+x1)*.5,(y0+y1)*.5,.001,x1-x0,y1-y0,.028,'灰砖')
  u=x0
  while u<x1-4.1:
   w=min(rnd(5.4,10.4),x1-u-.42)
   v=y0+rnd(0,2)
   while v<y1-4:
    d=min(rnd(6.5,13.5),y1-v-.4)
    house(g,u+w/2,v+d/2,w,d);v+=d+rnd(.32,1.19);n+=1
   u+=w+rnd(.62,1.62)
 o=g.put(name,hood);project(o.data)
district('体育馆东侧 · 老城民居',[(121,162,-105,-11),(120,153,-137,-110)])
district('东正路以北 · 东侧巷道',[(141,163,11,54),(128,163,58,118),(105,163,123,155)])
district('北区后街 · 科学馆以北',[(-32,101,126,155),(-32,4,105,123)])
district('西侧街巷',[(-142,-100,14,135),(-145,-109,-47,-11),(-145,-109,-57,-52)])
del pixels
# south-west residential blocks
block('西邻住宅 · 一',hood,-126,-69,31,9,6,3.28,-.053,'灰墙','old')
block('西邻住宅 · 二',hood,-127,-92,35,10,7,3.15,-.04,'灰墙','old')
# extend the green edge and match room-level architectural detail
random.seed(135)
for i in range(26):tree(rnd(83,131),rnd(-194,-174),rnd(7,13))
for i in range(26):tree(rnd(-136,-110),rnd(-178,-117),rnd(8,14))
for i in range(11):tree(rnd(123,146),rnd(-159,-137),rnd(6,13))
for i in range(10):tree(rnd(-62,-45),rnd(-171,-116),rnd(7,12))
for i in range(9):tree(rnd(107,135),rnd(102,123),rnd(7,12))
for x in [-75,-61,-42,-27,-9,5,13,17,37,57,85,97,115]:tree(x,rnd(13,20),rnd(7.5,12.5))
# shared lane details
g=G();B=g.box
for s in [-1,1]:
 for j in range(23):
  x=70+s*2.65;y=-13+j*1.17
  B(x,y,5.98,.12,.09,1.32,'铁')
  g.beam((x,y,6.1),(x,y+1.14,7.15),.053,.045,'铁')
  g.beam((x,y,7.15),(x,y+1.14,6.1),.053,.045,'铁')
 B(70+s*2.69,0,7.25,.1,27.65,.083,'铁')
for x in [0,11,20,32,43,54,65,76,87,98,106]:
 for y in [17.8,21.4]:g.cyl(x,y,.091,.28,.016,'框')
for y in range(-134,-15,4):
 B(46,y,.10,.26,.26,.56,'黄');B(46,y,.51,.28,.28,.09,'玄')
for y in [-58,-104,-148]:
 g.cyl(44.7,y,.09,.12,15,'灰墙');B(44.7,y,15,.18,2.4,.22,'铁')
 for j in [-1,0,1]:B(44.48,y+j*.71,14.55,.48,.55,.5,'框')
for x in [5.5,100.2]:
 for y in [36.1,46.3]:
  B(x,y,32.17,3.4,5,1.92,'瓷砖');B(x,y,34.09,3.67,5.3,.22,'屋面')
for x in np.arange(20,32,1.38):unit(g,x,41.59,32.2)
for y in [-98,-73,-46]:
 for x in [-91,-64]:
  B(x,y,7.97,7.61,2,.44,'砖红');B(x,y,8.41,7.46,1.89,.65,'草深')
for x in [8,27,43,60,79,91]:
 B(x,51.9,1,.27,.29,31.3,'灰墙')
g.put('细部 · 连桥钢构、屋面机电与场边设施',lc)
# modest traffic
for i,col in enumerate(['f0efea','394552','dde1e0','617385','7d2729']):
 material('车漆'+str(i),col,.26,.38)
def carbody(k):
 g=G();B=g.box;m='车漆'+str(k)
 B(0,0,.28,4.34,1.79,.58,m);B(0,0,.85,3.92,1.71,.2,m);B(-.16,0,1.05,2.59,1.66,.42,'墨')
 B(-.18,0,1.46,2.34,1.68,.088,m);B(-.18,0,1,.128,1.73,.48,m)
 for s in [-1,1]:
  for t in [-1,1]:
   B(s*2.17,t*.61,.63,.05,.39,.18,'白墙' if s==1 else '赤')
   for v in range(8):
    B(1.41*s+.24*cos(v*pi/4),.84*t,.29+.24*sin(v*pi/4),.225,.23,.16,'玄')
   B(1.41*s,.87*t,.19,.33,.212,.33,'铁')
   g.beam((-.14+s*1.64,.78*t,.88),(-.15+1.16*s,.78*t,1.46),.12,.076,m)
 return g.mesh('小汽车')
cars=[carbody(i) for i in range(5)]
for s in [-1,1]:
 for x in [-101,-79,-51,-43,-13,11,25,34,86,108,115]:
  put(random.choice(cars[:4]),'东正路车辆',lc+'/车辆（示意）',(x+rnd(-2,2),s*2.8,.04),pi if s>0 else 0)
for y in range(-117,-19,4):
 if random.random()<.8:put(random.choice(cars),'场边停车',lc+'/车辆（示意）',(48.85,y,.12),-.9)
# material and detail layer
g=G();B=g.box
for f in range(1,5):
 z=.26+f*4.55
 for l,r,y in [(-1,12,30),(31,43,30),(64,76,30),(96,108,30)]:
  B((l+r)/2,y,z,r-l,.071,.92,'框')
 for l,r,y in [(12,31,28.45),(43,64,32.5),(76,96,28.45)]:
  B((l+r)/2,y-.131,z+1.1,r-l,.045,.058,'铁')
 for x in range(8,106,10):
  for s in [-1,1]:
   B(x+s*2.95,35,z+1.31,.55,.26,1.42,'雨棚')
   B(x+s*2.95,34.85,z+1.31,.055,.051,1.42,'白墙')
for x in np.arange(0,107,3.54):
 B(x,32.26,27.66,.12,.18,4.14,'框')
 B(x,30,23.94,.11,.15,3.38,'框')
g.put('窗框 · 露台扶手及遮阳帘',nc+'/立面细节')
# sports building: entrance and shell seam
g=G()
for k in range(5):
 B(62.66,cy+(k-2)*2.35,3.82,.14,2.2,3.16,'墨')
 for s in [-1,1]:B(62.55,cy+(k-2)*2.35+s*.51,4.37,.085,.93,2.49,'蓝玻')
for s in [-1,1]:
 for j in range(80):
  t=j/40-1;u=t+.025
  def ridge(f):
   x=27*f;y=s*10.1*(1-f*f)
   return (cx+x,cy+y,33.72-6.38*(x/28.2)**2-9.28*(y/26.4/(1-.39*f*f))**2)
  g.beam(ridge(t),ridge(u),.23,.27,'框')
g.put('体育馆 · 玻璃入口与屋脊收边',gc+'/屋盖')



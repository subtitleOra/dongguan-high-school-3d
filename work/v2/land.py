lc='08 东正路 · 校门与街景'
g=G();B=g.box
material('背景','d1dedc');material('底座','aec1be')
B(8,-17,-5,322,380,4.65,'底座');B(8,-17,-.36,321.7,379.7,.34,'白墙')
B(18,-19,-5.4,3000,3000,.37,'背景')
B(22,80,-.03,232,143,.11,'铺石')
B(-68,-65,-.016,69,112,.10,'草深')
B(36,-92,-.02,166,166,.075,'铺石')
B(-4,-170,-.01,99,33,.06,'草深')
B(-53,40.9,.08,43,16,.035,'灰砖')
B(-54,40.9,.115,36,13,.024,'旧红')
for y in np.arange(35,47.9,2):B(-54,y,.14,36,.055,.01,'石柱')
for x in np.arange(-71,-35.9,2):B(x,41,.14,.055,12,.01,'石柱')
# road
B(8,0,-.01,321.8,11.35,.035,'沥青')
for s in [-1,1]:
 B(18,s*7,.025,299.6,2.78,.125,'灰墙')
 B(18,s*5.62,.025,299.6,.24,.19,'白墙')
 B(18,s*5.16,.032,299.6,.11,.01,'线')
for x in np.arange(-115,148,6):
 if not 39<x<58:B(x,0,.026,3.12,.15,.014,'线')
for x in [48,60,-91]:
 for j in range(13):B(x,(j-6)*.8,.028,5,.38,.015,'线')
 for s in [-1,1]:B(x+s*3,s*2.54,.029,.22,5.1,.016,'线')
for s in [-1,1]:
 for x in np.arange(-98,120,4):
  if 39<x<57 or 65<x<77:continue
  B(x,s*9,.08,.39,.43,2.43,'石柱');B(x+2,s*9,.1,4,.32,.39,'灰砖');rail(g,x+2,s*9,.49,4,'框',1.55,.22)
for x in np.arange(-83,124,22):
 if 42<x<54:continue
 g.cyl(x,-6.64,.14,.082,7.24,'铁');B(x,-5.7,7.31,.14,2,.1,'铁');B(x,-4.62,7.24,.43,.83,.18,'白墙')
g.put('东正路 · 路面与围栏',lc)
g=G();B=g.box
for s in [-1,1]:
 for k in [-1,1]:
  for t,r,h in [(4.42,.95,7.13),(7.31,.79,5.13)]:
   x=48+k*t;y=s*10.2
   B(x,y,.13,2*r,1.84,h,'白墙');B(x,y,h+.13,1.91*r,1.65,.39,'米黄');B(x,y,h+.48,1.51*r,1.26,.47,'白墙')
  B(48+k*5.82,s*10.2,3.87,2.18,1.26,.56,'白墙')
 B(48,s*10.2,5.26,8.84,1.68,1.61,'白墙')
 for j in [-2,-1,0,1,2]:
  x=48+j*1.07
  g.cyl(x,s*10.2,6.82,.033,2.27,'不锈钢')
  for jj in range(8):
   for kk in range(8):
    def fold(v,t):
     return (x+.76*v*(.87-.24*t),s*10.2+.16*v*sin(6*v+t+j),8.98-1.57*t-.18*v+.117*v*sin(v*5+j+t))
    g.quad(fold(jj/8,kk/8),fold((jj+1)/8,kk/8),fold((jj+1)/8,(kk+1)/8),fold(jj/8,(kk+1)/8),'赤')
 for k in [-1,1]:label('东 莞 中 学',(48,s*10.2+k*.864,6.11),1.2,lc,'校名',pi if k>0 else 0)
for x,y in [(35,12),(59,-12)]:
 B(x,y,.1,6,4,3.51,'瓷砖');B(x,y,3.61,6.57,4.59,.27,'灰墙')
 for k in [-1,1]:pane(g,x,y+k*2.06,1.15,5.64,1.94,'蓝玻')
g.put('南北校门 · 题字与旗帜',lc)
g=G();B=g.box
B(70,0,5.23,5.28,28,.76,'灰墙')
for s in [-1,1]:
 B(70+s*2.53,0,6,.13,28,.12,'铁')
 for y in np.arange(-13,14,.22):B(70+s*2.5,y,6,.15,.042,1.25,'铁')
 for j in [-1,1]:g.cyl(70+1.81*s,j*7.61,.12,.46,5.25,'石柱')
 stairs(g,70,s*18.47,.13,5.86,5.2,9.04,0,-s,34)
g.put('人行天桥与两侧踏步',lc)
g=G();B=g.box
B(42,82,.08,53,41,.06,'灰墙')
p=Panels()
p.skin([(17,61,.149),(68,61,.149),(68,102,.149),(17,102,.149)],'石铺广场')
p.put('中庭 · 透视校正的实拍铺地',lc)
for x in np.arange(-1,108,3):B(x,19,.083,.035,18,.009,'灰墙')
for y in np.arange(11,29,3):B(53,y,.083,109,.031,.009,'灰墙')
for x in [-2,16,34,75,93,108]:
 B(x,26,.1,6.45,2.54,.34,'石柱');B(x,26,.44,6.06,2.25,.49,'草深')
for x,y in [(-58,113),(-35,107)]:
 for s in [-1,1]:
  for t in [-1,1]:g.cyl(x+s*2.22,y+t*2.22,.12,.16,3.33,'砖红')
 hip(g,x,y,3.45,6.35,6.35,2.17,'旧红')
g.put('庭院铺装 · 中庭花圃',lc)
# multi-lobed crowns
trees='09 古樟群 · 棕榈与庭院'
def crown(g,x,y,z,r,h,m):
 v=[];f=[];n=10
 for j in range(7):
  a=(j+.04)/6.08*pi-pi/2
  for i in range(n):
   t=2*pi*(i+.5*(j%2))/n;l=rnd(.85,1.16)
   v.append((x+r*cos(t)*cos(a)*l,y+r*sin(t)*cos(a)*l,z+h*sin(a)*l))
   if j:
    k=j*n+i;b=j*n+(i+1)%n
    f.extend([(k-n,b-n,b),(b,k,k-n)])
 g.add(v,f,m)
 # canopy clusters with branching sprays
 for i in range(108):
  q=rnd(0,6.283);p=rnd(-1.18,1.23);d=rnd(.84,1.18)
  u=x+r*d*cos(q)*cos(p);v=y+r*d*sin(q)*cos(p);w=z+h*d*sin(p)
  for j in range(3):
   t=q+2.095*j;dx=rnd(.21,.44)*cos(t);dy=rnd(.21,.44)*sin(t);dz=rnd(-.16,.24)
   l=rnd(.28,.62)
   g.quad((u,v,w),(u+dx*.53-dy*l,v+dy*.53+dx*l,w+dz*.51+.045),(u+dx,v+dy,w+dz),(u+dx*.53+dy*l,v+dy*.53-dx*l,w+dz*.51),m if random.random()<.81 else '叶'+str(random.choice([1,2,4,5])))
def tree_model(i):
 g=G();g.cyl(0,0,0,.24,4.56,'树干',10)
 for j in range(8):
  a=j*2.4;r=rnd(1.3,2.95);x,y=r*cos(a),r*sin(a);z=rnd(5,7.42)
  g.beam((0,0,rnd(1.95,3.34)),(x,y,z),.18,.19,'树干')
  for t in range(5):
   u,v=x+rnd(-1.1,1.1),y+rnd(-1.1,1.1)
   crown(g,u,v,z+rnd(-.6,.8),rnd(1.24,1.92),rnd(1.1,1.95),'叶'+str(random.choice([i,i,i,(i+1)%8])))
 crown(g,0,0,7.32,2.72,2.21,'叶'+str(i))
 return g.mesh('樟树冠 '+str(i))
tm=[tree_model(i) for i in range(8)]
def tree(x,y,h=8,z=.1):
 o=put(random.choice(tm),'乔木',trees,(x,y,z),rnd(0,6.28));o.scale=(h/10,h/10,h/9.3)
for x,y,h in [(-74,43,10),(-46,42,9),(-43,38,6),(17,99,11),(18,74,10),(18,86,9),(35,98,11),(50,98,10),(22,58,7),(80,-13,12),(62,-142,10),(-13,98,9),(110,59,9),(-33,86,9),(112,99,8),(134,80,11),(34,17,7),(14,18,12),(-3,16,10),(-26,15,8),(-83,17,8)]:tree(x,y,h)
for y in (74.4,91.1):
 for x in [76,83,91]:tree(x,y,rnd(4,7))
for x in range(-90,126,10):
 if 26<x<84:continue
 tree(x,9.9,rnd(5,9))
 if x<36 and x>-45:tree(x,-9.59,rnd(5,8))
for j in range(40):tree(rnd(-77,-23),rnd(97,124),rnd(9,17))
for j in range(38):tree(rnd(-105,-51),rnd(-181,-119),rnd(7,14))
for j in range(14):tree(-101,rnd(28,147),rnd(6,12))
for j in range(14):tree(123+rnd(-.8,1.5),rnd(-166,-66),rnd(6,10))
for j in range(16):tree(rnd(66,116),rnd(-181,-169),rnd(8,13))
for y in range(-67,-17,7):tree(60,y,rnd(4.5,6.4))
g=G();B=g.box
for s in [-1,1]:
 for i in range(3):
  x=53.19;y=cy+s*(10.1+2.63*i);h=rnd(12,15);g.cyl(x,y,.12,.18,h,'树干',10)
  for j in range(18):
   a=2.4*j;r=rnd(2.4,4.4)
   def leaf(t,k):return (x+r*t*cos(a)-k*sin(a),y+r*t*sin(a)+k*cos(a),h+5*t-7.8*t*t)
   for l in range(7):
    t=l/7;u=(l+1)/7
    g.quad(leaf(t,-.55*sin(t*pi)),leaf(u,-.55*sin(u*pi)),leaf(u,.55*sin(u*pi)),leaf(t,.55*sin(t*pi)),'叶'+str(j%4))
g.put('体育馆前棕榈',trees)





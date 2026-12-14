gc=D.collections['07 南区 · 体育馆']
gx=group(gc,'18 · 银顶体育馆外壳')
for n in ['体育馆 · 双层银色屋盖与中脊','体育馆 · 玻璃入口与屋脊收边','分块挂板 · 筒柱弧拱、旗台与照壁示意','体育馆 · 玻璃幕墙与环柱','泳池附馆 · 拱顶']:remove(n)
cx,cy=87.6,-110.24
org=(cx,cy,0)
grain('银顶 · 铝合金','e5e7ea',.31,(3,4,5),.056,.39)
grain('香槟釉','c8bbae',.52,(3,5,6),.23)
grain('檐口灰板','cacbca',.46,(6,9,12),.15,.26)
grain('外廊米砖','b89e86',.61,(4,4,5),.23)
trans('湖绿幕窗','21565e',.25)
material('暗沟','544c49',.44,.44)
material('索桁架','6d7376',.41,.54)
M='银顶 · 铝合金'
def meshgrid(g,func,u,v,m):
 pts=[func(x,y) for x in u for y in v];n=len(v)
 g.add(pts,[(a,a+n,a+n+1,a+1) for i in range(len(u)-1) for j in range(n-1) for a in [i*n+j]],m)
def close_edges(g,func,ts,m,w=.023,h=.028):
 q=[func(t) for t in ts]
 for a,b in zip(q,q[1:]):g.beam(a,b,w,h,m)
def point(t,r=1):
 a,b=cos(t),sin(t);den=(abs(a)**1.742+abs(b)**1.742)**(1/1.742)
 x=28.42*r*a/den;y=30.36*r*b/den
 return (x,y,33.317-.01591*x*x-.00939*y*y)
g=G()
ang=np.linspace(0,2*pi,193)
g.cyl(0,0,33.303,.046,.014,M,16)
meshgrid(g,point,ang,np.linspace(.001,1,27),M)
for j,a in enumerate(np.linspace(0,2*pi,313)[:-1]):
 close_edges(g,lambda r:point(a,r),np.linspace(.018,.912,18),'檐口灰板',.034,.041)
 if j%2==0:close_edges(g,lambda r:point(a,r),np.linspace(.93,1.002,4),'索桁架',.036,.03)
for j in range(192):
 a,b=ang[j:j+2]
 p,q=point(a),point(b)
 g.quad(p,q,(*q[:2],q[2]-.273),(*p[:2],p[2]-.273),'檐口灰板')
 g.beam(p,q,.125,.068,'钛银')
 for u in [.908,.924]:
  g.beam(point(a,u),point(b,u),.094,.054,'暗沟')
 g.quad(*[tuple(np.array(point(x,r))+[0,0,.024]) for x,r in [(a,.907),(a,.925),(b,.925),(b,.907)]],'暗沟')
 p,q=point(a,.828),point(b,.828)
 g.quad((*p[:2],p[2]-.29),(*q[:2],q[2]-.29),(*point(b)[:2],point(b)[2]-.26),(*point(a)[:2],point(a)[2]-.26),'檐口灰板')
g.put('主屋面 · 四向圆角垂檐和放射锁边',gx,org)
# variable-width axial valley and two pointed wing shells
for s in [-1,1]:
 g=G()
 def leaf(t,f):
  k=abs(t);x=26.17*t
  inner=.382+7.84*k**2.66;outer=12.61-4.388*k**2.76
  y=inner*(1-f)+outer*f
  zi=35.36-12.746*k**2.23
  zo=33.357-.01591*x*x-.00939*outer*outer+.48*k**4
  z=zi*(1-f)+zo*f+.32*sin(pi*f)*(1-k*k)
  return (x,s*y,z)
 ts=np.linspace(-1,1,117);vs=np.linspace(0,1,14)
 meshgrid(g,leaf,ts,vs,M)
 for t in ts[1:-1]:
  close_edges(g,lambda f:leaf(t,f),vs,'檐口灰板',.039,.043)
 for f in [0,1]:
  close_edges(g,lambda t:leaf(t,f),ts,'灰银边',.077,.067)
 def foot(t):
  x,y,z=leaf(t,0);return (x,y,33.317-.01591*x*x-.00939*y*y-.04)
 for j in range(116):
  a,b=ts[j:j+2]
  p,q=leaf(a,0),leaf(b,0)
  u,w=foot(a),foot(b)
  g.quad(p,q,w,u,'磨砂黑')
  if j%2==0:
   b=ts[j+2];q=leaf(b,0);w=foot(b)
   for h,k in [(p,u),(p,w),(q,u),(u,w)]:rod(g,h,k,.049,'灰银边')
 g.put(('南' if s<0 else '北')+'翼 · 叶片曲面和中央开缝桁架',gx,org)
# lower paired wings
for s in [-1,1]:
 g=G();B=g.box
 def apron(t,r):
  a=1.40*t
  X=28.67*sin(a)-1.76*t**19;Y=6.6+34.44*cos(a)-1.371*t**16
  # visible endpoints return to building in plan
  X0=24.85*sin(1.061*t);Y0=23.49*cos(1.061*t)
  return (X*r+X0*(1-r),s*(Y*r+Y0*(1-r)),17.614-1.951*r**1.22)
 ts=np.linspace(-1,1,155);rs=np.linspace(0,1,12)
 meshgrid(g,apron,ts,rs,M)
 for t in ts:
  close_edges(g,lambda r:apron(t,r),np.linspace(.005,.93,10),'灰银边',.032,.046)
 def trim(t,f):
  x,y,z=apron(t,1)
  return (x+.29*sin(f)*sin(1.40*t),y+.28*s*sin(f)*cos(1.40*t),z-.396*(1-cos(f)))
 meshgrid(g,trim,ts,np.linspace(0,pi,9),'檐口灰板')
 for j,t in enumerate(ts[:-1]):
  a,b=t,ts[j+1]
  g.beam(apron(a,.927),apron(b,.927),.129,.079,'暗沟')
  if j%2==0:close_edges(g,lambda r:apron(t,r),[.928,1.001],'铁',.041,.035)
  g.quad(trim(a,pi),trim(b,pi),(*apron(b,0)[:2],16.82),(*apron(a,0)[:2],16.82),'檐口灰板')
 for t in [-1,1]:
  for a,b in zip(rs,rs[1:]):
   p,q=apron(t,a),apron(t,b)
   g.quad(p,q,(*q[:2],q[2]-.79),(*p[:2],p[2]-.79),'檐口灰板')
 g.put(('南' if s==-1 else '北')+'挑檐 · 弯边雨棚及暗沟',gx,org)
# curtain glass and segmented stone-clad posts
g=G();B=g.box
def wall(t,z):return (24.87*cos(t),23.63*sin(t),z)
def high(t):
 a=atan2(23.63*sin(t)/30.36,24.87*cos(t)/28.62);den=(abs(cos(a))**1.742+abs(sin(a))**1.742)**(1/1.742)
 r=den*hypot(23.63*sin(t)/30.36,24.87*cos(t)/28.62)
 return point(a,1)[2]+(1-r)/.172*(point(a,.828)[2]-point(a,1)[2])-.34
for i in range(144):
 a=i*pi/72;b=(i+1)*pi/72
 p,q=wall(a,3.82),wall(b,3.82)
 h=high(a)
 g.quad(p,q,wall(b,high(b)),wall(a,h),'湖绿幕窗')
 g.cyl(*p,.045,h-3.82,'铁',7)
 for z in np.arange(5.13,min(h,high(b))-.18,1.325):
  g.beam(wall(a,z),wall(b,z),.139,.046,'铁')
 if i%6==3:
  x,y,_=p;az=atan2(23.63*cos(a),-24.87*sin(a))
  B(x,y,3.82,.976,.63,h-3.82,'铁',az)
  for j in range(16):B(x,y,3.82+(h-3.82)*j/16,1.021,.674,(h-3.82)/16-.023,'瓷砖',az)
for s in [-1,1]:
 for j in [-3,-2,-1,0,1,2,3]:
  a=(pi if s==-1 else 0)+j*.101
  x,y,_=wall(a,3.82);az=a+pi/2
  B(x,y,3.82,2.38,.352,2.79,'框',az)
  for k in [-1,1]:B(x-k*.54*sin(a),y+k*.54*cos(a),4.09,.993,.393,2.26,'湖绿中空玻璃',az)
 for k in [-1,1]:
  x,y,z=wall(k*.93+(pi if s==-1 else 0),3.82)
  B(x,y,z,3.14,.416,2.83,'赭红',k*.93+pi/2)
g.put('体育馆 · 收分玻璃幕墙和分段竖梃',gx,org)
# tiled podium and concourse
g=G();B=g.box
B(-.21,0,.03,53.47,67.54,3.692,'暖釉')
B(-.21,0,3.704,53.47,67.57,.098,'芝麻灰')
B(-30.21,0,.01,6.65,49,.0+3.79,'暖釉')
for i in range(51):
 for j in range(57):
  x=(i-25)*1.178-3.45;y=(j-28)*1.184
  if x<-26.7 and abs(y)>24:continue
  B(x,y,3.778,1.172,1.178,.042,random.choice(['外廊米砖','外廊米砖','外廊米砖','外廊米砖','外廊米砖']))
# arched colonnade
for s in (-1,1):
 pts=[]
 for t in np.linspace(-1.315,1.315,15):
  x,y=25.41*sin(t),s*(5.98+27.46*cos(t));pts.append((x,y))
  g.cyl(x,y,3.81,.644,10.17,'白墙',24)
  for j in range(10):g.cyl(x,y,4.63+.932*j,.65,.025,'灰墙',22)
  for j in range(3):g.cyl(x,y,3.82+.129*j,.913-.074*j,.126,'灰墙',28)
  g.cyl(x,y,13.039,.689,1.97,'灰墙',24)
 for (x,y),(u,v) in zip(pts,pts[1:]):
  az=atan2(v-y,u-x)
  def arch(t,h,k):return (x+(u-x)*t-k*sin(az),y+(v-y)*t+k*cos(az),h)
  for j in range(12):
   a,b=j/12,(j+1)/12
   def ht(t):return 13.268+1.86*sqrt(max(0,1-(2*t-1)**2))
   for k in [-.55,.55]:
    g.quad(arch(a,ht(a),k),arch(b,ht(b),k),arch(b,16,k),arch(a,16,k),'灰墙')
   g.quad(arch(a,ht(a),-.55),arch(b,ht(b),-.55),arch(b,ht(b),.55),arch(a,ht(a),.55),'石柱')
# front porch, guardrails and stairs
B(-29,0,13.24,11.83,16.52,.594,'露台风化石')
for k in [-1,1]:
 g.cyl(-32.759,k*6.38,3.52,.51,9.89,'灰墙',22)
 B(-32.72,k*6.38,3.498,5.17,4.01,.303,'外廊米砖')
 B(-28.91,k*8.089,13.79,11.78,.222,.207,'石柱')

 for j in range(2):
  start=24.11+5.246*j
  for i in range(12):
   z=3.82-((j*12)+i+1)*3.661/24
   y=k*(start+(i+.5)*.355)
   B(-30.76,y,.085,5.83,.357,z-.08,'香槟釉')
   B(-30.76,y,z-.071,5.62,.355,.074,'外廊米砖')
   B(-30.76,y+.156*k,z-.005,5.61,.034,.013,'灰银边')
   for x in [-33.56,-27.98]:B(x,y,.08,.243,.363,z+.565,'暖釉')
  for x in [-33.49,-31.68,-29.85,-28.038]:
   path=[(x,k*(start+i*.355),3.82-(j*12+i)*3.661/24) for i in range(13)]
   for xx,yy,zz in path[::3]:g.cyl(xx,yy,zz-.182,.026,1.16,'镜面钢',9)
   for h in [.59,.968]:chain(g,[(xx,yy,zz+h)for xx,yy,zz in path],.032,'镜面钢')
 B(-30.76,k*28.86,.092,5.84,1.052,1.894,'外廊米砖')
 B(-27.412,k*29.05,.09,.64,10.03,4.63,'暖釉')
 B(-34.166,k*24.241,.085,.87,19.54,.133,'草深')
 for j in range(61):
  x=-34.32+rnd(-.26,.31);y=k*rnd(15.3,33.71);g.cyl(x,y,.196,.21,rnd(.213,.547),'叶2' if j%3 else '叶3',7)
 for j in range(19):
  y=k*(14.3+j*.53);B(-33.582,y,3.82,.059,.072,1.06,'铁')
 for h in [4.05,4.78]:B(-33.582,19*k,h,.074,9.577,.072,'铁')
B(-34.799,0,13.81,.207,16.4,.238,'石柱')
B(-33.921,0,.08,1.15,26.6,3.74,'香槟釉')
B(-34.812,0,.12,.594,26.42,.39,'石柱')
B(-34.821,0,.51,.569,26.407,.049,'草深')
for k in [-1,1]:
 B(-34.21,k*13.96,.09,1.61,1.53,4.461,'米灰花岗岩')
 for j in range(3):B(-34.21,k*13.96,4.55+j*.106,1.71-.184*j,1.715-.184*j,.11,'米灰花岗岩')
 for j in range(7):g.cyl(-34.21,k*13.96,4.86+.081*j,.393+.071*j,.08,'灰砖',24)
for j in range(2):
 for k in range(16):B(-34.55,-12.58+k*1.674,.64+1.549*j,.054,1.671,1.546,'米灰花岗岩')
for j in range(16):
 B(-34.417,-12.36+j*1.649,3.81,.036,.032,.579,'镜面钢')
for j in [.16,.48]:B(-34.419,0,3.82+j,.052,26.72,.042,'镜面钢')
for j in range(3):
 x=-34.28;y=-18.76-1.94*j
 g.cyl(x,y,3.821,.068,13.17,'镜面钢',12)
 def flag(t,k):return (x-2.35*t,y+.24*sin(t*8.+k+j),16.86-.23*t-1.477*k+.12*sin(8*t+j))
 meshgrid(g,flag,np.linspace(0,1,15),np.linspace(0,1,7),'赤')
for k in [-1,1]:
 for j in range(6):
  B(-24.36,(j-2.5)*1.02,3.84,.179,.965,2.573,'湖绿中空玻璃')
  B(-24.48,(j-2.5)*1.02,5.216,.04,.889,.027,'古铜金')
  B(-24.831,(j-2.5)*1.04,3.84,.263,.068,2.68,'钛银')
 B(-24.862,3.162*k,3.83,.482,.51,3.29,'瓷砖')
 B(-24.862,0,6.63,.44,6.54,.521,'瓷砖')
 B(-34.94,k*6.31,.088,.201,11.822,.487,'草深')
for car in D.objects:
 if car.name.startswith('场边停车') and -137<car.location.y<-90:
  car.hide_viewport=True;car.hide_render=True
g.put('台地 · 米砖、拱廊圆柱、入口雨棚与旗台',gx,org)


make('annex')


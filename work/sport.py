sc='06 南区 · 操场'
def rect(g,x,y,z,w,d,l=.094,m='线'):
 for s in [-1,1]:
  g.box(x+s*w/2,y,z,l,d,.014,m);g.box(x,y+s*d/2,z,w,l,.014,m)
def hoop(g,x,y,z,s):
 g.box(x,y+s*1.3,z,.86,1.62,.43,'青')
 g.beam((x,y+s*1.8,z+.4),(x,y+s*.6,z+3.26),.16,.13,'青')
 g.box(x,y-s*.25,z+3.26,.15,2.45,.16,'青')
 g.box(x,y-s*1.15,z+2.91,1.83,.09,1.08,'白墙');g.box(x,y-s*1.15,z+3,1.66,.11,.9,'雨棚')
 g.arc(x,y-s*1.45,z+3.05,.23,.05,.04,'赤',n=18)
def court(g,x,y,z,half=False,wood=False):
 d=14 if half else 28
 g.box(x,y,z,15,d,.018,'木地板' if wood else '翠');z+=.022
 rect(g,x,y,z+.019,15,d)
 if not half:
  g.cyl(x,y,z,1.8,.012,'红土',36);g.arc(x,y,z+.02,1.8,.09,.013,'线')
  g.box(x,y,z+.02,15,.095,.012,'线')
 for s in ([-1] if half else [-1,1]):
  a=y+s*d/2
  g.box(x,a-2.9*s,z,4.8,5.8,.014,'红土');rect(g,x,a-2.9*s,z+.02,4.8,5.8)
  g.arc(x,a-5.8*s,z+.02,1.8,.084,.011,'线',n=32)
  g.arc(x,a-s*1.52,z+.023,6.62,.088,.01,'线',pi if s==1 else 0,2*pi if s==1 else pi,n=42)
  for v in [-1,1]:g.box(x+v*6.62,a-s*.76,z+.02,.087,1.52,.012,'线')
  hoop(g,x,a,z,s)
def fence(g,x,y,w,d,h=4):
 for s in [-1,1]:
  for u in np.linspace(x-w/2,x+w/2,int(w/2.6)+1):g.box(u,y+s*d/2,.13,.085,.085,h,'框')
  for v in np.linspace(y-d/2,y+d/2,int(d/2.6)+1):g.box(x+s*w/2,v,.13,.085,.085,h,'框')
  for i in range(12):
   g.box(x,y+s*d/2,.2+h*i/11,w,.025,.024,'框');g.box(x+s*w/2,y,.2+h*i/11,.024,d,.025,'框')
g=G();B=g.box
B(0,-95,0,89,171,.09,'草深')
for r,m,z in [(44,'跑道',.09),(36.6,'场绿',.116)]:
 B(0,-95,z,2*r,83,.025,m)
 for y in [-53.5,-136.5]:g.cyl(0,y,z,r,.023,m,132)
B(-39.4,-78,.128,9.87,132,.02,'跑道')
for i in range(7):
 r=36.6+i*1.22
 for y,a in [(-53.5,0),(-136.5,pi)]:g.arc(0,y,.157,r,.13,.01,'线',a,a+pi,n=104)
 for s in [-1,1]:B(s*r,-95,.156,.13,83,.01,'线')
for i in range(9):B(-44+i*1.22,-78,.159,.12,130,.01,'线')
for y in [-17,-19,-21,-23,-137,-139,-141,-143]:B(-39.1,y,.16,9.81,.085,.014,'线')
B(0,-53,.149,71,29,.025,'跑道');g.cyl(0,-53.5,.142,36.4,.02,'跑道',132)
B(0,-36,.164,43,.17,.018,'线');B(19.9,-36,.165,8.6,3.66,.016,'沙')
for i in range(12):B(0,-88-(i+.5)*5.35,.165,71,5.352,.015,'绿茵' if i%2 else '操场草色')
rect(g,0,-119,.191,55,60,.135);g.arc(0,-119,.194,5.9,.13,.018,'线');B(0,-119,.19,55,.14,.015,'线')
for s in [-1,1]:
 y=-119+s*30
 for w,d in [(29,12.4),(13.5,4.18)]:rect(g,0,y-s*d/2,.196,w,d,.125)
 for x in [-3,3]:B(x,y,.19,.12,.14,2.35,'线')
 B(0,y,2.52,6.12,.15,.15,'线')
 for x in np.arange(-3,3.1,.4):g.beam((x,y,2.49),(x,y+s*1.82,.2),.026,.03,'线')
rect(g,0,-160.7,.17,30,17);g.arc(0,-160.7,.174,2.96,.09,.013,'线')
B(0,-160.7,.174,.1,17,.02,'线')
g.put('六道环形跑道 · 八道直道与足球场',sc)
g=G()
for x in [-26.05,-8.75,8.75,26.05]:
 court(g,x,-57.6,.186);court(g,x,-79,.186,True)
g.box(91,-40.35,.06,55.4,60,.07,'跑道')
for x in [73.4,91.13]:
 for y in [-54.4,-25.6]:court(g,x,y,.144)
for x,y in [(109,-55),(109,-26),(51.9,-167.4)]:
 g.box(x,y,.13,16.4,28.2,.026,'跑道')
 g.box(x,y,.156,10.3,21.7,.025,'场绿')
 rect(g,x,y,.183,10.29,21.7)
 for s in [-1,1]:g.box(x,y+s*3,.186,10.3,.1,.012,'线');g.cyl(x+5.28*s,y,.2,.072,2.56,'框')
 for j in range(7):g.box(x,y,1.55+.16*j,10.6,.029,.029,'线')
 fence(g,x,y,15.9,28.3)
g.put('篮球场 · 半场 · 排球与网球',sc)
gc='07 南区 · 体育馆'
# ribbed double shell
cx,cy=87.6,-110.2
def shell(t,r,top=True):
 co,si=cos(t),sin(t)
 if top:return (cx+28.2*r*co,cy+26.45*r*si*(1-.39*co**2),24.25+9.25*(1-r*r)+2.64*co**2*r**2)
 return (cx+25.6*r*co,cy+39.3*r*si,15.18-1.89*r*r)
g=G()
for high in [False,True]:
 for i in range(144):
  a=i*pi/72;b=(i+1)*pi/72
  for j in range(16):
   if not high and j<9:continue
   r=j/16;rr=(j+1)/16
   if not high:
    if abs(sin(a))<.25:continue
    def edge(q):return .995/hypot(25.6*cos(q)/24.75,39.3*sin(q)/(23.3*(1-.26*cos(q)**2)))
    r=min(edge(a),.992)+(1-min(edge(a),.992))*(j-9)/7;rr=min(edge(a),.992)+(1-min(edge(a),.992))*(j-8)/7
   u,v,w,t=[shell(l,f,high) for l,f in [(a,r),(a,rr),(b,rr),(b,r)]]
   g.quad(u,v,w,t,'银板' if j!=14 else '灰墙')
   g.beam(u,v,.092,.088,'铁')
   if j==15:g.beam(v,w,.27,.39,'钛银')
# folded spine
def fin(u,v):
 k=1-u*u
 return (cx+27.8*u,cy+v*8*k,26.98+7.12*k+(1-abs(v))*1.73*k-2.22*abs(v)*k**2)
for i in range(64):
 for j in range(18):
  a,b=i/32-1,(i+1)/32-1;t,u=j/9-1,(j+1)/9-1
  p,q,r,s=fin(a,t),fin(b,t),fin(b,u),fin(a,u)
  g.quad(p,q,r,s,'钛银');g.beam(p,s,.045,.048,'灰墙')
  if j in [0,17]:g.beam(p if j==0 else s,q if j==0 else r,.16,.19,'框')
g.put('体育馆 · 双层银色屋盖与中脊',gc+'/屋盖')
g=G();B=g.box
B(cx,cy,0,62,68.3,3.5,'石柱');B(cx,cy,3.5,62.35,68.7,.32,'铺石')
for i in range(120):
 a=i*pi/60;b=(i+1)*pi/60
 def hull(t,z):return (cx+24.75*cos(t),cy+23.3*sin(t)*(1-.26*cos(t)**2),z)
 p,q=hull(a,3.82),hull(b,3.82)
 g.quad(p,q,hull(b,26.68),hull(a,26.68),'幕墙')
 g.cyl(*p,.079 if i%5 else .51,23,'铁' if i%5 else '瓷砖',8)
 for j in range(1,11):g.beam(hull(a,3.82+2*j),hull(b,3.82+2*j),.21,.108,'铁')
for s in [-1,1]:
 for t in np.linspace(.33,pi-.33,14):
  x,y=cx+23.15*cos(t),cy+s*34.05*sin(t)
  g.cyl(x,y,3.82,.54,9.64,'白墙',16);g.cyl(x,y,3.82,.74,.36,'灰墙')
  g.cyl(x,y,12.98,.94,.49,'白墙')
 stairs(g,56,cy+s*21,.15,3.67,6.5,8.4,1,1,22)
B(59,cy,12.4,11.2,16.7,.72,'石柱')
for y in [cy-6.45,cy+6.45]:g.cyl(55.7,y,3.6,.44,8.8,'灰墙')
for y in [cy-11.1,cy+11.1]:g.cyl(56.4,y,3.66,.77,.95,'灰砖')
B(56.57,cy,.33,.22,28,2.88,'白墙')
g.put('体育馆 · 玻璃幕墙与环柱',gc)
g=G();B=g.box
B(cx,cy,3.82,29,34,.035,'木地板');court(g,cx,cy,3.87,False,True)
for s in [-1,1]:
 for i in range(8):
  x=cx+s*(11+i*.84);B(x,cy,3.87,.85,24,.39*(i+1),'灰墙')
  for j in range(36):
   if j%12==0:continue
   y=cy+(j-17.5)*.63;B(x,y,4.27+i*.39,.51,.52,.25,'海蓝');B(x+s*.24,y,4.51+i*.39,.064,.52,.45,'椅')
for y in np.arange(cy-15,cy+16,3.75):
 for x in np.arange(-15,15,3):
  def pt(t):return (cx+t,y,22-t*t*.011)
  g.beam(pt(x),pt(x+3),.19,.31,'铁');B(cx+x,y,18,.14,.14,pt(x)[2]-18,'铁');B(cx+x+1.5,y,18,3,.12,.18,'框')
  if x%6==0:B(cx+x,y,17.92,1.52,.67,.07,'灯')
g.put('内场 · 木地板看台与屋架推定',gc+'/室内推定')
g=G();B=g.box
B(97,-151,.14,35,25,.22,'瓷砖')
B(97,-154,.37,25,12.8,.12,'水')
for i in range(6):B(97,-159.3+i*2.12,.504,25,.095,.082,'黄' if i%2 else '线')
for s in [-1,1]:
 B(97,-151+s*12.5,.18,35,.14,13.78,'瓷砖');pane(g,97,-151+s*12.61,4,34,5.3,'蓝玻',26)
 B(97+s*17.5,-151,.14,.22,25,13.3,'白墙')
 for y in np.arange(-161,-139,1.42):B(97+s*17.64,y,4.21,.08,1.17,6.68,'玻璃')
g.put('泳池附馆 · 泳道推定',gc)
g=G()
for j in range(44):
 x=79.3+j*.81;g.box(x,-151,13.25+.99*(1-((x-97)/18)**2),.84,26,.23,'钛银')
g.put('泳池附馆 · 拱顶',gc+'/屋盖')





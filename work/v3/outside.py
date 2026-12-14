# stadium envelope
ext=group(gc,'15 · 弧廊、金属檐口和场前广场')
metal=grain('卷边铝镁板','dddfe0',.355,(21,7,3),.076,.39)
grain('米灰花岗岩','aa9584',.55,(5,4,7),.26)
grain('露台风化石','9f998e',.68,(.6,.6,.5),.53)
trans('湖绿中空玻璃','206070',.195)
# wrap curtain wall at eaves, substitute folded sheet for sparse seams
code=src('sport').split('# ribbed double shell')[1].split("g.put('体育馆 · 双层")[0]
code=code.replace("g.beam(u,v,.092,.088,'铁')","g.beam(u,v,.049,.058,'卷边铝镁板')").replace("'银板' if j!=14 else '灰墙'","'卷边铝镁板' if j!=14 else ('铁' if high else '卷边铝镁板')").replace("g.beam(p,s,.045,.048,'灰墙')","g.beam(p,s,.037,.062,'钛银')")
code=code.replace("v*8*k","v*10.36*k").replace("2.22*abs(v)","1.29*abs(v)").replace("j!=14","j!=14 or not high").replace("j!=14 or not high","j!=14 or not high")
code=code.replace("g.beam(u,v,.049,.058,'卷边铝镁板')","if j>=14:g.beam(u,v,.04,.058,'灰墙')").replace("if j!=14 or not high","if True")
exec(code)
for top in [True,False]:
 for x in np.arange(-23.95,24.05,.484):
  R=28.2 if top else 25.6;S=26.45 if top else 39.3
  l=sqrt(max(0,.91**2-(x/R)**2));start=0 if top else sqrt(max(0,1-(x/24.75)**2))*.52
  if start>=l:continue
  for d in [-1,1]:
   def at(y):
    r=hypot(x/R,y);a=atan2(y*d,x/R);u,v,z=shell(a,r,top)
    return (u,v,z-.008)
   for a in range(13):
    p,q=at(start+(l-start)*a/13),at(start+(l-start)*(a+1)/13)
    g.beam(p,q,.042,.056,'钛银');g.beam((p[0]+.021,p[1],p[2]),(q[0]+.021,q[1],q[2]),.022,.045,'铁')
for top in (False,True):
 for i in range(144):
  a=i*pi/72;b=a+pi/72
  if not top and abs(sin(a))<.25:continue
  def rim(t,u):
   x,y,z=shell(t,1,top)
   return (x+.345*cos(t)*sin(u),y+.345*sin(t)*sin(u),z+.074-.48*(1-cos(u)))
  for j in range(7):
   u,v=j*pi/7,(j+1)*pi/7
   g.quad(rim(a,u),rim(a,v),rim(b,v),rim(b,u),'卷边铝镁板')
   g.beam(rim(a,v),rim(a,u),.025,.019,'铁')
  for j in [.91,.923]:
   p,q=[shell(t,j,top) for t in (a,b)]
   g.beam(p,q,.08,.105,'枪黑')
D.objects['体育馆 · 双层银色屋盖与中脊'].data=g.mesh('银壳 · 锁边肋与卷口')
code=src('sport').split("g.put('体育馆 · 双层银色屋盖与中脊',gc+'/屋盖')")[1].split("g.put('体育馆 · 玻璃幕墙")[0]
code=code.replace("B(59,cy,12.4","B(59,cy,12.4").replace("stairs(g,56,cy","stairs(g,52.34,cy").replace("hull(b,26.68),hull(a,26.68),'幕墙'","hull(b,24.06+2.51*cos(b)**2),hull(a,24.06+2.51*cos(a)**2),'湖绿中空玻璃'").replace("g.cyl(*p,.079 if i%5 else .51,23,'铁' if i%5 else '瓷砖',8)","g.cyl(*p,.053,20.2+2.49*cos(a)**2,'铁',8)").replace("B(59,cy,12.4,11.2,16.7,.72,'石柱')","B(59,cy,12.4,11.2,16.7,.72,'露台风化石')").replace("B(56.57,cy,.33,.22,28,2.88,'白墙')","B(56.57,cy,.33,.22,28,2.88,'米灰花岗岩')").replace('g.cyl(x,y,3.82,.54,9.64','g.cyl(x,y,3.82,.607,9.45')
exec(code)
D.objects['体育馆 · 玻璃幕墙与环柱'].data=g.mesh('体育馆主体 · 上沿随檐口收分')
g=G();B=g.box
for i in range(24):
 a=i*pi/12;u,v,_=hull(a,0);az=atan2(hull(a+.01,0)[1]-v,hull(a+.01,0)[0]-u)
 h=20.33+2.44*cos(a)**2
 for j in range(17):
  B(u,v,3.82+h*j/17,.982,.817,h/17-.018,'瓷砖',az)
 B(u,v,3.82,.957,.751,h,'灰墙',az)
for s in [-1,1]:
 pts=[]
 for t in np.linspace(.33,pi-.33,14):
  x,y=cx+23.15*cos(t),cy+s*34.05*sin(t)
  pts.append((x,y))
  for j in range(9):g.cyl(x,y,4.756+.893*j,.614,.022,'灰墙',24)
  for j in range(3):g.cyl(x,y,3.821+j*.113,.849-j*.063,.111,'石柱',24)
  g.cyl(x,y,11.937,.635,1.07,'灰墙',24)
 for (x,y),(u,v) in zip(pts,pts[1:]):
  az=atan2(v-y,u-x);r=hypot(v-y,u-x)
  def arch(t,h,k):
   return (x+(u-x)*t-k*sin(az),y+(v-y)*t+k*cos(az),h)
  for j in range(16):
   a,b=j/16,(j+1)/16;za=10.972+1.87*sqrt(max(0,1-(2*a-1)**2));zb=10.972+1.87*sqrt(max(0,1-(2*b-1)**2))
   for k in [-.477,.477]:g.quad(arch(a,za,k),arch(b,zb,k),arch(b,13.539,k),arch(a,13.539,k),'灰墙')
   g.quad(arch(a,za,-.477),arch(b,zb,-.477),arch(b,zb,.477),arch(a,za,.477),'石柱')
  if abs(x-cx)<15.4:
   t=atan2(s*abs((y+v)*.5-cy)/34,((x+u)*.5-cx)/23)
   xx,yy,_=hull(t,0);angle=atan2(hull(t+.01,0)[1]-yy,hull(t+.01,0)[0]-xx)
   B(xx,yy,3.84,2.26,.461,2.62,'赭红',angle)
   for k in [-1,1]:B(xx+k*.55*cos(angle),yy+k*.55*sin(angle),4.41,.929,.482,1.937,'玻璃',angle)
 for i in range(11):
  y=cy+s*(14.02+i*.739)
  B(56.565,y,.183,.254,.186,4.39,'石柱')
 for j in [3.899,4.501]:B(56.51,cy+s*17.765,j,.144,7.66,.122,'铁')
for s in [-1,1]:
 for j in range(7):
  u=53.57+1.423*j;B(u,cy+8.24*s,13.12,1.4,.146,.158,'云石')
for i in range(13):B(53.46,cy+1.275*(i-6),13.115,.186,1.266,.158,'云石')
for j in range(14):
 B(56.402,cy+2*(j-6.5),.475,.091,1.988,2.602,'暖釉')
for j in range(38):
 t=j/37;z=1.637+.76*sin(4*pi*t)
 for s in [-1,1]:
  a=cy-13+26*t;b=a+.706
  g.beam((56.34,a,z+s*.192),(56.34,b,1.638+.76*sin(4*pi*(t+1/37))+s*.192),.082,.118,'白铝')
for i in range(3):
 x,y=57.48,cy+11.62+1.85*i
 g.cyl(x,y,3.84,.076,11.62,'镜面钢',16);g.cyl(x,y,3.84,.181,.214,'云石')
 def flag(t,k):return (x-2.29*t,y+.28*sin(t*8.+k+i),15.234-.23*t-1.395*k+.14*sin(8*t+i))
 for j in range(16):
  for k in range(6):g.quad(flag(j/16,k/6),flag((j+1)/16,k/6),flag((j+1)/16,(k+1)/6),flag(j/16,(k+1)/6),'赤')
g.put('分块挂板 · 筒柱弧拱、旗台与照壁示意',ext)
# roof space frame
g=G()
def knot(i,j,d):
 x=i*2.54;y=j*2.47
 return (cx+x,cy+y,29.85-.0078*x*x-.0129*y*y-1.61*d)
for i in range(-9,10):
 for j in range(-9,10):
  if i*i+j*j>74:continue
  for d in range(2):
   for u,v in [(1,0),(0,1)]:
    if (i+u)**2+(j+v)**2>74:continue
    rod(g,knot(i,j,d),knot(i+u,j+v,d),.069,'白铝')
    rod(g,knot(i,j,d),knot(i+u,j+v,1-d),.039,'白铝')
  if j%3==0 and i%3==0:
   x,y,z=knot(i,j,1);g.cyl(x,y,z-.448,.213,.369,'框');g.cyl(x,y,z-.48,.201,.04,'白铝')
g.put('穹顶下弦 · 双层空间网架推定',ext)
# outdoor courts
g=G()
code=src('sport').split("def rect(")[1].split("g=G();B=g.box")[0]
exec("def rect("+code)
def hoop(g,x,y,z,s):basket(g,x,y,z,s,False)
exec(src('sport').split("g.put('六道环形跑道 · 八道直道与足球场',sc)")[1].split("g.put('篮球场 · 半场")[0])
D.objects['篮球场 · 半场 · 排球与网球'].data=g.mesh('球场 · 绿钢悬臂与网绳')
# date palms with segmented fronds
g=G()
for s in [-1,1]:
 for i in range(3):
  x=53.165;y=cy+s*(10.1+2.63*i);h=rnd(11.9,14.96)
  g.cyl(x,y,.12,.217,h,'树干',14)
  for j in range(64):g.cyl(x,y,.17+h*j/64,.229,.034,'米灰花岗岩',12)
  g.cyl(x,y,h-1.38,.315,1.77,'叶0',12)
  for j in range(32):
   a=j*2.4;r=rnd(2.29,4.253);dz=rnd(3,8.96);bend=rnd(5.5,9.28)
   def leaf(t,k):
    w=sin(pi*t)**.48
    return (x+r*t*cos(a)-k*w*sin(a),y+r*t*sin(a)+k*w*cos(a),h+dz*t-bend*t*t-abs(k)*w*.78)
   m='叶'+str(random.choice([0,1,2,3,0]))
   for l in range(18):
    t=l/18;u=(l+1)/18
    g.beam(leaf(t,0),leaf(u,0),.037,.046,m)
    for v in [-1,1]:
     w=v*rnd(.36,.74)
     g.quad(leaf(t,0),leaf(u,0),leaf(min(1,u+.054),w),leaf(min(1,t+.073),w),m)
pm=D.objects['体育馆前棕榈'];pm.hide_render=True
g.put('场前棕榈 · 羽状复叶',group(ext,'棕榈 · 渲染专用',True))
cam('38 · 银顶体育馆',(-21,-156,48.53),(85,-109,14.69),30.1)
cam('39 · 弧廊与旗台',(43.65,-59.23,9.23),(75,-92.07,12.74),24)
cam('40 · 屋脊近景',(109,-171.5,48.02),(88,-116,18.03),31)



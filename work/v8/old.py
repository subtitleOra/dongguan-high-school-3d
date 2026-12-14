# ceramic tile courses, weathered limewashed gables and drip edges
for i,c in enumerate(['9d5946','a35e49','854633','824b3e','794c42','8e594e','965648','805447','9b7160','876457','6b5246']):
 material('故居泥瓦'+str(i),c,.715)
for i,c in enumerate(['426457','2c5349','4f665a','568272','345d53','436053','3a6152','3c554b','58736a','5c776d','3c4946']):
 material('旧绿釉'+str(i),c,.49)
# dense rows are render detail; retain the reduced tile surface for the viewport
def tiled(g,x,y,z,w,d,h,s,hip=False,narrow=False):
 n=round(w/(.213 if hip else .269));a=w/n
 rows=round(d/.213);b=d/rows
 def pt(i,j,u,v,k):
  r=(j+v)*b
  return (x-w*.5+(i+u)*a,y+s*(d-r),z+r*h/d+.013*(1-v)+k)
 for i in range(n):
  for j in range(rows):
   if hip and (min(i+.5,n-i-.5)*a<(j+.5)*b):continue
   m=('旧绿釉' if hip else '故居泥瓦')+str(random.randrange(11))
   uz=0 if narrow else rnd(-.005,.005)
   for u,v,k,l in [(0,.71,0,0),(.71,.85,0,.041),(.85,1,.041,0)]:
    g.quad(pt(i,j,u,0,k+uz),pt(i,j,v,0,l+uz),pt(i,j,v,1,k+uz),pt(i,j,u,1,l+uz),m)
   if j==0 or j%2==0:
    g.quad(pt(i,j,0,0,uz),pt(i,j,1,0,uz),pt(i,j,1,0,uz-.013),pt(i,j,0,0,uz-.013),'深棕筒瓦' if not hip else '旧绿釉1')
  if not hip:
   p=pt(i,0,.85,0,.018);q=(p[0],p[1]+s*.043,p[2]);rod(g,p,q,.047,'玄瓦',9)
  else:
   p=pt(i,0,.85,0,.015);q=(p[0],p[1]+s*.065,p[2]);rod(g,p,q,.051,'旧绿釉1',8)
def oldRoof():
 g=G();stone=G();B=stone.box
 for y in [73.8,86.1]:
  for x in [-65.2,-51.6]:
   for s in [-1,1]:
    tiled(g,x,y,3.896,13.31,3.654,1.789,s)
    B(x,y+s*3.577,3.753,13.411,.166,.127,'玄瓦')
    B(x,y+s*3.542,3.671,13.516,.092,.081,'旧石灰')
    # ridge fins
    for i in range(46):
     u=(i-22.5)/23
     z=5.661+.57*abs(u)**11
     B(x+u*6.866,y+s*.213,z+.038,.161,.059,.096,'瓦口白灰')
    for j in [-1,1]:
     X=x+j*6.712
     for dz,t,m in [(0,.196,'玄瓦'),(.155,.178,'旧石灰')]:
      stone.beam((X,y+s*3.67,3.881+dz),(X,y,5.733+dz),t,.141,m)
    for i in range(27):
     rod(stone,(x+(i-13)*.499,y+s*3.455,3.664),(x+(i-13)*.499,y+s*3.673,3.739),.036,'深棕筒瓦')
   # timber grilles and sill in the airwell
   v=y+3.597*(1 if y<80 else -1)
   for k in [-1,1]:
    X=x+k*2.805
    B(X,v,1.002,1.481,.107,1.565,'玄瓦')
    for i in range(9):B(X+.154*(i-4),v,1.091,.046,.137,1.376,'桦木边')
    for i in range(3):B(X,v,1.156+i*.591,1.46,.15,.044,'桦木边')
    B(X,v,.901,1.71,.256,.133,'旧墙青砖')
   for i in range(5):B(x,y+3.503,.183+i*.12,13.431,.085,.111,'旧墙青砖')
   # stepped side shoulders cut through only the roof margins
   for dx in [-5.32,5.32]:
    if y<80:
     for s in [-1,1]:tiled(g,x+dx,80,3.685,2.915,2.983,.836,s)
     B(x+dx,80,4.45,2.984,.21,.182,'玄瓦')
 for y in [73.8,86.1]:
  for s in [-1,1]:
   for i in range(6):
    x=-58.4+(i-2.5)*.197
    stone.beam((x,y+s*3.59,3.626),(x,y,5.301),.201,.061,'故居泥瓦'+str(i))
 for x in [-72.015,-44.806]:
  for y in [73.8,86.1]:
   B(x,y,.13,.132,7.03,.39,'旧墙青砖')
   for j in range(30):
    w=6.912 if j<22 else 6.87-(j-22)*.791
    B(x,y,.372+j*.163,.085,w,.006,'灰白砌块')
    for k in range(3):
     u=rnd(-.43,.43)*w
     B(x,y+u,.37+j*.163,.089,.011,.164,'灰砖')
 for a in [67.74,92.2]:
  B(-58.42,a,1.343,32.761,.459,.147,'玄瓦')
  for x in np.linspace(-74.51,-42.26,13):B(x,a,.104,.352,.39,1.381,'旧墙青砖')
 # stone perimeter and terrace beyond hedge
 for x in [-73.46,-43.395]:
  for j in range(31):B(x,68.51+j*.753,.124,2.587,.739,.054,random.choice(['灰麻石','旧石灰','浅砂岩']))
 for j in range(44):
  for y in [69.219,90.771]:B(-74.109+j*.733,y,.126,.717,1.859,.047,random.choice(['灰麻石','旧石灰','浅砂岩']))
 stone.put('进士故居 · 封檐、山墙、天井木格与青砖石巷',hc)
 o=g.put('进士故居 · 逐垄陶瓦、滴水和脊饰',hc);o.hide_viewport=True
oldRoof()
# low passage immediately north of the former home
excise('细部 · 高三楼梯、花台、连廊和校门',lambda x,y,z:-73.87<x<-44 and 93.249<y<101 and z<9)
g=G();B=g.box
for j in range(8):
 x=-71.31+j*3.55
 B(x,95.811,.135,3.53,4.031,.148,'天井石板')
 B(x,96.014,3.119,3.548,3.421,.236,'旧石灰')
 B(x,95.897,3.352,3.526,3.122,.055,'旧屋檐')
 for s in [-1,1]:
  B(x,96.012+s*1.682,3.321,3.552,.193,.115,'石灰泛黑')
  B(x,96.016+s*1.514,2.867,3.55,.249,.263,'灰白砌块')
  B(x-1.725,96.016+s*1.503,.194,.326,.318,2.821,'灰白砌块')
  B(x-1.725,96.016+s*1.503,.139,.376,.378,.392,'旧墙青砖')
  B(x-1.725,96.016+s*1.503,2.785,.518,.441,.162,'旧墙青砖')
 B(x,97.518,.244,3.53,.189,.548,'旧石灰')
 B(x,97.518,.764,3.536,.255,.096,'玄瓦')
 for k in range(13):B(x-1.531+k*.252,97.541,2.394,.027,.053,.462,'深棕筒瓦')
 B(x,97.541,2.372,3.55,.074,.064,'深棕筒瓦')
 for s in [-1,1]:
  B(x,99.125+s*1.057,.161,3.542,.134,.163,'灰砖')
 B(x,99.124,.121,3.498,2.043,.088,'草深')
 for k in range(31):g.cyl(x+rnd(-1.61,1.61),99.11+rnd(-.88,.88),.197,.239,rnd(.081,.46),random.choice(['叶0','叶1','叶2','叶3']),7)
for s in [-1,1]:B(-44.705,96.016+s*1.503,.188,.326,.314,2.857,'灰白砌块')
g.put('故居北侧 · 低檐连廊和花池推定',hc)
# glazed clay roof ribs and inset galleries
g=G();orn=G();B=g.box
for y in [66.4,82.9,99.4]:
 for s in [-1,1]:
  tiled(orn,85,y,9.011,25.503,4.577,2.353,s,True)
  for j in range(33):
   y0=y+(j-16)*.269;u=4.54-abs(y-y0)
   g.beam((85+12.75*s,y0,8.966),(85+(12.75-u)*s,y0,8.966+u*.528),.258,.061,'故居泥瓦'+str(random.randrange(5,11)))
  for k in [-1,1]:g.beam((85+12.789*s,y+k*4.58,9.071),(85+8.246*s,y,11.375),.178,.163,'旧绿釉1')
  for i in range(2):
   z=.26+i*4.3
   B(85,y+6.393*s,z+3.474,28.001,.109,.143,'旧石灰')
   for j in range(9):
    X=73+j*3
    B(X,y+s*4.479,z+.834,2.413,.207,.112,'旧石灰')
    B(X,y+s*4.409,z+3.05,2.303,.117,.059,'灰银边')
    if j%3==0:g.cyl(X-1.251,y+5.814*s,z,.056,4.302,'灰墙',9)
  B(85,y+s*4.644,8.802,25.869,.223,.154,'旧绿釉1')
 B(85,y,11.423,16.741,.266,.184,'旧绿釉3')
 # plaster shadow band and weathered corner terraces
 for Y in [y-3.51,y+3.51]:
  for t in range(2):
   z=.281+4.3*t
   B(71.13,Y,z,.161,.384,3.92,H)
   B(71.055,Y,z+.171,.284,.481,.353,'石灰泛黑')
for y in [63.66,102.287]:
 for z in [.26,4.56]:
  B(68.25,y,z+.979,.114,1.225,1.917,'旧石灰')
  B(68.181,y,z+1.046,.069,1.071,1.79,'巷窗')
  for k in range(4):B(68.132,y-.519+k*.344,z+1.04,.054,.046,1.807,S)
  B(68.131,y,z+.917,.179,1.401,.145,'旧石灰')
  B(68.13,y,z+2.13,.054,1.079,.039,S)
for j in range(205):
 y=60.377+j*.221
 for k in [-1,1]:
  g.beam((70+k*2.102,y,8.978),(70+k*1.351,y,9.547),.215,.075,'故居泥瓦'+str(random.randrange(5,11)))
  rod(g,(70+k*2.106,y-.089,8.998),(70+k*1.362,y-.089,9.568),.041,'旧绿釉1',6)
for k in [-1,1]:
 B(70+k*1.384,83,9.55,.223,45.465,.136,'旧绿釉1')
 B(70+k*2.099,83,8.892,.171,45.479,.119,'旧绿釉2')
for j in range(3):
 x=63.036+j*.472
 B(x,83,.142, .48,4.214,.173*(1+j),'深红')
 B(x,83,.311+j*.173,.481,4.22,.036,'红陶条砖')
for j in range(4):
 for k in [-1,1]:B(64.761+k*.581,83+(j-1.5)*.881,.758,1.15,.861,.026,'红陶条砖')
for i in range(26):
 y=71.15+i*.942
 B(68.379,y,4.573,.064,.059,.988,'旧石灰')
B(68.35,83,5.52,.105,24.021,.073,'旧石灰')
g.put('绿瓦楼 · 陶瓦山面、滴水、窗套与旗台踏步',hc)
orn.put('绿瓦楼 · 逐行琉璃瓦',hc).hide_viewport=True
# soften uniform brown trees with fine branches
g=G()
for y in [68,97.5]:
 for j in range(33):
  a=j*2.401;r=rnd(1.642,3.013)
  u=(65.24,y,6.683);v=(65.24+r*cos(a),y+r*sin(a),rnd(8.24,10.463))
  rod(g,u,v,.037,'老树皮',6)
  for k in range(7):
   t=a+rnd(-1.75,1.75)
   p=v[0]+rnd(.43,1.137)*cos(t),v[1]+rnd(.43,1.137)*sin(t),v[2]+rnd(.024,.948)
   rod(g,v,p,.014,'老树皮',5)
   for l in range(4):
    w=(p[0]+rnd(-.47,.47),p[1]+rnd(-.49,.49),p[2]+rnd(-.165,.427))
    rod(g,p,w,.008,'老树皮',4)
    if j%4:g.quad(w,(w[0]+.093,w[1]-.091,w[2]+.047),(w[0]+.144,w[1],w[2]+.071),(w[0]+.087,w[1]+.084,w[2]+.03),'叶1')
g.put('旗台庭树 · 枝梢与初叶',hc).hide_viewport=True

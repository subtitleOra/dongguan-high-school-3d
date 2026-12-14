random.seed(704)
shade('纸页','f5f0dc',rough=.89,noise=146)
shade('练习本','8da3a6',rough=.73)
shade('牛皮纸','c79d64',rough=.75)
shade('墨绿','224242',rough=.7)
shade('粉笔灰','ceded1',rough=.9)
shade('茶色','ad6251',rough=.63)
shade('寝具蓝','687f9d',rough=.9,noise=99)
shade('寝具绿','597678',rough=.84,noise=96)
shade('寝具灰','b8bfc8',rough=.89,noise=114)
for matname in ['寝具蓝','寝具绿','寝具灰']:
 mat[matname].node_tree.nodes.get('Principled BSDF').inputs['Sheen Weight'].default_value=.33
def soften(o,w):
 edgeRounded(o,w);o.modifiers[-1].segments=3
def booklet(g,x,y,z,a,m,h=.019):
 B=g.box
 B(x,y,z,.257,.187,.002,m,a);B(x,y,z+.002,.252,.182,h,'纸页',a);B(x,y,z+.002+h,.257,.187,.002,m,a)
 B(x+.049*cos(a),y+.049*sin(a),z+h+.0042,.036,.125,.0009,'纸页',a)
 B(x+.049*cos(a),y+.049*sin(a),z+h+.005,.013,.079,.0006,'灰铝',a)
 return z+h+.0043
covers=['练习本','牛皮纸','白地','墨绿','茶色','浅蓝','海蓝','纸页','米黄']
# detailed room and reading materials
g=G();B=g.box;f=G()
for i in range(7):
 for j in range(6):
  x=-2.32+i*.907;y=(j-2.5)*.91+(-.14 if j<3 else .14)
  if random.random()<.75:
   for k in range(random.randint(1,4)):
    B(x+.026,y+rnd(-.024,.024),.576+k*.026,.287,.354,.023,random.choice(covers),rnd(-.06,.06))
  z=.765
  for k in range(random.choice([0,1,1,2,3,4,5])):
   z=booklet(g,x+rnd(-.015,.03),y+.191+rnd(-.02,.02),z,rnd(-.119,.119),random.choice(covers),rnd(.008,.032))
  if random.random()<.72:
   B(x+.036,y-.107,.765,.246,.332,.006,'纸页')
   B(x+.036,y-.107,.771,.247,.0019,.0013,'灰墙')
   for r in range(9):
    for s in [-1,1]:B(x-.047+.021*r,y-.107+.08*s,.7711,.00084,.126,.00028,'练习本')
   rod(g,(x+.108,y-.044,.776),(x-.003,y-.122,.776),.0042,'墨')
   rod(g,(x+.108,y-.044,.776),(x+.131,y-.028,.776),.0044,'铝合金')
  for s in [-1,1]:
   B(x,y+.305*s,.514,.097,.043,.171,'灰铝')
   for k in range(2):rod(g,(x-.012,y+.314*s,.56+.056*k),(x-.012,y+.331*s,.56+.056*k),.009,'白铁')
   B(x+.42,y+.201*s,.038,.366,.063,.027,'玄')
   B(x,y+.267*s,.015,.483,.064,.026,'玄')
  if (i*7+j)%4==1:
   t=random.choice(['白铁','墨绿','浅蓝','灰铝'])
   g.cyl(x-.154,y-.235,.765,.035,.184,t,20);g.cyl(x-.154,y-.235,.94,.037,.015,'铝合金',20);g.cyl(x-.154,y-.235,.955,.034,.033,t,20)
  if (i+j*4)%7<2:
   m=random.choice(['灰铝','墨绿','海蓝','框','深红'])
   f.box(x+.445,y,.453,.215,.353,.36,m)
   f.box(x+.321,y,.472,.08,.305,.22,m)
   gline=[(x+.357,y-.14,.711),(x+.357,y+.14,.711)]
   rod(g,*gline,.008,'铝合金')
   for s in [-1,1]:f.box(x+.545,y+s*.11,.51,.046,.044,.315,'框')
B(-3.68,0,1.12,.33,.52,.036,'玄')
for i in range(5):B(-3.66,0,1.157,.018,.44,.006,'框')
for i in range(4):
 B(-3.388,.04,.23+.196*i,.036,1.17,.179,'木面');B(-3.363,.04,.32+.196*i,.021,.18,.019,'灰铝')
for j in range(3):booklet(g,-3.64,.47,1.12+.021*j,-.063,random.choice(covers),.017)
rod(g,(-3.78,-.49,1.11),(-3.64,-.48,1.468),.009,'墨')
rod(g,(-3.66,-.48,1.44),(-3.625,-.48,1.503),.019,'玄')
for k in range(6):
 rod(g,(-4.589,-2.29+k*.11,.994),(-4.575,-2.214+k*.11,.994),.009,random.choice(['粉笔灰','浅蓝','黄']))
for t in [-1,1]:
 B(-4.618,t*2.32,.99,.092,.18,.064,'木');B(-4.618,t*2.32,1.05,.083,.166,.017,'米黄')
 for z in [1,2.49]:B(-4.637,t*1.952,z,.052,1.46,.023,'铝合金')
 B(-4.68,2.994*t,2.46,.223,.323,.511,'玄')
 for k in range(14):B(-4.559,2.994*t,2.49+k*.031,.009,.281,.014,'框')
 for a in [-3.68,3.68]:
  B(a,3.61*t,1.28,.126,.031,.172,'白铁')
  for k in [-1,1]:B(a+k*.026,3.588*t,1.303,.038,.02,.121,'白墙')
 B(0,3.51*t,3.21,6.67,.047,.067,'铝合金')
 for x in [-2.51,2.84]:
  for k in range(13):
   xx=x+(k-6)*.046
   B(xx,3.431*t+.031*cos(k*pi),.65,.051,.113,2.53,'雨棚' if k%2 else '练习本',.22*(-1)**k)
   rod(g,(xx,3.44*t,3.146),(xx,3.51*t,3.226),.009,'白铁')
 rod(g,(-4.81,t*3.59,.099),(4.8,t*3.59,.099),.019,'灰铝')
# dial
rod(g,(-4.81,0,3.075),(-4.685,0,3.075),.27,'玄',48);rod(g,(-4.68,0,3.075),(-4.666,0,3.075),.243,'纸页',48)
for i in range(12):
 a=i*pi/6
 rod(g,(-4.662,.199*cos(a),3.075+.199*sin(a)),(-4.662,.228*cos(a),3.075+.228*sin(a)),.006,'玄')
for a,d in [(1.07,.114),(2.06,.186)]:rod(g,(-4.65,0,3.075),(-4.65,d*cos(a),3.075+d*sin(a)),.007,'墨')
for x in [-1.9,1.39]:
 for y in [-1.3,1.3]:
  g.cyl(x,y,2.967,.09,.051,'铁');g.cyl(x,y,3.71,.095,.041,'白铁')
  for j in range(3):
   a=2*pi*j/3;B(x+.36*cos(a),y+.36*sin(a),3.041,.598,.127,.013,'灰墙',a)
detail=g.mesh('教室细节 · 课本、试卷、文具和座钟')
bags=f.mesh('书包 · 侧袋与肩带')
for i in range(5):
 pos=(-76+i*10,58.5,4.26)
 o=put(detail,'课桌与板书设备 · 推定',floor2+'/课桌椅与讲台（推定）',pos)
 o=put(bags,'书包',floor2+'/课桌椅与讲台（推定）',pos)
 soften(o,.031)
 if i==2:
  for body,y,z,size,m in [('三角函数',0,1.97,.192,'墨'),('y = sin x',0,1.69,.164,'墨'),('sin² x + cos² x = 1',-1.9,2.127,.117,'粉笔灰'),('cos 2x = 1 − 2 sin² x',-1.9,1.788,.097,'粉笔灰')]:
   l=label(body,(-60.536 if y==0 else -60.646,58.5+y,4.26+z),size,floor2+'/板书示意',m,pi/2);l.data.extrude=.001
g=G()
for i in range(64):
 a=i*2*pi/64;b=a+2*pi/64
 rod(g,(-60.641,59.88+a*.169,6+.25*sin(a)),(-60.641,59.88+b*.169,6+.25*sin(b)),.005,'粉笔灰',5)
rod(g,(-60.64,59.77,6),(-60.64,61.07,6),.006,'粉笔灰')
rod(g,(-60.64,59.88,5.56),(-60.64,59.88,6.53),.006,'粉笔灰')
g.put('函数图像 · 情境示意',floor2+'/板书示意')
for o in list(coll(floor2+'/课桌椅与讲台（推定）').objects):
 if o.data==classme:edgeRounded(o,.007)
# padded pillows and folded bedding
f=G()
def cushion(x,y,z,w,d,h,m,rot,power):
 def pow2(t):return math.copysign(abs(t)**power,t)
 v=[];pol=[]
 for i in range(15):
  p=(i+.000001)/14.000002*pi-pi/2
  for j in range(36):
   a=2*pi*j/36
   xx=pow2(cos(p)*cos(a));yy=pow2(cos(p)*sin(a));zz=pow2(sin(p))
   H=h*(1-.08*cos(xx*14+yy*2)*sin(yy*9.8+xx*.8)*(abs(xx)**3+abs(yy)**3))
   u=xx*w*.5;l=yy*d*.5
   v.append((x+u*cos(rot)-l*sin(rot),y+u*sin(rot)+l*cos(rot),z+H*zz*.5+.45*h+.003*sin(j*2.39+i)))
   if i:
    t=i*36+j;r=i*36+(j+1)%36
    pol.append((t-36,r-36,r,t))
 pol.extend([tuple(reversed(range(36))),tuple(range(504,540))])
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
for poly in bedding.polygons:poly.use_smooth=True
g=G();B=g.box
for x in [-1.46,1.46]:
 for j in range(2):
  for k in range(2):
   for l in range(5):B(x+(j-.5)*.49,1.262,.707+k*.92+l*.031,.274,.012,.011,'灰铝')
   B(x+(j-.5)*.49,1.26,.57+k*.92,.113,.027,.051,'白铁')
   B(x+(j-.5)*.49,1.24,.575+k*.92,.091,.018,.039,'纸页')
 for y in [-2.65,-.43]:
  B(x,y,.041,.692,.633,.242,'寝具灰');B(x,y,.281,.717,.659,.043,'练习本')
  for s in [-1,1]:B(x+s*.349,y,.169,.034,.164,.039,'铁')
 for k in range(6):
  rod(g,(x-.38+k*.141,1.15,1.698),(x-.38+k*.141,1.15,2.044),.011,'灰铝')
 for k in range(4):
  g.cyl(x-.28+k*.184,1.47,1.89,.053,.169+(.04 if k%2 else 0),'白铁' if k%2 else '海蓝')
  g.cyl(x-.28+k*.184,1.47,2.059+(.04 if k%2 else 0),.035,.04,'框')
for x in [-.32,.38]:
 rod(g,(x,2.7,2.52),(x,4.12,2.52),.022,'铝合金')
 for i in range(3):
  y=2.95+i*.37
  for s in [-1,1]:rod(g,(x,y,2.46),(x+s*.18,y,2.35),.008,'白铁')
  B(x,y,1.78,.273,.042,.578,['寝具蓝','纸页','浅蓝'][i])
for x in [-.58,.62]:
 for j in range(2):
  B(x-.071+j*.153,-2.95,.04,.114,.246,.032,'寝具蓝',.07)
  B(x-.071+j*.153,-2.876,.073,.119,.066,.049,'雨棚',.07)
for y in [-2.2,.9]:
 for x in [-.52,.52]:B(x,y,2.993,.073,.272,.097,'白铁')
 for s in [-1,1]:B(0,y+.12*s,2.998,1.12,.024,.048,'白铁')
for j in range(8):B(0,1.727,2.63+j*.013,.84,.025,.006,'灰铝')
dprops=g.mesh('寝室 · 拖鞋、收纳、设备、晾衣杆')
for o in [o for o in bpy.data.objects if o.type=='MESH' and o.data in dms]:
 c=o.users_collection[0]
 for mesh,name in [(bedding,'床品与枕头'),(dprops,'储物及日用品')]:
  a=bpy.data.objects.new(name,mesh);c.objects.link(a);a.location=o.location;a.rotation_euler=o.rotation_euler
  if mesh==bedding:a.name='寝具 · 叠被与织物'
 if abs(o.location.x+78)<1 and abs(o.location.z-7.96)<1:edgeRounded(o,.012)






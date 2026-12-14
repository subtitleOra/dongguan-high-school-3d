# common gate assembly and positions from nadir footage
def gateX(x):return 52.06+(x-48)*.906
for j,n in enumerate(['南北校门 · 题字与旗帜','石柱 · 线脚与背面留白','校门束柱 · 北院座凳与屋面附属','细部 · 高三楼梯、花台、连廊和校门']):
 o=D.objects[n]
 for v in o.data.vertices:
  x,y,z=v.co
  if j==0 and v.index>=len(o.data.vertices)-176 and y<0:
   v.co=(42.53+(x-59)*.676,y-.16,z*.82)
  elif 39.12<x<56.43 and 9.05<abs(y)<11.36 and (j!=3 or z>7.4):
   v.co=(gateX(x),y,z*.894)
for o in D.objects:
 if o.name.startswith(('东 莞 中 学','北门 ·','南门 ·')) and 9<abs(o.location.y)<11.2 and 43<o.location.x<53:
  o.location.x=gateX(o.location.x);o.location.z*=.894;o.scale.x*=.906
  if o.type=='FONT':o.scale.y*=.894
  else:o.scale.z*=.894
 if o.type=='CAMERA' and o.name[:2] in ['41','42','31']:
  o.location.x+=4.06;o.location.z-=.371
 if o.name in ['乔木 · 照片补植.007','乔木.288']:
  o.location.x=61.24 if o.name.endswith('007') else 43.08;o.scale.x*=.61;o.scale.y*=.61
 if o.name.startswith('东侧斜列车位') and o.location.y<0:o.hide_viewport=True;o.hide_render=True
g=G();B=g.box
# overhang and small canopy
for j in range(9):
 x=58.78+.8*j
 B(x,-11.78,2.939,.064,3.65,.133,'白铝')
 if j<8:B(x+.4,-11.81,2.991,.773,3.59,.081,'雨棚')
 if j%4==0:
  for y in [-10.13,-13.41]:B(x,y,.101,.086,.079,2.887,'白铝')
for y in [-10,-13.531]:B(61.99,y,2.934,6.59,.131,.224,'白铝')
B(61.99,-13.454,1.076,6.18,.085,1.38,'松绿')
for i in range(5):B(59.64+1.17*i,-13.507,1.297,1.056,.048,.936,'奶白钢')
for s in [-1,1]:
 B(41.52,s*9.016,.11,6.09,.476,.61,'灰麻石')
 B(41.52,s*9.016,.72,6.09,.356,1.344,'框')
 for k in range(4):
  x=39.31+1.479*k
  B(x,s*9.009,.841,1.393,.391,1.072,'灰银边')
  B(x,s*9.008,.926,1.288,.404,.898,'巷窗')
 B(41.52,s*9,2.051,6.266,.76,.107,'灰墙')
 for x in np.arange(33,55,1.03):
  if 45.5<x<58:continue
  g.cyl(x,s*6.13,.15,.135,.31,'米灰花岗岩',10)
 for x in [32.74,67.79,86.3]:
  u=x-1.616*s
  for y in [1.74,4.074]:
   B(x,y*s,.053,3.09,.155,.008,'线')
   g.add([(u-.97*s,s*y,.056),(u+.282*s,s*y+.435,.056),(u+.282*s,s*y-.435,.056)],[(0,1,2)],'线')
 for x in [43.47,58.48]:
  for j in range(6):
   z=.18+j*.163
   g.cyl(x,s*7.762,z,.073,.164,'黄' if j%2 else '枪黑',9)
for x in [45.61,46]:
 B(x,-15.37,.13,.067,4.33,.093,'钢蓝灰')
 for i in range(10):
  B(x,-13.3-.462*i,.241,.042,.043,1.002,'镜面钢')
  B(x,-13.3-.462*i,1.22,.063,.456,.069,'赤' if i%2 else '白墙')
for x in [47.3,57.4]:
 B(x,-13.391,.127,.441,.443,1.047,'枪黑')
 B(x,-13.391,1.171,.457,.456,.071,'退黄标线')
 B(x,-13.391,1.24,.457,.456,.116,'钢蓝灰')
g.put('校门 · 值班室外廊、宣传栏与路面箭头',bc)
# parked compact two-wheelers with linked geometry
def scooter(col):
 g=G();B=g.box
 for x in [-.565,.531]:
  for j in range(14):
   def p(k,r):return (x+cos(pi*k/7)*r,0,.248+sin(pi*k/7)*r)
   rod(g,p(j,.189),p(j+1,.189),.051,'漆黑',6)
   if j%2==0:rod(g,(x,0,.248),p(j,.167),.013,'铝窗',5)
  rod(g,(x,-.067,.248),(x,.067,.248),.094,'灰银边',8)
 B(0,0,.248,1.142,.31,.147,'枪黑')
 B(-.384,0,.396,.646,.394,.293,col)
 B(-.302,0,.687,.693,.427,.092,'磨砂黑')
 B(-.746,0,.516,.085,.281,.135,'赤')
 rod(g,(.536,0,.237),(.313,0,1.129),.057,'铝窗')
 rod(g,(.469,0,.406),(.369,0,.866),.176,col)
 rod(g,(.347,-.319,1.112),(.347,.319,1.112),.036,'漆黑')
 B(.423,0,1.012,.171,.249,.149,'白墙')
 for s in [-1,1]:
  rod(g,(.35,s*.17,1.12),(.43,s*.31,1.36),.012,'枪黑')
  B(.43,s*.31,1.335,.046,.123,.071,'漆黑')
 return g.mesh('电动车 · '+col)
ms=[scooter(q) for q in ['白墙','钢蓝灰','赤','磨砂黑','米黄']]
for s,x,count in [(1,75.35,15),(-1,30.66,5),(-1,82.34,8),(1,93.1,6)]:
 for j in range(count):
  if j%7!=2:put(random.choice(ms),'路边非机动车',bc,(x+j*1.015,s*7.512,.152),s*rnd(1.05,1.44))
# linked trees from existing photometric asset
def plant(x,y,h,r,c):
 o=random.choice([D.objects[n] for n in ['乔木.009','乔木 · 照片补植.006','乔木.288']])
 t=put(o.data,'沿街树丛',c,(x,y,.126),rnd(0,tau))
 d=o.data.vertices
 t.scale=(r/o.dimensions.x*o.scale.x,r/o.dimensions.y*o.scale.y,h/o.dimensions.z*o.scale.z)
 t.hide_viewport=True
 return t
for j in range(7):plant(61.06,-21.27-7.98*j,rnd(6.24,8.57),rnd(4.96,6.35),bc)


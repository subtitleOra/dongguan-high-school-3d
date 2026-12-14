# The eastern edge faces a green corridor. Regrade schematic blocks as units.
env=D.collections['12 远景 · 航拍纹理天际线（示意）']
for name in ['东侧远景 · 街坊体量','莞城延伸街坊 · 估算体量与纹理']:
 me=D.objects[name].data
 v=np.array([a.co[:] for a in me.vertices])
 begin=np.where((np.abs(v[:-4,2]+.018)<.0001)&(v[4:,2]>5))[0]
 idx=[j for j in begin if v[j+2,0]-v[j,0]>6 and v[j+2,1]-v[j,1]>6]
 print('blocks',name,len(idx))
 for first,last in zip(idx,idx[1:]+[len(v)]):
  x,y=v[first:first+4,:2].mean(0)
  if x>163 and y<130 or x>-50 and y<-205:
   if x<230 and y<-152:h=rnd(.15,.38)
   elif x<300:h=rnd(.32,.69)
   else:h=rnd(.41,.91)
   v[first:last,2]*=h
 me.vertices.foreach_set('co',v.astype('f').ravel());me.update()
# towers distributed at distance using azimuth inferred from the west aerial
g=G();B=g.box
for i,(x,y,w,d,f) in enumerate([(189,161,27,26,19),(224,156,28,27,22),(255,148,24,26,22),(332,162,24,25,18),(363,154,23,23,19),(382,41,29,30,17),(399,-46,31,33,19),(395,-148,30,29,20),(422,-156,22,22,21),(382,-228,24,29,20),(362,-257,28,27,18)]):
 if i>2:f=round(f*.70)
 w*=.79;d*=.76
 z=f*3.06;matl='住宅水泥' if i<3 or i>=7 else '粉釉面砖'
 B(x,y,0,w,d,z,matl)
 for s in [-1,1]:
  for k in range(f):
   B(x+s*w*.5,y,.97+k*3.06,.15,d-.35,1.75,'巷窗')
   B(x,y+s*d*.5,.97+k*3.06,w-.34,.15,1.75,'天际线玻璃')
   for j in [-1,1]:
    B(x+w*j*.29,y+s*(d*.5+.38),k*3.06,6.04,1.38,.52,'灰砖')
    B(x+s*(w*.5+.38),y+d*j*.29,k*3.06,1.38,5.91,.52,'灰砖')
  for j in range(9):
   q=(j-4)*.115
   B(x+s*w*.5,y+q*d,0,.51,1.24 if j%2 else .63,z+.41,matl)
   B(x+q*w,y+s*d*.5,0,1.13 if j%2 else .48,.49,z+.41,matl)
  B(x,y+d*s*.236,z,9,8.47,2.68,'巷墙旧灰')
  B(x,y+d*s*.236,z+2.68,10,9.59,.32,'灰墙')
g.put('东向远景 · 高层群轮廓估算',env)
for j in range(36):
 x=48+j*4.86;y=-191+rnd(-3.8,3.8)
 plant(x,y,rnd(12.9,21.8),rnd(11,17),env)
for j in range(31):
 plant(123+j*3.76,-147-j*1.04+rnd(-4,4),rnd(15,24),rnd(13,19),env)
for j in range(18):plant(169+rnd(-4,4),-144+j*9.48,rnd(10,17),rnd(8,14),env)
for j in range(21):plant(-40+j*4.9,-185.3+rnd(-2.4,2.4),rnd(10,15),rnd(8,11),env)
# remove tree on southwest staircase, darken render fronds, use actual blade spacing
for o in D.objects:
 if o.name.startswith('乔木') and abs(o.location.x-62)<2 and abs(o.location.y+142)<2:o.location=(68.8,-158.88,.15);o.scale*=1.36
for n,h in [('油绿','33471f'),('背光绿','223921'),('新叶绿','4e612d'),('棕枯','675133')]:material(n,h,.54)
g=G()
for s in [-1,1]:
 for j in range(3):
  x=52.67+rnd(-.37,.37);y=-110.24+s*(11.17+j*2.72);h=rnd(12.1,15.08)
  g.cyl(x,y,.104,.206,h,'树干',14)
  for i in range(51):g.cyl(x,y,.211+i*h/52,.218,.052,'芝麻灰',11)
  g.cyl(x,y,h-.84,.284,1.06,'背光绿',13)
  for l in range(39):
   a=2.4*l;r=rnd(2.57,4.205);up=rnd(2.72,6.65);dz=rnd(-4.62,1.43)
   m=random.choice(['油绿','背光绿','新叶绿','背光绿']) if l>3 else '棕枯'
   def p(t,k=0):
    w=(.102+sin(pi*t)**.71)*k;b=a+.18*t
    return (x+r*t*cos(b)-w*sin(b),y+r*t*sin(b)+w*cos(b),h+up*t-(up-dz)*t*t-.735*abs(w))
   for i in range(24):
    t=i/24;u=(i+1)/24
    g.beam(p(t),p(u),.04,.032,m)
    for k in [-1,1]:
     w=rnd(.36,.68)*k;f=min(.999,u+rnd(.057,.119))
     g.quad(p(t),p(u),p(f,w),p(f-.017,w*.935),m)
D.objects['场前棕榈 · 羽状复叶'].data=g.mesh('西门丛植棕榈 · 单叶羽片')
# visible, separated trees in alley
for o in D.objects:
 if o.name.startswith('乔木') and 120<o.location.x<149 and -133<o.location.y<-88:o.hide_render=True;o.hide_viewport=True
# north corner: lower block on the bend
o=D.objects['体育馆东侧 · 老城民居']
for v in o.data.vertices:
 if False:pass
for o in hc.objects:
 if o.name.startswith('04 ·'):o.scale.z=.72
 if o.name.startswith('03 ·'):o.scale.z=.84
# plaza curb, roof ridge strip, entry bench
g=G();B=g.box
for s in [-1,1]:
 B(51.68,-110.24+s*20.12,.139,1.66,14.06,.091,'草深')
 for k in [-1,1]:B(51.68+.821*k,-110.24+s*20.12,.145,.102,14.08,.179,'芝麻灰')
 for j in range(44):
  g.cyl(51.65+rnd(-.56,.56),-110.24+s*rnd(13.6,26.91),.227,.268,rnd(.219,.513),random.choice(['背光绿','油绿','新叶绿']),7)
 for j in range(17):
  x=61.62+j*1.18
  B(x,-110.24+s*33.69,3.814,.075,.087,1.084,'铝窗')
 for z in [4.014,4.184,4.868]:B(71.1,-110.24+33.69*s,z,19.02,.061,.036,'灰银边')
g.put('入口树池与台地金属边栏',gc)
# benches, corner plant, bike bays and covered pedestrian apron
g=G();B=g.box
for i in range(7):
 y=-21.27-i*7.98
 B(61.06,y,.131,1.79,2.16,.095,'草深')
 for s in [-1,1]:
  B(61.06+s*.931,y,.136,.114,2.34,.214,'米灰花岗岩')
  B(61.06,y+s*1.12,.136,1.89,.117,.214,'米灰花岗岩')
for j in range(6):
 y=-23.1-j*8
 B(59.88,y,.151,.089,3.66,.027,'线')
for y in [-80,-88.5,-143.7]:
 B(49.78,y,.151,1.38,.103,.133,'芝麻灰')
for j in range(4):
 x=40.58+j*1.29
 B(x,-12.2,3.22,.063,5.21,.078,'铝窗')
 for y in [-14.67,-9.7]:B(x,y,.094,.081,.081,3.12,'铝窗')
B(42.56,-12.2,3.184,4.66,5.21,.062,'露台风化石')
for x in [40.24,44.81]:B(x,-12.2,3.178,.128,5.28,.162,'巷墙旧灰')
for x in [47.61,56.51]:
 for i in range(7):B(x,-14.22-i*.864,.167,.093,.716,.008,'退黄标线')
B(52.06,-18.95,.169,8.98,.114,.013,'退黄标线')
g.put('门前引导线、树池、值班室钢棚',bc)
for x,y,i,az in [(47.17,-119,9,pi/2),(47.18,-146.51,11,pi/2),(59.65,-147.17,12,0),(65,-147.27,7,0)]:
 o=D.objects['场边停车.%03d'%i]
 put(o.data,'场边临停',sc,(x,y,o.location.z),az)
# partial low parapet with stone cap and shadow gap on annex
g=G();B=g.box
for i in range(5):
 x=61.42+i*2.85
 B(x,-144.142,.083,2.86,.401,1.171,'斑驳台阶')
 B(x,-144.148,1.248,2.86,.489,.116,'米灰花岗岩')
 B(x,-144.148,1.357,.077,.077,.876,'铝窗')
for z in [1.482,2.145]:B(67.11,-144.144,z,13.789,.054,.057,'铝窗')
for j in range(10):
 B(76.636,-165.8,2.513+1.198*j,.131,4.85,.039,'铝窗')
for j in range(5):
 B(76.631,-167.81+j,2.48,.128,.048,10.76,'灰银边')
g.put('附馆外侧 · 低墙和采光塔收口',gc)
o=next(o for o in D.objects if o.type=='CAMERA' and o.name.startswith('31 '))
o.location=(54.78,-23.61,1.79)
o.rotation_euler=(Vector((51.51,-10.48,3.04))-o.location).to_track_quat('-Z','Y').to_euler()
o.data.lens=22.43

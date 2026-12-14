# scene details and render control
for mesh,name in [(bedding,'被褥与软枕'),(dprops,'寝室日用品')]:
 a=bpy.data.objects.new(name,mesh);ds.collection.objects.link(a)
 if mesh==bedding:a.name='折被与软枕'
for ob in ds.objects:
 if ob.data==dms[0]:edgeRounded(ob,.011)
for o in list(coll(dc).all_objects):
 if o.type=='FONT' and '宿 舍 楼' in o.data.body:
  o.location.x+=.083;o.location.z+=1.78;o.data.size=.96
g=G();B=g.box
for xx in [-71,-61,-51,-41,-31]:
 B(xx,65.33,20.26,.31,.3,.84,'马赛克白砖')
for i in range(21):unit(g,-83.21+i*2.24,64.9,21.03)
# switchback stair fascia
for k in range(4):
 z=4*k+.26
 g.beam((-80.6,68,z-.04),(-77.21,68,z+1.96),.16,.26,'外墙瓷片')
 g.beam((-77.21,68,z+1.96),(-80.6,68,z+3.96),.16,.26,'外墙瓷片')
 B(-76.49,68,z+1.84,1.43,.158,.347,'外墙瓷片')
 B(-79.82,68,z+3.81,1.61,.16,.347,'外墙瓷片')
 for xx in [-77,-75.13,-80.75]:
  g.cyl(xx,67.93,z,.033,1.05,'不锈钢')
for i in range(8):
 x=-71.32+3.55*i
 B(x,94.5,.148,3.44,2.44,.089,'灰砖')
 B(x,98,.148,3.44,4.16,.082,'青石砖')
 B(x,98,.22,2.36,3.06,.059,'石柱')
 B(x,97.9,.28,2.22,2.75,.04,'草深')
 if i%2==0:
  g.cyl(x,98,.28,.101,3.46,'树干')
  for k in range(8):
   tt=k*2.4;end=(x+1.24*cos(tt),98+1.24*sin(tt),4.1+.86*sin(k*4.5))
   rod(g,(x,98,2.38),end,.039,'树干')
   for j in range(6):
    rod(g,end,(end[0]+.47*cos(j),end[1]+.63*sin(j),end[2]+.74+.41*cos(j*5.34)),.014,'树干',5)
B(-58.24,92.63,.148,33,1.02,.149,'灰条')
for xx in np.arange(-74.05,-42.3,.65):
 for j in range(12):
  Y=92.6+rnd(-.37,.37);u=xx+rnd(-.33,.33);z=rnd(.43,.71)
  for k in range(4):
   v=k*1.57+.39
   g.quad((u,Y,.34),(u+.14*cos(v)-.055*sin(v),Y+.14*sin(v)+.055*cos(v),z),(u+.195*cos(v),Y+.195*sin(v),z+.09),(u+.14*cos(v)+.055*sin(v),Y+.14*sin(v)-.055*cos(v),z),'香樟叶'+str(random.randrange(7)))
# sky bridge, stairs and library court
for x in [-16.4,-3.6]:
 for y in [53.48,56.52]:
  B(x,y,.12,.441,.441,8.29,'云石')
  B(x,y,.12,.47,.47,.23,'玄')
for y in [53.28,56.72]:
 B(-10,y,7.88,18,.26,.64,'白墙')
 B(-10,y,4.25,18,.3,.45,'白墙')
for y in [54.2,55.8]:
 for x in [-13,-7]:B(x,y,8.19,1.39,.18,.09,'白铁')
# canopy beside old classroom block
for x in [61.5,67.1]:
 for y in [56.1,59.35]:
  B(x,y,.14,.34,.34,8.43,'白墙')
for h in [4.23,8.48]:B(64.42,57.62,h,9.25,3.93,.27,'白墙')
for y in [55.8,59.55]:rail(g,64.55,y,4.47,9.14,'框')
for y in [55.9,59.45]:
 for j in range(7):
  t=j*.223
  B(64.4,y+(t if y<58 else -t),8.76+t*.3,9.33,.244,.101,'小青瓦')
for y in [74.63,90.92]:
 for j in [0,1]:
  treeo=put(tms[j+1],'绿瓦楼 · 夹院庭树',trees,(76.4+j*7,y,.171),1.3*j)
  treeo.scale=(.41,.41,1.08)
# gate grilles and additional details 
for k in range(-20,21):
 x=48+k*.163;h=3.04+.59*(1-(k/20)**2)
 B(x,10.12,.16,.042,.075,h,'墨')
 B(x,10.12,h+.15,.165,.07,.057,'玄')
for h in [.47,2.72]:B(48,10.12,h,6.67,.076,.063,'墨')
for s in [-1,1]:
 for x in [43.6,52.4]:
  for j in range(4):B(x,s*10.2,7.47+j*.147,1.91-j*.265,1.88-j*.245,.163,'云石')
 for x in [62.4,33.5]:
  for i in range(9):
   B(x+i*.3,s*9.86,.15,.227,.208,.496,'白墙')
   B(x+i*.3,s*9.86,.57,.246,.227,.07,'黄')
for y in np.arange(-108,-19,4.28):
 if random.random()>.26:put(random.choice(cars[:4]),'东侧斜列车位',lc+'/车辆（示意）',(60.7,y,.23),-.69)
g.put('细部 · 高三楼梯、花台、连廊和校门',lc)
# fill lights for teaching interior and dormitory
for k,loc,energy,sx,sy in [('课室',( -56.2,58.5,7.51),77,6,4),('寝室',(-78,-81.1,10.82),46,2,4),('北廊',(-65,63.66,7.69),31,18,1.5)]:
 l=bpy.data.lights.new('柔光 · '+k,'AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=energy;l.color=(.82,.917,1)
 put(l,'室内漫射补光 · '+k,cams,loc)
dr.location=(-77.93,-83.92,9.45);dr.rotation_euler=(Vector((-78.03,-79.2,9.17))-dr.location).to_track_quat('-Z','Y').to_euler()
dr.data.lens=15.2
cam('28 · 寝室回望门口',(-78.22,-78.14,9.52),(-77.43,-82.52,9.21),15.5)
cam('29 · 北廊沿窗',(-66.19,64.25,5.82),(-43.41,62.86,5.55),29)
cam('30 · 故居屋脊',(-70.9,100.1,10.92),(-57,79,5.85),39)
cam('31 · 校门行人视角',(44.17,-25,2.3),(48,31,11.1),22)
# distant buildings on the edges, projected original city textures
def panorama(key,n,coords,loops):
 m=material(n,'bcb9b4');t=m.node_tree;l=t.links.new
 tx=t.nodes.new('ShaderNodeTexImage');tx.image=photo(key);tx.extension='EXTEND';tx.location=(-590,-200)
 e=t.nodes.new('ShaderNodeEmission');l(tx.outputs[0],e.inputs[0]);e.inputs[1].default_value=1.12;l(e.outputs[0],t.nodes.get('Material Output').inputs[0])
 p=Panels()
 for j in range(loops):
  for a,b,h in coords:
   x0,x1=origin+j*width+width*a,origin+j*width+width*b
   corners=[(x0,-7),(x1,-7),(x1,-7+height*h),(x0,-7+height*h)]
   p.skin([(x,ybg,z) if axis==0 else (ybg,x,z) for x,z in corners],n,a,0,b,h)
 o=p.put(n,'12 远景 · 航拍纹理天际线（示意）');o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False
origin=-176;width=103;height=72;ybg=426;axis=0
panorama('towers','莞城 · 北面高层远景',[(0,.06,.59),(.06,.142,.652),(.142,.213,.719),(.213,.275,.64),(.275,.31,.077),(.31,.41,.6),(.41,.485,.677),(.485,.539,.6),(.539,.626,.493),(.626,.76,.081),(.76,.821,.59),(.821,.87,.646),(.87,.912,.55)],1)
width=241;origin=-505;axis=0;height=56;ybg=492
horiz=[(0,.123,.612),(.123,.17,.712),(.17,.211,.635),(.211,.264,.734),(.264,.375,.505),(.375,.522,.598),(.522,.677,.504),(.677,.762,.65),(.762,.951,.46),(.951,1,.555)]
panorama('horizon','莞城 · 远景轮廓',horiz,4)
axis=1;origin=-439;ybg=-461
panorama('horizon','莞城 · 西侧远景轮廓',horiz,4)
# light through cloud, with a separate camera-only background
nt=w.node_tree;l=nt.links.new
tc=nt.nodes.new('ShaderNodeTexCoord');tc.location=(-1140,430)
sky=nt.nodes.new('ShaderNodeTexNoise');sky.location=(-658,537);sky.inputs['Scale'].default_value=6.8;sky.inputs['Detail'].default_value=5
mp=nt.nodes.new('ShaderNodeVectorMath');mp.operation='MULTIPLY';mp.location=(-912,560);mp.inputs[1].default_value=(.7,.7,4.4)
l(tc.outputs['Generated'],mp.inputs[0]);l(mp.outputs[0],sky.inputs[0])
ramp=nt.nodes.new('ShaderNodeValToRGB');ramp.location=(-417,574);ramp.color_ramp.elements[0].position=.256;ramp.color_ramp.elements[0].color=(.52,.586,.679,1);ramp.color_ramp.elements[1].position=.768;ramp.color_ramp.elements[1].color=(1.47,1.597,1.731,1);l(sky.outputs['Fac'],ramp.inputs[0])
lp=nt.nodes.new('ShaderNodeLightPath');lp.location=(-944,73)
mix=nt.nodes.new('ShaderNodeMixRGB');mix.location=(-304,171);mix.inputs[1].default_value=(.862,.926,1,1)
l(lp.outputs[0],mix.inputs[0]);l(ramp.outputs[0],mix.inputs[2]);l(mix.outputs[0],b.inputs[0])
scene.camera=main
for o in coll(trees).objects:
 if o.name.startswith('乔木') and -79<o.location.x<-67 and 106<o.location.y<118:
  o.scale*=.58
# weathering and dark plinth bands
g=G();B=g.box
for xx in np.arange(-81,-30,10):
 for i in [1,2,3,4]:
  zz=.26+4*i
  for y,s in [(62.24,1),(54.76,-1)]:
   B(xx+5,y+s*.11,zz+.017,9.99,.045,.082,'灰砖')
   for k in [-1,1]:
    u=xx+5+3.85*k
    for t in [-1,1]:B(u+t*.526,y+s*.104,zz+.02,.056,.056,2.39,'柚木门')
    B(u,y+s*.103,zz+2.34,1.08,.072,.09,'柚木门')
    B(u,y+s*.105,zz+.011,1.03,.106,.035,'灰砖')
   for x0 in [xx+2.42,xx+7.58]:
    B(x0,y+s*.145,zz+1.46,.218,.029,.27,'白铁')
    for k in range(2):B(x0+(k-.5)*.086,y+s*.17,zz+1.514,.06,.03,.151,'白墙')
for i in range(5):
 for s in [1,-1]:
  x=-76+i*10
  for j in range(4):
   v=x+(j-1.5)*1.54
   B(v,62.36,.26+4*2+1.02,1.46,.022,.027,'灰铝')
for x in [-1,18,37,56,75,94]:
 B(x,28.25,.15,1.35,.83,.47,'灰砖')
 for r in range(12):
  B(x+rnd(-.52,.52),28.25+rnd(-.21,.21),.62,.19,.2,rnd(.17,.38),'草深')
for k in range(3):
 B(53.5,27.76+.34*k,.086+.071*k,47,.4,.076,'灰砖')
g.put('收口 · 门套、窗台与踢脚线',lc)
scene.render.resolution_y=1856
scene.view_settings.exposure=-.21
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_distance=376





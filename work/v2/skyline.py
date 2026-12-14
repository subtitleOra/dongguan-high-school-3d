# Separate linked view with context, preserving the isolated plan and hero view
env='12 远景 · 航拍纹理天际线（示意）'
ctx=bpy.data.scenes.new('06 · 街区透视与机位对照')
setup(ctx);ctx.world=scene.world;ctx.cycles.max_bounces=7;ctx.cycles.samples=48;ctx.render.resolution_x=2560;ctx.render.resolution_y=1440
for col in scene.collection.children:ctx.collection.children.link(col)
scene.collection.children.unlink(coll(env))
ctx.camera=bpy.data.objects['20 · 对照片位 · 生活区东南侧']
ctx.view_settings.exposure=-.23
random.seed(29)
g=G();B=g.box
shade('旧城巷道','665f56','hood',53,152,.83,.25,.78)
shade('天际线玻璃','525b62','upper',60,2,.39,.03,.44)
shade('住宅水泥','938689','flat',24,8,.71,.24)
shade('楼瓦','ab8a7a','oldtile',12,9,.48,.2)
# urban fabric extends past the approximate limits of the local survey
for x,y,dx,dy in [(-337,0,369,1060),(187,351,681,357),(187,-371.5,681,329),(343,-17,348,380)]:
 B(x,y,-3.42,dx,dy,3.38,'旧城巷道')
for x,y,dx,dy in [(-124,-131,53,61),(-126,-101,52,6),(-104,-76,5,68),(-88,-133,75,37)]:
 B(x,y,.018,dx,dy,.06,'青石砖')
for y in [-112,-110,-109,-108,-107,-105,-104]:
 for x in [-143,-132,-121,-110]:
  B(x,y,.087,10.02,.071,.03,'灰砖')
def street(x,y,w,d,levels):
 z=levels*3.26
 c=random.choice(['灰砖','灰墙','石柱','粉釉面砖','住宅水泥','云石','灰墙'])
 B(x,y,-.018,w,d,z,c)
 B(x,y,z,w+.4,d+.42,.23,random.choice(['楼瓦','住宅水泥','旧城巷道','屋面']))
 if random.random()>.26:
  B(x+w*.11,y+d*.21,z+.216,w*.426,d*.37,1.79,c)
  B(x+w*.11,y+d*.21,z+2,w*.44,d*.39,.22,'屋面')
 if random.random()>.63:g.cyl(x-w*.32,y,z+.22,.63,1.74,'钛银',8)
 for j in range(levels):
  for s in [-1,1]:
   B(x,y+s*.5*d,j*3.26+1.06,w-.97,.101,1.63,'天际线玻璃')
   B(x+s*.5*w,y,j*3.26+1.06,.106,d-.84,1.46,'天际线玻璃')
   B(x,y+s*.5*d,j*3.26+.94,w,.47,.16,'灰墙')
 for j in range(1,4):
  for s in [-1,1]:
   B(x+(j-2)*w*.242,y+s*.5*d,.086,.79,.22,z,c);B(x+s*.5*w,y+(j-2)*d*.243,.07,.21,.81,z,c)
for axis,distances in [(0,[186,213,244,281,324,369,416,455]),(1,[-171,-194,-226,-259,-301,-343,-390,-431]),(0,[-238,-278,-328,-378])]:
 for d in distances:
  for loc in range(-451,341,21):
   x,y=((loc,d) if axis==0 else (d,loc))
   if axis==1 and (y>165 or y<-204):continue
   if random.random()<.12:continue
   street(x+rnd(-1.4,1.4),y+rnd(-3,3),rnd(11.2,18.2),rnd(9.5,15.8),random.randint(3,7) if abs(d)<230 else random.randint(4,10))
for x,y in [(-143,-143),(-126,-139),(-141,-123),(-126,-118),(-127,-158),(-142,-159),(-140,-179),(-106,-183),(-113,-192),(-130,-192)]:
 street(x,y,12.5,10.4,random.randint(3,6))
g.put('莞城延伸街坊 · 估算体量与纹理',env)
for y in range(-123,-51,6):
 o=put(random.choice(tms),'西界 · 乔木',env,(-104.34,y,.12),rnd(0,6.28));o.scale=(1.1,1.15,1.56)
for i in range(36):
 o=put(random.choice(tms),'南缘乔木',env,(rnd(-147,-53),rnd(-193,-119),.12),rnd(0,6.28));o.scale=(1.37,1.41,1.68)



g=G();B=g.box
for xx in [181,201,223,246,275,310,342,382,420,462]:
 for yy in range(-211,180,18):
  if random.random()>.08:
   street(xx+rnd(-2,2),yy+rnd(-1,1),rnd(9,16),rnd(11,16),random.randint(2,6) if xx<250 else random.randint(4,10))
g.put('东侧远景 · 街坊体量',env)

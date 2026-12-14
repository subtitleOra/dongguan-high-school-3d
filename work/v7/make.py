from pathlib import Path
exec(Path('../v4/make.py').read_text('utf-8-sig').split("grain('灰麻石'")[0])
random.seed(355)
lc=D.collections['08 东正路 · 校门与街景']
ng=group(lc,'23 · 北院正门与宣传墙')
sg=group(lc,'24 · 南院校门与连棚')
for n in ['南北校门 · 题字与旗帜','石柱 · 线脚与背面留白','校门 · 值班室外廊、宣传栏与路面箭头']:remove(n)
for o in list(D.objects):
 if o.name.startswith('东 莞 中 学') and 46<o.location.x<56:remove(o.name);continue
 if o.name in ['乔木 · 照片补植.007','乔木 · 照片补植.008','乔木.288']:o.hide_viewport=True;o.hide_render=True
# only remove whole connected components with centre within old gate extent
def excise(n,f):
 o=D.objects[n];bm=bmesh.new();bm.from_mesh(o.data);vs=[]
 for v in bm.verts:
  if v.tag:continue
  a=[v];v.tag=True
  for u in a:
   for e in u.link_edges:
    t=e.other_vert(u)
    if not t.tag:t.tag=True;a.append(t)
  x,y,z=sum((u.co for u in a),Vector())/len(a)
  if f(x,y,z):vs.extend(a)
 print('clear',n,len(vs));bmesh.ops.delete(bm,geom=vs,context='VERTS');bm.to_mesh(o.data);bm.free()
excise('校门束柱 · 北院座凳与屋面附属',lambda x,y,z:39<x<61 and 9<abs(y)<12 and z<9)
excise('细部 · 高三楼梯、花台、连廊和校门',lambda x,y,z:33<x<66 and 9<abs(y)<12 and z<9)
excise('桥下 · 路侧石墩和分隔栏',lambda x,y,z:(y<-9.2 and x<66) or (x<64.81 and 6<abs(y)<6.4))
excise('东正路 · 路面与围栏',lambda x,y,z:(30.01<x<66 and 8.55<abs(y)<9.4))
excise('门前引导线、树池、值班室钢棚',lambda x,y,z:39<x<45.2 and -15<y<-9)
grain('浅米色水刷石','f7efd7',.65,(12,12,14),.073)
grain('柱顶白条砖','f9f8f5',.49,(41,41,43),.089)
grain('旧屋檐','938b80',.78,(3,3,4),.61)
grain('浅砂岩','c4b6a2',.62,(30,26,32),.18)
grain('灰白砌块','ada295',.71,(11,12,14),.25)
grain('红锈砌块','aa9081',.75,(11,15,18),.31)
grain('广场暖砖','bdaa97',.65,(30,30,30),.26)
grain('梳灰砖','827e79',.68,(29,29,29),.32)
material('褐色门漆','231c1b',.31,.52)
material('莞红','a71c27',.52)
trans('弧棚烟玻','354051',.24)
white='柱顶白条砖';cream='浅米色水刷石';iron='褐色门漆'
for s,tag in [(1,'12'),(-1,'-7')]:
 m=material('0355 · '+tag,'fdfdfd',.61)
 nt=m.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.location=(-470,60)
 im=D.images.load(str(Path.cwd().parent/'v6'/('35_'+tag+'.jpg')));im.pack();im.name='0355 · '+('北院' if s==1 else '南院')+'门头与展板'
 t.image=im;b=nt.nodes.get('Principled BSDF');nt.links.new(t.outputs[0],b.inputs[0]);nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.23
def panel(n,x,y,z,w,h,uv,c=ng,side=1):
 g=G();g.quad((x-w*.5,y,z),(x+w*.5,y,z),(x+w*.5,y,z+h),(x-w*.5,y,z+h),'0355 · '+('12' if side==1 else '-7'))
 o=g.put(n,c);layer=o.data.uv_layers.new()
 for v,(u,j) in zip(layer.data,uv):v.uv=(u/1380,1-j/538)
 return o
def fence(x1,x2,y,h,c):
 g=G();B=g.box
 B((x1+x2)*.5,y,.076,x2-x1,.333,.526,'灰白砌块')
 for z in [.601,.766,h-.19,h]:B((x1+x2)*.5,y,z,x2-x1,.053,.057,'框')
 for x in np.arange(x1,x2,.139):B(x,y,.574,.027,.041,h-.48,'框')
 for x in [x1,x2]:B(x,y,.08,.327,.366,h+.19,cream)
 g.put('栏墙收口',c)
for s,c,x,y,l,r in [(1,ng,52.84,10.54,2.53,5.39),(-1,sg,52.02,-9.62,3.033,5.92)]:
 f='北院' if s==1 else '南院'
 g=G();B=g.box
 for k in [-1,1]:
  for u,a,h in [(l,1.224,6.735),(r,1.017,5.745)]:
   X=x+u*k
   B(X,y,.05,a,1.385,h-.05,cream)
   for j in [-1,1]:
    for i in range(2):
     W=a-.177*(1+i);D1=1.548+.144*i
     B(X,y,.05,W,D1,h-.047+.126*(i+1),cream)
    B(X+j*(a/2-.105),y,.135,.063,1.47,h-.11,cream)
   B(X,y,h+.247,a-.35,1.413,.064,white)
   for i in range(7):
    B(X+(i-3)*(a-.357)/7,y,h+.304,(a-.357)/7-.019,1.352,.384,white)
   B(X,y,h+.682,a-.351,1.356,.036,white)
   B(X,y,h+.715,a-.417,1.21,.009,'旧屋檐')
  X=x+k*(l+r)/2;w=r-l-.95
  B(X,y,3.94,w,1.142,.926,cream)
  B(X,y,4.869,w,1.067,.021,'旧屋檐')
  for j in [-1,1]:
   B(X,y+j*.576,4.024,w-.182,.027,.728,white)
   for z in [3.978,4.777]:B(X,y+j*.573,z,w-.072,.048,.035,cream)
  B(X,y,3.897,.56,.313,.058,'灰银边')
  B(X,y,3.882,.46,.269,.021,'磨砂石英')
  ob=D.objects[('北门' if s==1 else '南门')+(' · 西扇' if k==-1 else ' · 东扇')]
  ob.location=(x+k*(l-.597),y+s*.538,.021)
  ob.scale.x=(l-.604)/3.42;ob.scale.z=.877
  if s==-1:ob.rotation_euler.z=pi if k==1 else 0;ob.hide_render=True;ob.hide_viewport=True;ob['说明']='南院主通道按航拍使用伸缩门，旧扇备用'
 B(x,y,4.796,2*l-.99,1.27,1.461,cream)
 B(x,y,6.254,2*l-.97,1.18,.046,'旧屋檐')
 for j in [-1,1]:
  B(x,y+.633*j,6.224,2*l-.961,.099,.122,cream)
  B(x,y+.642*j,4.93,2*l-1.268,.027,1.173,white)
  for z in [4.865,6.121]:B(x,y+.659*j,z,2*l-1.18,.069,.033,cream)
 B(x,y,4.732,.854,.405,.078,'灰银边')
 B(x,y,4.718,.726,.352,.034,'磨砂石英')
 for j in range(-2,3):
  X=x+j*(.672 if s==1 else 2.116)
  z=6.273 if abs(X-x)<l else 4.876
  g.cyl(X,y,z,.036,1.894,'镜面钢',9)
  g.cyl(X,y,z,.089,.098,'铝窗',9)
  def flag(u,v):
   return (X+s*(.34+.12*sin(j))*u+.113*sin(6*u+v+j)*u,y+s*.847*u+.134*sin(u*9+v*3+j)*u,z+1.87-1.435*v-.157*u+.077*sin(j+8*u+v)*u)
  for a in range(12):
   for b in range(6):g.quad(flag(a/12,b/6),flag((a+1)/12,b/6),flag((a+1)/12,(b+1)/6),flag(a/12,(b+1)/6),'莞红')
 bevel(g.put(f+' · 四座收分门柱、三跨横梁与五旗',c),.009)
 if s==1:o=panel('北院 · 原片校名字样',x,y-.66,4.997,3.415,1.019,[(614,245),(740,230),(732,196),(604,210)])
 else:
  o=panel('南院 · 街侧校名参照北院',x,y+.66,4.996,3.415,1.019,[(740,230),(614,245),(604,210),(732,196)],sg)
 o.hide_viewport=True;o.hide_render=True;o.name='校名原片参考 · '+f
 # narrow stainless pedestrian lanes
 g=G();B=g.box
 for k in ([-1,1] if s==1 else [1]):
  for i in [-1,0,1]:
   X=x+k*(l+r)/2+.79*i;Y=y+1.37*s
   B(X,Y,.134,.203,1.29,.864,'灰银边')
   B(X,Y,.984,.219,1.343,.078,'镜面钢')
   B(X,Y-.418*s,1.06,.149,.268,.019,'框')
   B(X,Y-.426*s,1.079,.091,.135,.013,'墨绿')
   for j in [-1,1]:
    if abs(i+j)>1:continue
    B(X+j*.224,Y,.319,.251,.048,.612,'净窗')
 g.put(f+' · 侧通道玻璃翼闸',c)
make('sides')
if Path('pine.py').exists():make('pine')
for o in D.objects:
 if o.type!='CAMERA':continue
 if o.name.startswith('41 '):
  o.location=(52.84,-2.97,1.682);o.rotation_euler=(Vector((52.84,10.46,3.518))-o.location).to_track_quat('-Z','Y').to_euler();o.data.lens=21.88
 if o.name.startswith('42 '):
  o.location=(51.54,8.49,1.67);o.rotation_euler=(Vector((52.76,11.08,1.754))-o.location).to_track_quat('-Z','Y').to_euler()
make('details')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'东莞中学_精修07_流畅版.blend'),compress=True)




import bpy, math,random, numpy as np
from pathlib import Path
from math import sin,cos,pi,hypot
from mathutils import Vector
D=bpy.data
scene=bpy.context.scene
dest=Path.cwd().parent.parent/'outputs'/'东莞中学_精修02_流畅版.blend'
mat={m.name:m for m in D.materials}
exec("class G:"+Path('base.py').read_text('utf-8-sig').split('class G:')[1].split('def put(me,n,c,pos')[0])
def canopy(src):
 rng=random.Random(37+int(src.name[-1]))
 cc=src.name[-1]; foliage='樟冠'+cc
 pos=np.empty(len(src.vertices)*3,np.float32);src.vertices.foreach_get('co',pos)
 idx=np.array([i for p in src.polygons if src.materials[p.material_index].name==foliage for i in p.vertices],dtype=np.int32)
 patches=pos.reshape(-1,3)[idx].reshape((36,-1,3))
 g=G()
 g.cyl(0,0,0,.249,1.2,'石柱',6)
 g.cyl(0,0,1.2,.23,3,'树干',6)
 for j in range(9):
  cl=patches[j*4:j*4+4]
  mid=cl.mean((0,1))
  g.beam((0,0,2.51),mid,.19,.19,'树干')
  for i in range(2):
   pts=cl[i*2:i*2+2].reshape(-1,3)
   x,y,z=pts.mean(0)
   r,h=(pts.max(0)-pts.min(0))[[0,2]]*.535
   v=[(x,y,z-h)];f=[];n=6;t0=rng.uniform(0,pi)
   for k in range(2):
    for t in range(n):
     a=(t+0.4*k)*2*pi/n+t0;l=rng.uniform(.81,1.09)*r
     v.append((x+l*cos(a),y+l*sin(a),z+h*((k-.5)*.82+rng.uniform(-.15,.15))))
   v.append((x,y,z+h))
   for t in range(n):
    a=t+1;b=(t+1)%n+1
    f.extend([(0,b,a),(a,b,b+n,a+n),(a+n,b+n,2*n+1)])
   g.add(v,f,rng.choice([foliage,foliage,'香樟叶'+str(rng.choice([0,1,2,3,5,6]))]))
 me=g.mesh('轻量 · '+src.name)
 for p in me.polygons:
  if me.materials[p.material_index].name.startswith(('樟','香樟')):p.use_smooth=True
 return me
def room(src):
 g=G();B=g.box
 B(0,0,0,4.14,8.6,.027,'粉墙');B(-2.04,0,.027,.12,8.6,3.07,'白墙')
 for s in (-1,1):
  B(s*1.31,-4.25,.02,1.5,.14,3.06,'白墙')
  B(s*1.31,2.12,.02,1.5,.13,.92,'白墙')
  B(s*1.31,2.12,.94,1.42,.035,1.53,'透窗')
  B(s*1.475,3.12,.028,1.07,.1,2.32,'瓷砖')
  B(s*.94,3.7,.03,.13,1.14,2.32,'白墙')
  x=s*1.46
  B(x,1.52,.04,.98,.51,1.8,'浅蓝')
  for y in [-2.09,.17]:
   for h in [.35,1.63]:
    B(x,y,h,.95,1.99,.18,'米黄')
    B(x,y-.52,h+.18,.82,.64,.22,'寝具蓝' if s==1 else '寝具绿')
    B(x,y+.67,h+.18,.66,.37,.11,'纸页')
   for k in [-1,1]:
    for a in [-1,1]:B(x+.45*a,y+.96*k,.03,.055,.056,2.03,'铁')
   B(x-s*.45,y+.16,1.97,.047,1.59,.039,'铁')
 B(0,4.24,.02,4.14,.15,.93,'瓷砖')
 B(0,4.24,.95,4.14,.032,1.9,'透窗')
 for u in np.linspace(-2.07,2.07,8):B(u,4.24,.95,.046,.079,1.91,'框')
 B(0,4.24,2.85,4.14,.15,.25,'瓷砖')
 B(0,2.12,2.46,4.14,.15,.64,'白墙')
 B(-.48,-3.75,.03,.08,.99,2.28,'木');B(0,-4.25,2.32,1.1,.12,.78,'白墙')
 return g.mesh('轻量 · '+src.name)
def trim(src,mode):
 # Keep separated architectural elements. Skip rows of individual books, desk fasteners, etc. only in viewport.
 xyz=np.empty(len(src.vertices)*3,np.float32);src.vertices.foreach_get('co',xyz)
 g=G();ar=xyz.reshape(-1,3)
 for j in range(0,len(src.vertices),8):
  v=ar[j:j+8];lo=v.min(0);hi=v.max(0);dx,dy,dz=hi-lo
  m=src.materials[src.polygons[j//8*6].material_index].name
  if mode=='lib':
   if dx<.69 and dy<.06 and dz<.38:continue
  else:
   if m=='铁' and dz<.25:continue
  g.add(v.tolist(),[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
 return g.mesh('轻量 · '+src.name)
proxies={};groups={}
def kind(o):
 if o.type!='MESH':return ''
 n=o.data.name
 if n.startswith('香樟枝叶'):return 'tree'
 if n.startswith(('八人寝 ·','床褥 ·','寝室 · 拖鞋')) and len(o.users_scene)==2 and o.location.length>2:
  x,y,z=o.location
  if abs(x+78)<.09 and abs(y+80.7)<.1 and abs(z-7.96)<.15:return ''
  return 'room' if n.startswith('八人寝 ·') else 'omit'
 if n.startswith('图书馆 · ') and n!='图书馆 · 主阅览室':return 'lib'
 if n.startswith('推定 · 教室陈设') and len(o.users_scene)==2:return 'class'
 return ''
def pair(c):
 if c not in groups:
  high=D.collections.new('原始细节 · 渲染');low=D.collections.new('轻量替身 · 视口')
  high.color_tag='COLOR_02';low.color_tag='COLOR_04'
  c.children.link(high);c.children.link(low);high.hide_viewport=True;low.hide_render=True;groups[c]=(high,low)
 return groups[c]
counts={}
for o in list(D.objects):
 k=kind(o)
 if not k:continue
 assert len(o.users_collection)==1,o.name
 c=o.users_collection[0];high,low=pair(c)
 high.objects.link(o);c.objects.unlink(o)
 counts[k]=counts.get(k,0)+1
 if k=='omit':continue
 m=o.data
 if m not in proxies:
  proxies[m]=canopy(m) if k=='tree' else room(m) if k=='room' else trim(m,k)
 a=D.objects.new('预览 · '+o.name,proxies[m]);low.objects.link(a)
 a.hide_render=True;a.hide_select=True
 a.parent=o
 a['说明']='随原物体变换 · 仅用于预览'
print('proxies',counts)
for s in D.scenes:
 s.cycles.device='GPU';s.cycles.preview_samples=12
 s.cycles.use_preview_adaptive_sampling=True
 s.cycles.preview_adaptive_threshold=.15
 s.cycles.use_preview_denoising=True
 s.cycles.preview_denoising_start_sample=4
 s.cycles.preview_denoiser='OPTIX'
 if hasattr(s.cycles,'preview_denoising_use_gpu'):s.cycles.preview_denoising_use_gpu=True
for screen in D.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   sp=area.spaces.active;sh=sp.shading
   sh.type='SOLID';sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_shadows=False;sh.show_cavity=False;sh.show_object_outline=False;sh.show_specular_highlight=True
   sp.overlay.show_overlays=False;sp.clip_end=3000
  elif area.type=='OUTLINER':
   sp=area.spaces.active
   if hasattr(sp,'show_restrict_column_viewport'):sp.show_restrict_column_viewport=True
   if hasattr(sp,'show_restrict_column_render'):sp.show_restrict_column_render=True
D.texts.new('00 · 流畅版使用说明').write("""东莞中学 · 精修 02 流畅版
建议用实体着色浏览校园。按 Z 可切换材质预览或渲染。渲染预览使用 GPU，最多 12 采样。F12 保留精修版采样和原始细节。
01 为校园全景，06 含远处街区。高三二层、B 栋内景机位所在寝室和 02、03 剖视保留完整几何。
为减少显示负担，树木、其他宿舍室内、部分课室家具和书架在视口内使用替身。父物体仍为原件，替身不参与 F12。
若需编辑替换过的物体，在大纲视图展开对应集合，关闭绿色“轻量替身 · 视口”的显示器图标，再打开橙色“原始细节 · 渲染”的显示器图标。保持相机图标不变。
替身只跟随原件的位置、旋转和缩放，网格编辑后轮廓不会自动更新。
此副本来自磁盘上的精修 02。打开中的未保存修改不在此文件内。""")
bpy.context.view_layer.update()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
print('SAVED',dest)



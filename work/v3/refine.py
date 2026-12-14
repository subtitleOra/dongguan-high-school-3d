import bpy,math,random,sys,numpy as np
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
random.seed(592)
rnd=random.uniform
D=bpy.data
scene=D.scenes[0]
out=Path.cwd().parent.parent/'outputs'
def src(n):return Path('../v2/'+n+'.py').read_text('utf-8-sig')
mat={m.name:m for m in D.materials}
exec('def material('+src('base').split('def material(')[1].split("for i in '白墙")[0])
exec('def trans('+src('base').split('def trans(')[1].split("trans('透窗")[0])
exec('def glow('+src('base').split('def glow(')[1].split("glow('灯'")[0])
exec('class G:'+src('base').split('class G:')[1].split('def put(me,n,c,pos')[0])
exec('def rail('+src('base').split('def rail(')[1].split('def hip(')[0])
exec('def unit('+src('base').split('def unit(')[1])
exec('def rod('+src('pal').split('def rod(')[1].split('def edgeRounded')[0])
def put(me,n,c,pos=(0,0,0),a=0):
 o=D.objects.new(n,me);c.objects.link(o);o.location=pos;o.rotation_euler.z=a;return o
def group(c,n,h=False):
 g=D.collections.new(n);c.children.link(g);g.hide_viewport=h;g.color_tag='COLOR_02' if h else 'COLOR_05';return g
def bevel(o,w=.003):
 m=o.modifiers.new('高光倒角','BEVEL');m.width=w;m.segments=2;m.limit_method='ANGLE';m.angle_limit=.62;m.show_viewport=False;m.harden_normals=True
cams=D.collections['10 相机与光照']
exec('def cam('+src('finish').split('def cam(')[1].split("main=cam")[0])
font=D.fonts['Microsoft YaHei Bold']
def txt(n,pos,size,c,m='玄',az=0):
 d=D.curves.new(n,'FONT');d.body=n;d.font=font;d.size=size;d.align_x='CENTER';d.align_y='CENTER';d.extrude=.0006;d.materials.append(mat[m]);o=put(d,n,c,pos,az);o.rotation_euler.x=pi/2;return o
def light(n,pos,energy,sx,sy,col=(.89,.944,1),target=None):
 l=D.lights.new(n,'AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=energy;l.color=col
 o=put(l,n,cams,pos)
 if target:o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def grain(n,col,rough,sc,strength=.13,metal=0):
 m=material(n,col,rough,metal);nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;b=nt.nodes.get('Principled BSDF')
 uv=N('ShaderNodeTexCoord');uv.location=(-1100,0);mp=N('ShaderNodeVectorMath');mp.operation='MULTIPLY';mp.inputs[1].default_value=sc;mp.location=(-860,0);L(uv.outputs['Object'],mp.inputs[0])
 no=N('ShaderNodeTexNoise');no.location=(-650,0);no.inputs['Scale'].default_value=1;no.inputs['Detail'].default_value=4;L(mp.outputs[0],no.inputs[0])
 cr=N('ShaderNodeValToRGB');cr.location=(-340,100)
 for e,p,t in zip(cr.color_ramp.elements,[.24,.78],[1-strength,1+strength]):
  e.position=p;e.color=tuple(v*t for v in m.diffuse_color[:3])+(1,)
 L(no.outputs[0],cr.inputs[0]);L(cr.outputs[0],b.inputs['Base Color'])
 bump=N('ShaderNodeBump');bump.location=(-315,-160);bump.inputs['Strength'].default_value=.155;bump.inputs['Distance'].default_value=.0018;L(no.outputs[0],bump.inputs['Height']);L(bump.outputs[0],b.inputs['Normal'])
 return m
for i in '暖釉:e3d6be 岩灰:82817c 桦木边:a75d2f 奶白钢:e3e5df 磨砂黑:292929 白铝:f5f5f4 墙面:fcfcfa 墨绿:125852 红管:b62b25 活页:e9e8df 奶蓝:75bce2 浅粉:eb9b9b 苹果绿:a8c86b 珊瑚:df766d 玫瑰:bd5254 柠黄:ffce57 藏蓝:18284a 宝蓝:224686 赭红:a42e2b 深红绒:660e15 松绿:09804d 浅绿:9ac54a 赛场蓝:29477e 漆黑:121719 枪黑:363c41 灰绒:949a9a'.split():
 n,c=i.split(':');material(n,c,.29 if n in ['暖釉','奶白钢','珊瑚','松绿'] else .53)
grain('清漆桦木','da9049',.29,(56,1.6,66),.35)
grain('风管锌板','acb7bf',.27,(13,16,21),.17,.78)
grain('磨砂石英','ebe9e3',.27,(206,206,206),.24)
grain('粉笔痕','1a5047',.58,(2,1.6,6),.46)
grain('浅米吸音板','eee5d5',.65,(87,79,94))
material('镜面钢','c3cbd1',.185,.93);material('古铜金','e3ad58',.28,.69)
glow('面光','f3faff',7);glow('白屏','cbe3f8',1.94);glow('赛灯','fff6eb',16);glow('暖灯','ffc689',5)
trans('净窗','759aab',.89)
for k in ['classroom','gym','outside','gate']:
 if Path(k+'.py').exists():exec(compile(Path(k+'.py').read_text('utf-8-sig'),k+'.py','exec'),globals())
for s in [D.scenes[0],D.scenes[5]]:
 s.cycles.samples=96;s.cycles.adaptive_threshold=.022;s.cycles.use_denoising=True
show=D.scenes[5].copy()
show.name='07 · 精修机位 32–43'
show.use_fake_user=True;show.frame_start=32;show.frame_end=43
show.render.resolution_x=2560;show.render.resolution_y=1440;show.render.resolution_percentage=100
show.view_settings.exposure=.0
show.timeline_markers.clear()
for i in range(32,44):
 c=next(o for o in show.objects if o.name.startswith(str(i)+' ') and o.type=='CAMERA')
 show.timeline_markers.new(c.name,frame=i).camera=c
show.camera=show.timeline_markers[0].camera;show.frame_set(32)
bpy.context.window.scene=scene
for p in Path('.').glob('*.md'):
 t=D.texts.new(p.stem);t.write(p.read_text('utf-8-sig'))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'东莞中学_精修03_流畅版.blend'),compress=True)
print('SAVED',len(D.objects))



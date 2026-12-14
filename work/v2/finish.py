cams='10 相机与光照'
def cam(n,loc,target,lens=48,ortho=0):
 d=bpy.data.cameras.new(n);d.lens=lens;d.clip_end=3000;d.clip_start=.04
 if ortho:d.type='ORTHO';d.ortho_scale=ortho
 o=put(d,n,cams,loc);o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();return o
main=cam('01 全校鸟瞰',(-293,-457,384),(14,-20,6),ortho=518)
front=cam('02 东正路', (45,-99,22),(47,40,15),31)
ch=cam('03 绿瓦楼与天文台',(24,67,41),(80,85,8),38)
gym=cam('04 体育馆',(-8,-174,53),(86,-108,14),43)
plan=cam('05 总平面',(7,-19,470),(7,-19,0),ortho=428)
cl=cam('06 高三 210 室内',(-51.75,61.45,5.92),(-59.4,57.65,5.69),21)
hall=cam('07 北廊',(-78.45,63.86,5.84),(-51,63.54,5.64),23)
dr=cam('08 宿舍 B 栋',(-78.09,-84.67,9.52),(-78.06,-79.01,9.29),18)
sp=cam('09 体育馆内场',(103,-122,8.8),(84,-107,6.8),22)
scut=cam('10 高三二层剖视',(-43,13,67),(-50.6,55.3,4.85),ortho=79.5)
dcut=cam('11 宿舍示意',(6.7,-9,10.5),(0,0,1.25),ortho=11.6)
scene.camera=main
world=bpy.data.worlds.new('晴空');world.use_nodes=True;scene.world=world
bg=world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.73,.83,.98,1);bg.inputs[1].default_value=.57
ld=bpy.data.lights.new('午后阳光','SUN');ld.energy=3.7;ld.angle=.081;ld.color=(1,.91,.77)
sun=put(ld,'午后阳光',cams,(60,-90,125));sun.rotation_euler=Vector((.54,.48,-1)).to_track_quat('-Z','Y').to_euler()
def setup(s):
 s.world=world;s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=10
 s.render.resolution_x=2000;s.render.resolution_y=1600;s.render.resolution_percentage=100
 s.render.image_settings.file_format='PNG'
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.render.filepath='//'
setup(scene)
cut=bpy.data.scenes.new('02 · 高三二层剖视');setup(cut)
for obj in list(coll(floor2).objects)+list(coll(floor2+'/课桌椅与讲台（推定）').objects):cut.collection.objects.link(obj)
cut.collection.objects.link(scut);cut.collection.objects.link(sun);cut.camera=scut
cut.render.resolution_x=2000;cut.render.resolution_y=1080
cg=G();cg.box(-50,55,-.05,320,320,.05,'背景')
co=bpy.data.objects.new('展示台',cg.mesh('剖视背景'));cut.collection.objects.link(co)
#cut.view_layers[0].layer_collection.children[coll(floor2).name].children[coll(floor2+'/天花设备（推定）').name].exclude=True
ds=bpy.data.scenes.new('03 · 八人寝推定');setup(ds);ds.camera=dcut
ds.collection.objects.link(dcut);ds.collection.objects.link(sun)
ob=bpy.data.objects.new('宿舍 · 八人间 A–C 参考',dms[0]);ds.collection.objects.link(ob)
cg=G();cg.box(0,0,-.18,4.18,8.69,.18,'白墙');cg.box(0,0,-.6,200,200,.05,'背景')
ob=bpy.data.objects.new('寝室示意底座',cg.mesh('示意底座'));ds.collection.objects.link(ob)
# add the registered colored sparse data in a separate scene
ps=bpy.data.scenes.new('04 · 航拍测点对照');setup(ps);ps.camera=plan;ps.collection.objects.link(plan);ps.collection.objects.link(sun)
a=np.load('level.npz');p=a['points'];col=a['colors']
x,y,z=p.T
mask=(x>-110)&(x<145)&(y>-193)&(y<155)&(z>-2)&(z<48)
v=p[mask];color=col[mask]
me=bpy.data.meshes.new('SfM 原始测点 · 范围裁切');me.from_pydata(v.tolist(),[],[])
attr=me.color_attributes.new(name='Color',type='BYTE_COLOR',domain='POINT');attr.data.foreach_set('color_srgb',np.column_stack([color/255,np.ones(len(color))]).astype(np.float32).ravel())
po=bpy.data.objects.new('摄影测量 · 彩色稀疏点',me);ps.collection.objects.link(po);po['保留点数']=len(v)
cloudmat=material('实测色','ffffff')
nt=cloudmat.node_tree;at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='Color';nt.links.new(at.outputs[0],nt.nodes.get('Principled BSDF').inputs[0]);me.materials.append(cloudmat)
md=po.modifiers.new('测点 · 半径 0.24 m','NODES');ng=bpy.data.node_groups.new('顶点转点云','GeometryNodeTree');md.node_group=ng
ng.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');ng.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
nodes=[ng.nodes.new(n) for n in ['NodeGroupInput','GeometryNodeMeshToPoints','GeometryNodeSetMaterial','NodeGroupOutput']]
for i,n in enumerate(nodes):
 n.location=(i*220,0)
 if i:ng.links.new(nodes[i-1].outputs[0],n.inputs[0])
nodes[1].inputs['Radius'].default_value=.24;nodes[2].inputs['Material'].default_value=cloudmat
ps.render.resolution_x=1600;ps.render.resolution_y=1850
# orthomosaic plane
g=G();g.box(10,-30,-2.38,380,420,.02,'白地')
me=g.mesh('航拍定位参考');base=bpy.data.objects.new('正射拼接参考 · 有拼缝及局部误差',me);ps.collection.objects.link(base)
im=atlas
om=material('实拍拼接','ffffff');nt=om.node_tree;tex=nt.nodes.new('ShaderNodeTexImage');tex.image=im;nt.links.new(tex.outputs[0],nt.nodes.get('Principled BSDF').inputs[0]);me.materials[0]=om
uv=me.uv_layers.new()
for l in me.loops:
 u=me.vertices[l.vertex_index].co;uv.data[l.index].uv=((u.x+180)/380,(u.y+240)/420)
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  s=a.spaces.active;s.clip_end=3000;s.clip_start=.03;s.overlay.show_overlays=False;s.shading.color_type='MATERIAL';s.shading.light='STUDIO';s.shading.show_cavity=True;s.shading.cavity_type='WORLD';s.shading.show_shadows=True
  r=s.region_3d;r.view_location=(15,-20,6);r.view_distance=440;r.view_rotation=main.rotation_euler.to_quaternion();r.view_perspective='ORTHO'
exec(compile(Path('extra.py').read_text('utf-8-sig'),'extra.py','exec'))
exec(compile(Path('fine.py').read_text('utf-8-sig'),'fine.py','exec'))
exec(compile(Path('last.py').read_text('utf-8-sig'),'last.py','exec'))
exec(compile(Path('skyline.py').read_text('utf-8-sig'),'skyline.py','exec'))
bpy.context.view_layer.update()
bpy.data.texts.new('请先阅读 · 复原说明').write(Path('notes.md').read_text('utf-8-sig') if Path('notes.md').exists() else '莞中')
font.pack()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'东莞中学_莞城本部_精修02.blend'),compress=True)
print('SAVED',len(bpy.data.objects))








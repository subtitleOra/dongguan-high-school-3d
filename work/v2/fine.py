import json
names=['主楼南面','A 栋南面','生活区东南侧','高三与故居','D 栋北面','绿瓦楼前','故居航拍','绿瓦楼旗台']
for k,(p,R,f) in json.load(open('cams.json')).items():
 o=cam(k+' · 对照片位 · '+names[int(k)-18],p,(0,0,0),f);o.rotation_euler=Matrix(R).to_euler()
view=cam('26 · 北廊教室窗边',(-78.75,61.28,5.88),(-80.68,57.5,5.91),25)
cam('27 · 高三课室后排',(-51.49,55.99,5.73),(-59.6,59.46,5.93),19.5)
# Overcast sky. Keep white-background sectional views on original lighting.
w=world.copy();w.name='莞城 · 春日漫射天光';scene.world=w
nt=w.node_tree;b=nt.nodes.get('Background');b.inputs[0].default_value=(.89,.94,1,1);b.inputs[1].default_value=1.06
ld.energy=1.42;ld.angle=.53;ld.color=(1,.955,.887)
scene.cycles.max_bounces=7
scene.cycles.samples=48
scene.camera=bpy.data.objects.get('18 · 对照片位 · 主楼南面')
scene.render.resolution_x=2560;scene.render.resolution_y=1440
scene.view_settings.look='AgX - Medium High Contrast'
scene.view_settings.exposure=-.24



import bpy
from pathlib import Path
D=bpy.data
o=D.objects['东正路 · 路面与围栏']
assert not any(67.78<v.co.x<72.7 and -7.2<v.co.y<-4 and v.co.z>4.8 for v in o.data.vertices)
lamp=D.objects['南门路缘 · 弧臂路灯']
assert all(lamp.name in D.scenes[i].objects for i in [0,5,6,7])
assert max((lamp.matrix_world@v.co).x for v in lamp.data.vertices)<58
assert all(x.packed_file for x in D.images)
bridge=D.objects['桥面 · 灰麻石分缝、双横梁和四角方灯']
print('Bridge top',[(round((bridge.matrix_world@v.co).x,2),round((bridge.matrix_world@v.co).y,2)) for v in bridge.data.vertices if v.co.z>7.89])
assert sum(1 for v in bridge.data.vertices if v.co.z>7.89)==16
print('CHECKED',len(D.scenes),len(D.images))

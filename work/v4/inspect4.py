import bpy
from mathutils import Vector
d=bpy.data
for o in d.scenes[0].objects:
 if o.type!='MESH' or o.name.startswith('预览'):continue
 a=[o.matrix_world@Vector(i) for i in o.bound_box];x,y,z=zip(*a)
 if max(x)>57 and min(x)<83 and max(y)>-23 and min(y)<22 or any(s in o.name for s in ['穹顶','泳池','筒柱','体育馆','环柱','拱顶','棕榈','场边停车','照壁']):
  if ('停车' in o.name or '车辆' in o.name) and min(y)<-35:continue
  print(o.name,o.users_collection[0].name,*(round(n,1) for n in (min(x),max(x),min(y),max(y),min(z),max(z))))


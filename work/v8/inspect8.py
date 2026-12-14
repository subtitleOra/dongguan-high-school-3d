import bpy
for o in bpy.data.scenes[5].objects:
 x,y,z=o.matrix_world.translation
 if o.type=='MESH' and not o.hide_render and ((-105<x<-50 and -152<y<-114) or (abs(x+78)<.21 and abs(y+80.7)<.21 and z<10)or (x>-92.1 and x<-80 and y>-79 and y<-68 and '桌' in o.name and z<1)):
  print(o.name,tuple(round(v,2) for v in o.location),[round(v,1) for v in o.dimensions])
print([m.name for m in bpy.data.materials if '木' in m.name or '寝具' in m.name or '练习' in m.name])

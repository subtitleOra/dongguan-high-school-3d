from pathlib import Path
exec(Path('../v4/make.py').read_text('utf-8-sig').split("grain('灰麻石'")[0])
print([s.name for s in D.scenes], bpy.context.scene.name)

for o in scene.objects:
 x,y,z=o.location
 if o.type=='MESH' and (43<x<76 and -166<y<-55) and not o.hide_render:print(o.name,round(x,2),round(y,2),o.hide_viewport,tuple(round(v,1) for v in o.dimensions))

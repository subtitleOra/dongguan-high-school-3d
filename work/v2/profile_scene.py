import bpy,collections,time
d=bpy.data
print('version',bpy.app.version_string)
def faces(o):
 return len(o.data.polygons) if o.type=='MESH' else 0
def tri(o):return len(o.data.loops)-2*faces(o) if o.type=='MESH' else 0
for s in d.scenes:
 print(s.name,'faces',sum(map(faces,s.objects)),'tris',sum(map(tri,s.objects)), 'links', len(s.collection.objects),len(s.collection.children))
for c in d.scenes[5].collection.children:
 print(c.name,len(c.all_objects),sum(map(tri,c.all_objects)),len(c.children),[a.name for a in c.children][:5])
count=collections.Counter(o.data for o in d.scenes[5].objects if o.type=='MESH')
for m,n in sorted(count.items(),key=lambda x:-x[1]*len(x[0].polygons))[:30]:
 print(m.name,n,len(m.polygons),n*len(m.polygons))
print('mods',collections.Counter([m.type for o in d.objects for m in o.modifiers]))
print('hardware',bpy.context.preferences.system.gpu_backend)
print([(a.spaces.active.shading.type,a.spaces.active.shading.show_cavity,a.spaces.active.shading.show_shadows) for a in bpy.context.screen.areas if a.type=='VIEW_3D'])
print([x for x in dir(d.scenes[0].render) if 'simplify' in x or 'texture' in x])

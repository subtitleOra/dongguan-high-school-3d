import bpy
D=bpy.data
print('Scenes',[(s.name,len(s.objects),s.camera.name) for s in D.scenes])
print('Materials',len(D.materials),'Meshes',len(D.meshes),'Objects',len(D.objects),'Text',[(a.name,len(a.as_string())) for a in D.texts])
print('Cameras',len(D.cameras),'Points',[(obj.name,len(obj.data.vertices))for obj in D.objects if obj.name.startswith('摄影测量')])
assert all(i.packed_file for i in D.images)
assert all(i.packed_file or i.filepath=='<builtin>' for i in D.fonts)
assert len(D.scenes)==6 and all(s.camera and s.camera.name in s.objects for s in D.scenes)
print('Default',bpy.context.scene.name)
print('Comparison',D.scenes[3].camera.data.ortho_scale)
print('TEX',len(D.images),sum(bool(i.packed_file) for i in D.images))
assert '精修 02' in D.texts[0].as_string()
assert all(m.validate(verbose=False)==False for m in D.meshes)
print('Mesh check passed')
print('Saved')



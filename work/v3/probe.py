import bpy
D=bpy.data
for o in D.objects:
 if (o.name.startswith(('主楼 · ','体育馆 ·','内场 ·','东 莞','细部 · 高三楼','课室陈设','灯扇 ·','09 ','南北校门','篮球场 ·')) and (not '.' in o.name or '东 莞' in o.name)) or (abs(o.location.x-38)<.01 and abs(o.location.y-38.94)<.01 and o.location.z<6):
  print(o.name,o.data.name,tuple(round(i,2) for i in o.location),[m.name for m in o.modifiers],len(o.users_scene),o.users_collection[0].name,len(o.data.vertices) if o.type=='MESH' else 0)
print([i.name for i in D.fonts]);print([s.name for s in D.scenes]);print([m.name for m in D.materials if '玻' in m.name or '窗' in m.name or '金' in m.name])
for s in [D.scenes[0],D.scenes[5]]:print(s.world.name,s.view_settings.exposure,s.cycles.samples,s.camera.name,s.view_settings.view_transform,s.view_settings.look)


import bpy,sys
from pathlib import Path
pr=bpy.context.preferences.addons['cycles'].preferences
pr.compute_device_type='OPTIX';pr.get_devices()
for d in pr.devices:d.use=d.type=='OPTIX';print(d.name,d.type,d.use)
print('PACK',[(i.name,bool(i.packed_file)) for i in bpy.data.images],[(i.name,bool(i.packed_file)) for i in bpy.data.fonts])
args=sys.argv[sys.argv.index('--')+1:]
for q in args:
 i=int(q);s=sorted(bpy.data.scenes,key=lambda x:x.name)[1 if i==10 else 2 if i==11 else 3 if i==12 else 4 if i==16 else 5 if i in [2,4,13,18,19,20,21,22,23,24,25,31] else 0]
 bpy.context.window.scene=s
 if i<10 or i in [13,14,15,17] or i>=18:s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(f'{(12 if i==17 else i):02d} '))
 s.cycles.device='GPU'
 size={21:(1120,840),1:(1200,870),16:(920,1020),5:(820,1000),10:(1250,670),11:(820,820),12:(820,1000)}.get(i,(1080,608))
 hi=Path('hi.flag').exists()
 s.cycles.samples=(26 if i in [6,7,8,9,14,15,27,28,29,30] else 15) if hi else 4
 s.render.resolution_x=size[0]*(2 if hi else 1);s.render.resolution_y=size[1]*(2 if hi else 1)
 s.view_settings.exposure={15:.34,14:.38,6:1.1,7:1.32,8:1.39,26:1.5,27:1.25,28:1.62,29:1.33,18:-.26,20:-.23,22:-.13,21:.13,25:-.21,9:1.18,3:-.24,4:-.36,2:-.29,1:-.12}.get(i,0)
 if i==5:s.camera.data.ortho_scale=443
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96
 s.render.filepath=str(Path.cwd()/f'r{i}.jpg')
 bpy.ops.render.render(write_still=True,scene=s.name)








import bpy,sys,time,os
from pathlib import Path
s=bpy.context.scene
T=sys.argv[-1]
p=bpy.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX';p.get_devices()
for d in p.devices:d.use=d.type=='OPTIX'
s.cycles.device='GPU';s.cycles.samples=4
s.render.resolution_percentage=100
for a in [1,8]:
 s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(f'{a:02d} '))
 s.render.resolution_x=680;s.render.resolution_y=480 if a==1 else 384
 s.view_settings.exposure=-.21 if a==1 else 1.39
 s.render.image_settings.file_format='PNG'
 s.render.filepath=str(Path.cwd()/f'{T}{a}.png')
 bpy.ops.render.render(write_still=True)


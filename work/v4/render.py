import bpy,sys
from pathlib import Path
pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.get_devices()
for d in pr.devices:d.use=d.type=='OPTIX'
args=sys.argv[sys.argv.index('--')+1:];hi='hi' in args
for q in args:
 if q=='hi':continue
 i=int(q);s=bpy.data.scenes[5 if i>=44 or i in (4,18,31,34,38,39,40,41,42,43) else 0]
 bpy.context.window.scene=s
 s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(f'{i:02d} '))
 s.cycles.device='GPU';s.cycles.samples=(44 if i in (32,33,35,36,37,9) else 16) if hi else 4
 s.cycles.adaptive_threshold=.025 if hi else .1
 s.render.resolution_x,s.render.resolution_y=(1920,1080) if hi else (896,504)
 s.view_settings.exposure={32:.39,33:.21,34:.15,35:-.24,36:-.23,37:-.22,9:-.22}.get(i,-.19)
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97
 s.render.filepath=str(Path.cwd()/f'r{i}.jpg')
 bpy.ops.render.render(write_still=True,scene=s.name)


from pathlib import Path
for name in ['base','surf','pal','inside','north','south','sport','land','district','details','room','nature','finish']:
 p=Path(name+'.py')
 if p.exists():
  print('BUILD',name,flush=True);exec(compile(p.read_text('utf-8-sig'),str(p),'exec'))
print('BUILT',len(bpy.data.objects))




from pathlib import Path
s=Path('orbit.py').read_text('utf-8-sig')
s=s.replace('sp=a.spaces.active','sp=a.spaces.active;sp.shading.show_shadows=False')
exec(compile(s,'noshadow.py','exec'))

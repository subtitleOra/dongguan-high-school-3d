from pathlib import Path
p=Path('east.py')
s=p.read_text('utf-8-sig')
s=s[:s.index('for v in bm.verts:')]+'''bm.verts.ensure_lookup_table()
end=next(j for j in range(1696,4520) if bm.verts[j].co.z==0 and bm.verts[j+4].co.z>2 and bm.verts[j+2].co.x-bm.verts[j].co.x>5)
for v in bm.verts:
 if 1688<=v.index<end:v.co.z*=.57
'''+s[s.index('vs=[v for v'):]
p.write_text(s,'utf-8')
p=Path('context.py')
s=p.read_text('utf-8-sig')
s=s[:s.index('for i in range(8):\n y=-162')]+s[s.index('for j in range(10):\n B(76.636'):]
p.write_text(s,'utf-8')

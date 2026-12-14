from pathlib import Path
def edit(n,pairs):
 p=Path(n+'.py');s=p.read_text('utf-8-sig')
 for a,b in pairs:assert a in s,a;s=s.replace(a,b)
 p.write_text(s,'utf-8')
edit('context',[('if 121-.02<=v.co.x<=131.46 and -84<v.co.y<-69.7:v.co.z*=.582','if False:pass'),(' z=f*3.06;',' if i>2:f=round(f*.70)\n w*=.79;d*=.76\n z=f*3.06;'),('72.8,-158.88','68.8,-158.88'),('o.location=(68.8,-158.88,.15)','o.location=(68.8,-158.88,.15);o.scale*=1.36'),('rnd(13,21),rnd(9,17)','rnd(15,24),rnd(13,19)')])
edit('east',[('vs=[v for v in bm.verts','for v in bm.verts:\n if 1688<=v.index<4520 and v.co.y<-69.4:v.co.z*=.57\nvs=[v for v in bm.verts')])
edit('road',[('and o.location.y>-69','and o.location.y<0')])
edit('ground',[("B(51.9+s*7.95","B(51.9+s*7.95")])


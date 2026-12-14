from pathlib import Path
p=Path('bridge.py');a=p.read_text('utf-8-sig');a=a[:a.index('me=D.objects')]+"""cut('篮球场 · 半场 · 排球与网球',lambda x,y,z: 70<x<77 and -14<y<-8 and z>.17)
me=D.objects['篮球场 · 半场 · 排球与网球'].data
for v in me.vertices:
 x,y,z=v.co
 if 64.7<x<99.2 and -71<y<-8:
  if -40<y:v.co.y-=8.34
  else:v.co.y-=8.34
 if abs(x-91)<9 and y>-9:pass
me.update()
g=G();g.box(81.3,-74.48,.067,35.57,8.24,.066,'跑道')
g.put('南梯前球场延伸',c)
"""+a[a.index("o=D.objects.get('乔木"):]
a=a.replace('79.12','78.41').replace('=-13.44;o.scale*=.89','=-13.12;o.scale*=1.05').replace('g.cyl(x,y,z+.441,.092,v,random.choice([\'叶2\',\'叶3\',\'叶1\',\'苹果绿\']),5)',"""m=random.choice(['叶2','叶3','叶1','苹果绿'])
   for t in range(5):
    a=rnd(0,6.28);u=x+.123*cos(a);w=y+.123*sin(a)
    g.quad((x,y,z+.335),(u-.036*sin(a),w+.036*cos(a),z+.418+v*.69),(u+.033*cos(a),w+.033*sin(a),z+.394+v),(u+.036*sin(a),w-.036*cos(a),z+.418+v*.69),m)""")
p.write_text(a,'utf-8-sig')


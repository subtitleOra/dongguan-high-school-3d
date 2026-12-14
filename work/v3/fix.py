from pathlib import Path
exec(Path('tune.py').read_text('utf-8-sig').split("tune('classroom'")[0])
tune('outside',[('40.1,-53.28,7.91','43.65,-59.23,9.23'),('(75,-92.07,12.4),29','(75,-92.07,12.74),24'),('(115,-174.5,46.02),(88,-116,18.77),39','(109,-171.5,48.02),(88,-116,18.03),31'),("exec(code)\nfor top","""code=code.replace("g.beam(u,v,.049,.058,'卷边铝镁板')","if j>=14:g.beam(u,v,.04,.058,'灰墙')").replace("if j!=14 or not high","if True")
exec(code)
for top in [True,False]:
 for x in np.arange(-23.95,24.05,.484):
  R=28.2 if top else 25.6;S=26.45 if top else 39.3
  l=sqrt(max(0,.91**2-(x/R)**2));start=0 if top else sqrt(max(0,1-(x/24.75)**2))*.48
  if start>=l:continue
  for d in [-1,1]:
   def at(y):
    r=hypot(x/R,y);a=atan2(y*d,x/R);u,v,z=shell(a,r,top)
    return (u,v,z-.008)
   for a in range(13):
    p,q=at(start+(l-start)*a/13),at(start+(l-start)*(a+1)/13)
    g.beam(p,q,.042,.056,'钛银');g.beam((p[0]+.021,p[1],p[2]),(q[0]+.021,q[1],q[2]),.022,.045,'铁')
for top"""),("x/24.75)**2))*.48","x/24.75)**2))*.52"),("code=code.replace(\"stairs","code=code.replace(\"B(59,cy,12.4\",\"B(59,cy,12.4\").replace(\"stairs")])
tune('gate',[("  ob['使用']","  if k==1:ob.scale.y=-1\n  ob['使用']"),('for j in range(4):','for j in range(5):'),('(j-1.5)*.123','(j-2)*.113'),('B(x,y,.143+j','B(x,y,.085+j'),("x+.48,33.23","x+.48,33.23"),('31.15,31.46,6.46','33.34,31.46,6.46')] [:-1])
tune('classroom',[('31.15,31.46,6.46','33.34,31.46,6.46'),("g.put('第二层 · 水杯、书页、笔记、书包和书架',ch,hero)","g.put('第二层 · 水杯、书页、笔记、书包和书架',cr,hero)")])
tune('gym',[('B(0,0,10.444,33.7,34.26,.244,\'枪黑\')',"""B(0,0,10.444,29,34.26,.244,'枪黑')
B(-16.23,0,10.444,3.52,26.41,.244,'枪黑')"""),('B(14.45,6.62*s,.04','B(14.45,6.62*s,.04')])


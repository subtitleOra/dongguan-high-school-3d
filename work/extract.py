from survey import *
Path('frames').mkdir(exist_ok=True)
for i in [0,2,3,4,18,23,5,6,7,8,9,22,24,25,26,14,12,13,15]:
 v=vs[i]
 cmd=['ffmpeg','-loglevel','error','-y','-c:v','hevc_cuvid','-resize','1600x900','-i',str(v),'-map','0:v:0','-vf','fps=1/'+('4' if i in (0,2,3,4) else '2'),'-q:v','2',f'frames/{i:02d}_%03d.jpg']
 print(i,flush=True)
 if sp.call(cmd):break
 files=sorted(Path('frames').glob(f'{i:02d}_*.jpg'))
 sheet=Image.new('RGB',(1440,((len(files)+7)//8)*103));d=ImageDraw.Draw(sheet)
 for j,path in enumerate(files):
  im=Image.open(path);im.draft('RGB',(170,90));im.thumbnail((180,102));x=j%8*180;y=j//8*103;sheet.paste(im,(x,y))
  d.text((x,y),str(j+1),fill='white',stroke_width=1,stroke_fill='black',font_size=14)
 sheet.save(f'grid{i}.jpg',quality=90)

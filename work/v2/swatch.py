from PIL import Image,ImageDraw
from pathlib import Path
a=Image.new('RGB',(1120,1260));d=ImageDraw.Draw(a)
for i,f in enumerate(sorted(Path('tex').glob('*.jpg'))):
 b=Image.open(f);b.thumbnail((278,155));x=i%4*280;y=i//4*180;a.paste(b,(x,y+20));d.text((x,y),f.name)
a.save('swatch.jpg',quality=95)

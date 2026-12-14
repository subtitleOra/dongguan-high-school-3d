from PIL import Image,ImageDraw
import sys
args=sys.argv[1:]
a=Image.new('RGB',(1100,316*((len(args)+1)//2)))
for j,i in enumerate(args):
 im=Image.open('r%s.jpg'%i);im.thumbnail((549,315));x=(j%2)*550;y=(j//2)*316;a.paste(im,(x,y));ImageDraw.Draw(a).text((x+5,y),i,stroke_width=1,stroke_fill='black',fill='white',font_size=19)
a.save('test.jpg',quality=95)

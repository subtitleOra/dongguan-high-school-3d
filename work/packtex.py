import cv2,numpy as np
from PIL import Image
from pathlib import Path
def crop(name,key,box):
 a=Image.open('tex/'+name+'.jpg');a=a.crop(box)
 w,h=a.size;b=Image.new('RGB',(2*w,2*h));b.paste(a,(0,0));b.paste(a.transpose(0),(w,0));b.paste(b.crop((0,0,w*2,h)).transpose(1),(0,h));b.save('tex/'+key+'.jpg',quality=98)
crop('turf','grass',(12,77,460,321))
crop('track','epdm',(10,205,24,387))
crop('rubber','paint',(2,3,56,105))
crop('roofmain','flat',(54,365,658,516))
crop('metal','aluminium',(6,51,465,190))
crop('old','historic',(16,29,159,340))
crop('solar','collector',(30,20,832,153))
crop('court2','brick',(460,201,701,400))
crop('stone','cement',(2,3,851,26))
crop('redtile','red',(26,22,710,69))
a=Image.open('tex/dormD.jpg');a.crop((457,205,1590,1181)).save('tex/outer.jpg',quality=98)
a=Image.open('tex/clwin.jpg');a.crop((10,4,2500,69)).save('tex/win.jpg',quality=98)
a=Image.open('tex/sr.jpg');a.crop((94,96,1428,207)).save('tex/white.jpg',quality=98)
a=Image.open('geo.jpg')
def pick(n,x,y,w,h):
 b=a.crop(((x+180)*12,(180-y)*12,(x+180+w)*12,(180-y+h)*12));b.save('tex/'+n+'.jpg',quality=98)
pick('square',18,97,48,36)
pick('slab',12,25,12,8)
pick('mainroof',1,38,27,5)
pick('hood',118,6,45,135)
pick('lane',-45,-10,90,174)
pick('garden',-89,128,80,60)


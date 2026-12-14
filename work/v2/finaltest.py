from pathlib import Path
from PIL import Image
import re,base64,hashlib,io
page=next(Path('../../outputs').glob('精修02*.html')).read_text('utf-8')
ims=re.findall('data:image/jpeg;base64,([A-Za-z0-9+/=]+)',page)
print('textures:',len(ims));assert len(ims)==44
for s in ims:
 raw=base64.b64decode(s,validate=True)
 im=Image.open(io.BytesIO(raw));im.verify()
print('all images decoded and verified')
for n in [1,2,4,6,7,8,9,10,11,13,14,15,17,18,19,20,21,22,23,24,25,27,28,29,30,31]:
 p=Path('r%d.jpg'%n)
 assert base64.b64encode(p.read_bytes()).decode() in page,p
print('26 previews all match final renders')


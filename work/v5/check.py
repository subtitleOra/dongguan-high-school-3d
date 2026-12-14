from pathlib import Path
import subprocess
from PIL import Image
target=Path('../../outputs/精修05_天桥与体育馆对照.html').resolve()
chrome=[r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--no-first-run','--disable-extensions','--disable-gpu','--user-data-dir='+str(Path('gallery-check').resolve()),'--window-size=1440,940','--virtual-time-budget=6000']
def call(flags):return subprocess.run(chrome+flags,capture_output=True,timeout=30,check=True)
call(['--screenshot='+str(Path('gallery.png').resolve()),target.as_uri()])
im=Image.open('gallery.png');im.thumbnail((960,670));im.save('page.jpg',quality=93)
test=Path('inspect.html')
test.write_text(target.read_text('utf-8').replace('</body>',"""<script>
let tests=data.map(v=>{let im=new Image();im.hidden=true;im.src=v[7]||v[6];document.body.append(im);return im})
window.addEventListener('load',()=>{
if (!tests.every(x=>x.naturalWidth>900)) {document.body.innerText='REFERENCE_FAIL';return}
try{
for (let i=0;i<data.length;i++) {
 show(i);
 if(list.children[i].firstChild.naturalWidth!=1920)throw Error('render '+i);
 if(data[i][7]){split(43);if(range.value!=43)throw Error('range')}
}
for(let k=0;k<4;k++){filterBy(k);if(list.children.length!=[12,8,2,2][k])throw Error('filter '+k)}
filterBy(0);step(1);if(data[current][0]!=44)throw Error('switch')
document.body.innerText='CHECK_SUCCESS_12';
}catch(e){document.body.innerText='FAIL '+e}
})
</script></body>"""),encoding='utf-8')
r=call(['--dump-dom',test.resolve().as_uri()]);print(r.stdout[-150:]);assert b'CHECK_SUCCESS_12</body>' in r.stdout[-180:]




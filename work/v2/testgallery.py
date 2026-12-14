import subprocess
from pathlib import Path
from PIL import Image
file=next(Path('../outputs').glob('*.html')).resolve()
chrome=[r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-extensions','--disable-gpu','--no-first-run','--no-default-browser-check','--user-data-dir='+str(Path('local-gallery-test').resolve()),'--window-size=1340,930','--virtual-time-budget=2500']
def run(args):
 r=subprocess.run(chrome+args,capture_output=True,timeout=28)
 if r.returncode:print(r.stderr[-700:])
 return r
run(['--screenshot='+str(Path('gallery.png').resolve()),file.as_uri()])
im=Image.open('gallery.png');im.thumbnail((940,660));im.save('gallery-test.png')
test=Path('interactions.html')
test.write_text(file.read_text('utf-8').replace('</body>','').replace('</html>',"""<script>
document.querySelectorAll('#grid img').forEach(el=>el.loading='eager');window.addEventListener('load',async()=>{
try{
let sizes=[...document.querySelectorAll('#grid img')].map(el=>el.naturalWidth);
if(sizes.length!=17||Math.min(...sizes)<1640) throw Error('decode');
set(12);if(q('#map').style.getPropertyValue('--cut')!='12%') throw Error('slider');
q('#filters button:nth-child(3)').click(); if(grid.children.length!==6)throw Error('filter');
grid.firstChild.click();if(!modal.open)throw Error('dialog');show(1);if(q('#heading').textContent!='210 教室')throw Error('navigation');
modal.close();document.body.innerText='GALLERY_CHECK_OK';
}catch(e){document.body.innerText='GALLERY_CHECK_FAIL '+e}
})
</script></html>"""),encoding='utf-8')
r=run(['--dump-dom',test.resolve().as_uri()])
print(r.stdout[-150:]);print(r.returncode)



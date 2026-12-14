import subprocess
from pathlib import Path
from PIL import Image
file=next(Path('../../outputs').glob('精修02*.html')).resolve()
chrome=[r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-extensions','--disable-gpu','--no-first-run','--no-default-browser-check','--user-data-dir='+str(Path('compare-chrome').resolve()),'--window-size=1440,960','--virtual-time-budget=1200']
def run(args):
 r=subprocess.run(chrome+args,capture_output=True,timeout=45)
 if r.returncode:print(r.stderr[-700:])
 return r
run(['--screenshot='+str(Path('screen.png').resolve()),file.as_uri()])
im=Image.open('screen.png');im.thumbnail((1080,730));im.save('screen.jpg',quality=92)
test=Path('check.html')
test.write_text(file.read_text('utf-8').replace('</body>','').replace('</html>',"""<script>
window.addEventListener('load',()=>{
try{
if(list.children.length!==26||!Array.from(list.querySelectorAll('img')).every(x=>x.naturalWidth>1500))throw Error('decode');
filterBy(1);if(list.children.length!=8)throw Error('compare');
range.value=15;range.dispatchEvent(new Event('input'));if(box.style.getPropertyValue('--split')!=='15%') throw Error('slider');
step(1);if(el('title').textContent!='主楼南立面')throw Error('nav');
filterBy(2);if(el('title').textContent!='高三 210 教室')throw Error('class');
list.children[1].click();if(el('two').textContent!='上一版')throw Error('dorm');
filterBy(3);if(!range.hidden) throw Error('single');
document.body.innerText='PAGE_CHECK_PASS'
}catch(e){document.body.innerText='PAGE_CHECK_FAIL '+e}
})
</script></html>"""),encoding='utf-8')
r=run(['--dump-dom',test.resolve().as_uri()])
print(r.stdout[-170:]);assert b'<body>PAGE_CHECK_PASS' in r.stdout


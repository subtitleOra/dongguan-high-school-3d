from concurrent.futures import ThreadPoolExecutor
import urllib.request,io
from PIL import Image
def ref(pair):
 i,u=pair
 try:
  im=Image.open(io.BytesIO(urllib.request.urlopen(u,timeout=7).read()));im.thumbnail((880,600));im.convert('RGB').save(f'ref{i}.jpg',quality=96);print(i,im.size)
 except Exception as e:print(str(e)[:52])
list(ThreadPoolExecutor(6).map(ref,enumerate(["https://p9.itc.cn/q_70/images03/20210730/2f02cfce71a14053b02e4bb20c1a64f4.jpeg","https://q3.itc.cn/q_70/images03/20250410/ae9184d6e0294e0486b465190d7592c3.jpeg","https://p7.itc.cn/q_70/images03/20220502/861f375c8b374bc0a82450bb3ea26f1f.jpeg","https://media.nfnews.com/nfplus/ossfs/pic/xy/202504/20/683a9cdf-f23d-42e1-b025-34764cc55fae.jpg","https://marine.sysu.edu.cn/sites/default/files/inline-images/1_687.jpg","https://p1.itc.cn/images01/20211012/52c1017266a14d569190f079a2180315.jpeg"])))


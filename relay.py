"""东莞中学 V8 交接工具。Python 3.10+ 标准库。"""
from pathlib import Path
import json, argparse, hashlib, os, shutil, subprocess, sys, time, urllib.request, re

ROOT = Path(__file__).resolve().parent
URL = "https://github.com/subtitleOra/dongguan-high-school-3d/releases/download/campus-v8/"
LOCAL = ROOT/".local"
def read(p):
    return json.loads((ROOT/p).read_text("utf-8-sig"))

def digest(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024), b""):
            h.update(b)
    return h.hexdigest()

def target(path):
    dest = (ROOT/path).resolve()
    if not dest.is_relative_to(ROOT) or dest == ROOT:
        raise ValueError("路径超出项目目录")
    return dest

def fetch(part):
    n = part["name"]
    if not re.fullmatch(r"[a-z0-9-]+\.part[0-9]+", n):
        raise ValueError(n)
    p = target(".cache/"+n)
    p.parent.mkdir(exist_ok=True)
    total = part["size"]
    for attempt in range(4):
        try:
            if p.exists() and p.stat().st_size >= total:
                if digest(p) == part["sha256"]:
                    return p
                p.unlink()
            off = p.stat().st_size if p.exists() else 0
            print("下载", n, off, "/", total, flush=True)
            req = urllib.request.Request(URL+n, headers={"Range":f"bytes={off}-"} if off else {})
            with urllib.request.urlopen(req,timeout=90) as r:
                if r.status == 206 and not r.headers.get("Content-Range","").startswith(f"bytes {off}-"):
                    raise ValueError("分片偏移不符")
                with p.open("ab" if r.status==206 else "wb") as f:
                    shutil.copyfileobj(r, f, 1024*1024)
            if p.stat().st_size == total and digest(p)==part["sha256"]:
                return p
            raise OSError("分片长度或摘要不符")
        except OSError as exc:
            if getattr(exc,"code",0)==404:
                raise SystemExit(n+" 尚未发布，请稍后重试。已完成分片会保留。")
            if attempt==3:
                raise
            time.sleep(2**attempt)
    raise OSError(n)

def restore(row, check=False):
    dst = target(row["path"])
    if dst.exists():
        if dst.stat().st_size!=row["size"] or digest(dst)!=row["sha256"]:
            raise SystemExit(f"本地文件已变化，未覆盖。请另存后重试 {dst}")
        print("校验通过",dst.name)
        return
    if check:
        raise SystemExit("缺少 "+str(dst))
    parts=[fetch(x) for x in row["parts"]]
    dst.parent.mkdir(parents=True,exist_ok=True)
    import tempfile
    with tempfile.NamedTemporaryFile(dir=dst.parent,delete=False) as f:
        tmp=Path(f.name)
        for p in parts:
            with p.open("rb") as r:
                shutil.copyfileobj(r,f,1024*1024)
    try:
        if tmp.stat().st_size!=row["size"] or digest(tmp)!=row["sha256"]:
            raise ValueError("合并校验失败 "+str(dst))
        os.link(tmp,dst)
    finally:
        tmp.unlink(missing_ok=True)
    for p in parts:
        p.unlink(missing_ok=True)
    print("已恢复", dst.name)

def blender():
    b = os.getenv("BLENDER") or shutil.which("blender") or r"C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe"
    if not Path(b).is_file():
        raise SystemExit("请将环境变量 BLENDER 设为 Blender 5.3 可执行文件完整路径")
    return b

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",nargs="?",default="start",choices=["start","build","videos","all","verify","open","check","rebuild","status","baseline"])
    parser.add_argument("--video",type=int,choices=range(27))
    args=parser.parse_args()
    action=args.action
    models=read("models.json")
    rows=read("assets.json") if (ROOT/"assets.json").exists() else models
    if action=="status":
        for r in rows:
            f=target(r["path"])
            print(("缺少" if not f.exists() else "一致" if f.stat().st_size==r["size"] and digest(f)==r["sha256"] else "已更改"),r["path"])
        sys.exit()
    if action in ("all","videos") and len([x for x in rows if x["group"]=="videos"])!=27:
        sys.exit("原片清单尚未同步，请更新 main")
    if action=="videos":
        selected=[r for r in rows if r["group"]=="videos" and (args.video is None or r["parts"][0]["name"].startswith(f"video-{args.video:02d}."))]
    elif action=="all":
        selected=rows
    elif action in ("build","rebuild"):
        selected=models
    else:
        selected=models[:1]
    for row in selected:
        restore(row,action=="verify")
    v8=target(models[0]["path"])
    if action=="open":
        subprocess.Popen([blender(),"--disable-autoexec",str(v8)])
    if action in ("check","rebuild"):
        cmd=[blender(),"-b","--factory-startup","--disable-autoexec","--python-exit-code","1"]
        if action=="rebuild":
            LOCAL.mkdir(exist_ok=True)
            import tempfile
            dest=Path(tempfile.mkdtemp(dir=LOCAL,prefix="rebuild-"))/"v8.blend"
            subprocess.run(cmd+[str(target(models[1]["path"])),"-P","make.py"],cwd=ROOT/"work/v8",env=dict(os.environ,DGZX_OUT=str(dest)),check=True)
            v8=dest
        subprocess.run(cmd+[str(v8),"-P","verify8.py"],cwd=ROOT/"work/v8",check=True)
        print(v8)
    if action=="baseline":
        LOCAL.mkdir(exist_ok=True)
        with (LOCAL/"baseline.json").open("w",encoding="utf-8") as f:
            json.dump(dict(id="campus-08-"+models[0]["sha256"][:8],sha256=models[0]["sha256"],blender="5.3.0",objects=3191,scenes=8,unit="METRIC",scale_length=1.0),f,indent=2)
        print(LOCAL/"baseline.json")


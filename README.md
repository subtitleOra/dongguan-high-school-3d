# 东莞中学 · 莞城本部三维重建

**当前交接版 V8**　以 2025 年 3 月航拍为主，室内陈设、部分屋面和街坊均含推定。用于视觉复原，缺实测控制点。请以实拍为证据，不要把模型渲染图当作独立证据。

![生活区](work/v8/r20.jpg)

## 从这里开始

安装 Git、Python 3.10 以上版本和 Blender 5.3。下载工程只用 Python 标准库。克隆时可以跳过大部分历史图片，第一次执行只取约 117 MiB 的 V8。

```powershell
git clone --depth=1 --filter=blob:none --sparse https://github.com/subtitleOra/dongguan-high-school-3d.git
cd dongguan-high-school-3d
git sparse-checkout set work/v8 work/v7 work/v6 work/v4 work/v3 work/v2
python relay.py start
python relay.py open
```

Blender 不在 PATH 或 Windows 默认 Steam 路径时，先设置 `$env:BLENDER = 'D:\Blender\blender.exe'`。只用网页版下载 ZIP 也能运行。使用 ZIP 时请从 main 下载最新版，Release 自动生成的源码包可能早于交接程序。

| 命令 | 用途 |
| --- | --- |
| `python relay.py check` | 恢复原版 V8、核对 SHA-256，在后台用 Blender 检查贴图、天桥、双门和新增网格 |
| `python relay.py build` | 取回 V7、V8 两版可编辑工程 |
| `python relay.py rebuild` | 从 V7 执行 work/v8/make.py，在 .local 下新建独立版本并回读，保留原工程 |
| `python relay.py baseline` | 生成 .local/baseline.json，供 dgzx-team 独立工作副本核对 |
| `python relay.py videos --video 24` | 只取第 24 号视频，编号从 0 开始。省略 --video 获取 27 段原片 |
| `python relay.py all` | 恢复各版工程、原片和摄影测量数据库，另留约 32 GiB 空间 |
| `python relay.py status` | 离线核对本机已有的大文件，列出缺失或有改动的文件 |

大文件在 [campus-v8 Release](https://github.com/subtitleOra/dongguan-high-school-3d/releases/tag/campus-v8)。程序按分片续传，先核对分片再核对整文件。遇到不同版本会停下，请把自己的修改另存。上传期间部分原片暂不可取，遇到 404 时可稍后重跑相同命令。全量克隆请执行 `git sparse-checkout disable` 和 `git pull --ff-only`，获取 originals 内的原图、work/frames 抽帧、work/model 稀疏点云、outputs 各版对照页。

## 下一班如何做

1. 先读 [交接单](HANDOFF.md)。把 outputs 中 V8 另存为一个新文件。不要在 V8 上再执行 V7 → V8 脚本。
2. 只改所领模块，提供实拍编号、同机位前后图、改动范围和待核对项。建模和复核由不同的人完成。
3. [dgzx-team](https://github.com/subtitleOra/dgzx-team) 用于协作调度。两边基线尚未统一，不能直接沿用旧补丁。模型只在维护者副本合成。

![故居](work/v8/r21.jpg)
![阅览室推定陈设](work/v8/r14.jpg)


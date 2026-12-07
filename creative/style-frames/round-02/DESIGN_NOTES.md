# 第二轮艺术优化 · 交付与重建

日期：2026-12-07。本轮根据用户最新明确指令推进四张原有风格帧，并新增三个5—8秒动态母题；这项授权取代项目规则中“第一轮后停止”的阶段限制。范围仍是艺术探索，不是完整纪录片制作。AGENTS.md、ART_DIRECTION_V1.0.md和第一轮全部文件保持原样。

## 实际作品

四张优化版均为1920×1080，保留独立SVG、可编辑文字及嵌入字体：

| ID | 源 | 预览 | 相对第一轮的修改 |
|---|---|---|---|
| SF01-A | [SVG](SF01-A.svg) | [PNG](preview/SF01-A.png) | 单一纪年主形；窄条残影；轻微错位；红线转向并通向画外，去掉框架感；标题与注释分层 |
| SF01-B | [SVG](SF01-B.svg) | [PNG](preview/SF01-B.png) | 照片不再被压暗；调整图文占比；日期与馆藏号独立排布；明确“早于第一次战役”“非第一次战役现场” |
| SF02-A | [SVG](SF02-A.svg) | [PNG](preview/SF02-A.png) | 经纬网退后；水系、城市与三八线区分；标签不再与主线争抢；增加三级地图体系 |
| SF02-B | [SVG](SF02-B.svg) | [PNG](preview/SF02-B.png) | 缩窄边栏；扩大图面；提高城市、河流和经纬文字尺寸；保留图框和注释体系 |

动态概念：

| ID | 成片 | 动态源 | 规格 |
|---|---|---|---|
| MC01 · 线的译法 | [MP4](motion/MC01.mp4) | [HTML](motion/MC01.html) | 1920×1080 / 30fps / 240帧 / 8秒 / 无音轨 |
| MC02 · 折页里的半岛 | [MP4](motion/MC02.mp4) | [HTML](motion/MC02.html) | 同上 |
| MC03 · 未抵达的句号 | [MP4](motion/MC03.mp4) | [HTML](motion/MC03.html) | 同上 |

每个动态方案另含640px宽、10fps的GIF小预览，九张实际关键帧与拼版，以及从最终MP4解码产生的密集帧序列检查图。GIF仅用于快速观看，以MP4的30fps节奏为准。

## 具体设计取舍

SF01-A没有重新另起一种美术风格。保留暖白、墨黑、砖红与巨型纪年；年份只定义一个主形，上下片段的裁切区不重叠。时间残影限制在8px窄条，避免两组完整数字叠加。画面也去掉重复出现的小年份。红线由矩形折角改为穿过纪年、缓和转向、继续出画的开放路径，不构成数据曲线或量化预测。

SF01-B保留同一张真实照片，全幅按比例从800×621放大至1120×869.4，约1.4倍。没有调低照片曝光、覆盖渐变暗场、补画人物或进行AI锐化。文字从照片上撤到独立暗部，照片自身承担历史重量。保留扫描原有损痕和分辨率限制；如进入最终大屏成片，仍应寻找更高清馆藏扫描。

SF02-A保留深青海面与浅灰绿陆地。蓝色实线是自然水系，砖红虚线是历史纬线参考，细灰网格是定位辅助；不使用阵营色块。城市点按原坐标投影，只移动文字及引线。区域与局部样张作为设计体系的验证件，不属于新战役分镜。

SF02-B图面从1334×726增至1476×784，面积增加约19.5%。与本轮A版共用0.00074像素/米的基础投影比例，相比第一轮均匀放大约8.8%，未拉伸地理形态。城市字号由30px提高到36px；减去小号罗马字说明，把空间留给中文标签。

## 打开与比较

打开 [index.html](index.html)，可用浏览器原生视频控件观看三个MP4并比较两轮静态作品，不需要服务端。也可以直接用本机视频播放器打开MP4。没有定制播放器应用。

- [第二轮四图拼版](preview/contact-sheet.png)
- [第一轮 / 第二轮并排拼版](preview/before-after.png)
- [地图三级样张](preview/map-levels.png)
- [第一轮原审稿页](../round-01/index.html)
- [动态方案理念](MOTION_CONCEPTS.md)
- [艺术审查与推荐](ART_REVIEW.md)

## 可编辑性与确定性

静态SVG保留命名图层、文字及嵌入字体。新增字符时应修改生成脚本并重建，以更新字体子集。使用不支持SVG网页字体的矢量软件时，可以手动指定assets/fonts中的原始OFL字体。

动态HTML是源场景，配套 `motion.js` 负责动作、`geometry.js` 保存本地投影数据；各方案还保留SVG图层母版。直接打开HTML可循环预览。实际成片由 `seekFrame(帧号)` 决定每帧画面，逐帧渲染后交给FFmpeg编码；不依赖实时计时器录屏。HTML预览的实时循环不参与成片生成。

所有几何变形均发生在明确的概念段：MC01中纬线变河流、河流变时间轴时地图完全撤去；地图恢复后使用原始投影节点。MC02改变的是揭示窗口和观看尺度，不扭曲地图。MC03的时间线先完成形态匹配，再出现对应地图。

## 重建命令

从项目根目录执行。素材已经保留，本轮生成、渲染、编码均不需要访问网络。

```powershell
# 仅首次配置需要联网安装项目内依赖
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r scripts/requirements-round02.txt

# 构建静态、三级地图和动态源
.\.venv\Scripts\python.exe scripts/build_round02.py
.\.venv\Scripts\python.exe scripts/build_motion02.py
.\.venv\Scripts\python.exe scripts/write_review02.py

# 渲染静态，并逐帧编码三个8秒MP4
.\.venv\Scripts\python.exe scripts/render_round02.py --static --motion

# 最终视频解码、反向逐帧定位、原件保留和本地链接检查
.\.venv\Scripts\python.exe scripts/check_round02.py
```

使用已有Chrome或Edge，无需下载Playwright专用浏览器。FFmpeg由项目内imageio-ffmpeg包提供，没有系统级安装。若浏览器子进程受到沙箱限制，需要在允许启动本机无界面浏览器的环境执行渲染脚本。

`--motion MC03`可只重建一个动态方案；`--motion --keys-only`只渲染审查关键帧；`--review`可生成对比页截图。辅助脚本与路径均相对于项目组织。

第一轮文件的SHA-256在第二轮动工前保存在 `round-01-preservation.json`，渲染与最终检查都验证其未改变。机器检查结果记录于 `QUALITY_CHECK.json`，不以此替代人工观看实际画面。

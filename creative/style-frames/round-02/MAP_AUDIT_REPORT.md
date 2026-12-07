# TASK_MAP_001 地图重建审计报告

审计日期：2026-12-07（Asia/Shanghai）。状态：本地重建及工程检查完成，等待 ChatGPT 独立审查；本报告不是独立审查通过声明。

## 1. 执行范围与基线

完整阅读 AGENTS.md、ART_DIRECTION_V1.1.md 和 TASK_MAP_001.md；初始工作区干净，main 基线为 `1a4bbec48773d7a1ea944dcfccb3b80764388416`。核对已提交的 `f1719fc` 与 `b962d1d` 水系修改，沿用其分类与拼接逻辑。保留 SF01-A、SF02-A、MC03 的已批准方向，未进入旁白、配乐或长片制作，也未改动研究资料与第一轮成果。

## 2. 直接读取的地理数据

来源：项目内 Natural Earth Rivers + Lake Centerlines 5.0.0，Public Domain；Land 5.1.1。原始数据位于 `assets/geodata/`（项目根目录相对路径）。许可与来源沿用 [ASSET_SOURCES.md](ASSET_SOURCES.md)，输入文件 SHA-256 见 [audit/MAP_OUTPUT_CHECK.json](audit/MAP_OUTPUT_CHECK.json)。此次没有联网替换素材或将现代水系认作1950年精细河道。

| featurecla | 点数 | 原始起点（经度，纬度） | 原始终点（经度，纬度） |
|---|---:|---|---|
| River | 251 | 125.33642578125, 40.64137604374412 | 128.090576171875, 41.91749909061912 |
| River | 31 | 124.37021484375003, 40.098260809369116 | 124.959228515625, 40.45392487186912 |
| Lake Centerline | 26 | 125.33642578125, 40.64137604374412 | 124.959228515625, 40.45392487186912 |

拼接顺序为31点 River 正向 → 26点 Lake Centerline 反向 → 251点 River 正向。两处共享端点完全一致，采用零容差匹配，308个原始点去掉2个重复连接点后为306个顶点。集合核对确认全部来源顶点保留，没有吸附、插值、平滑或人工补线。未知分类与点数结构变化立即抛错。

所有名称定位共用 River 251点线段第73个原始顶点（零基72）：`126.13779296875003, 41.057245184369116`；该点不属于 Lake Centerline。静态引线起点和动态标签位置均由这个顶点投影得到。

## 3. 源代码检查后修正

- 原标签使用近似经纬度，已改为上述真实 River 顶点。
- 拼接端点容差从 `1e-6` 收紧至0；增加预期分类和线段点数硬检查，保留原拼接函数。
- MC01 真实地图阶段直接显示两段 River 实线，独立 Lake Centerline 虚线只随真实水系阶段出现；抽象转译仍使用完整连续路径。
- 原 MC01/MC03 的底色遮罩随透明度淡入，可能使其下的连续实线短暂透出。已移除这种叠色方式。MC03 改用完整306点路径控制揭示遮罩，实际可见图层始终为两段实线与一段虚线；MC02 同样直接显示全部分类线段。
- 检查脚本从每片5帧抽查升级为每片240帧正向渲染后逐帧反向 seek 像素哈希对比，并每帧检查水系 DOM 状态。

## 4. 实际命令与执行结果

系统 `python` 为3.14.8，但缺少 `shapefile`。使用已有项目虚拟环境 `.venv/Scripts/python.exe`，未安装新依赖。以下命令均在项目根目录执行，日志保存在 `audit/`：

```powershell
.venv/Scripts/python.exe -m compileall scripts
.venv/Scripts/python.exe scripts/build_round02.py
.venv/Scripts/python.exe scripts/build_motion02.py
.venv/Scripts/python.exe scripts/write_review02.py
.venv/Scripts/python.exe scripts/render_round02.py --static --motion
.venv/Scripts/python.exe scripts/check_round02.py
.venv/Scripts/python.exe scripts/audit_map_outputs.py
.venv/Scripts/python.exe scripts/render_round02.py --review
```

编译、静态构建、动态构建、审查页生成、渲染、质量检查及补充几何/GIF检查均实际执行。首轮沙箱内 Playwright 驱动启动停滞，经最小复现确认后终止；同环境沙箱外启动成功，经自动审批后完成渲染和检查。没有跳过失败步骤或将未运行结果记作通过。GitHub 访问在沙箱内 DNS 失败，沙箱外只读远程核对成功。

## 5. 生成文件

以下路径相对于本报告所在目录 `creative/style-frames/round-02/`：

| 类型 | 路径 |
|---|---|
| 四张静态可编辑源 | `SF01-A.svg`、`SF01-B.svg`、`SF02-A.svg`、`SF02-B.svg` |
| 区域、局部源 | `map-system/SF02-A-regional.svg`、`map-system/SF02-A-local.svg` |
| 6张全尺寸PNG及6张缩略图 | `preview/{SF01-A,SF01-B,SF02-A,SF02-B,SF02-A-regional,SF02-A-local}.png` 与对应 `-thumb.png` |
| 静态对照拼版 | `preview/contact-sheet.png`、`preview/before-after.png`、`preview/thumbnail-check.png`、`preview/map-levels.png` |
| 3份动态成品 | `motion/MC01.mp4`、`motion/MC02.mp4`、`motion/MC03.mp4` |
| 3份GIF | `motion/MC01.gif`、`motion/MC02.gif`、`motion/MC03.gif` |
| 动态可编辑源 | `motion/MC01.svg/.html`、`motion/MC02.svg/.html`、`motion/MC03.svg/.html`、`motion/motion.js`、`motion/geometry.js` |
| 关键帧与序列 | `motion/keyframes/MC01/`、`MC02/`、`MC03/`，每片9张；`motion/MC0*-storyboard.png`、`motion/MC0*-decoded-sequence.png`、`motion/MC0*-poster.png` |
| 最终MP4解码复核画面 | `audit/MC01-decoded-090.png`、`audit/MC02-decoded-120.png`、`audit/MC03-decoded-210.png` 与对应 `-thumb.png` |
| 审查入口 | [index.html](index.html)、`preview/review-page.png` |
| 机器记录 | [QUALITY_CHECK.json](QUALITY_CHECK.json)、[audit/MAP_OUTPUT_CHECK.json](audit/MAP_OUTPUT_CHECK.json)、`audit/MC0*-seek-sha256.json`、`map-system/LOD.json`、`build-manifest.json`、`motion/spec.json` |

静态片头PNG重建后与此前版本像素保持一致；SVG字体子集序列化可能更新，不代表改变创意设计。第一轮完全不变。

## 6. 视频、确定性与GIF检查

三个MP4均为1920×1080、30fps、240帧、8秒、无音轨。实际交付MP4逐帧解码，并经 FFmpeg `-v error -xerror` 全片解码；不是仅检查编码声明。

| 文件 | 解码帧数 | 不同像素帧数 | 严格解码 | 正反向seek逐帧一致 | 音轨 |
|---|---:|---:|---|---|---:|
| MC01 | 240 | 204 | 通过 | 240/240 | 0 |
| MC02 | 240 | 228 | 通过 | 240/240 | 0 |
| MC03 | 240 | 231 | 通过 | 240/240 | 0 |

共720个画面执行逐帧水系状态检查，1440次全尺寸截图用于正反向像素比对。每个GIF实际解码80帧、640×360、总时长8000毫秒。离线审查页面三个原生视频均成功播放并推进时间；资源检查记录在质量文件中。

## 7. 实际视觉审查

已逐一打开并查看六张1920×1080静态PNG及六张480×270缩略图、三张九宫格关键帧，以及从最终MP4解码的 MC01第90帧、MC02第120帧、MC03第210帧的全尺寸和缩略图。

- 中文标题和地图标注正常，无方框缺字；构建同时执行字体 cmap 覆盖检查。未见标题、图例和页脚裁切或覆盖。
- SF02-A 全景／区域／局部与 SF02-B 实际SVG均匹配三个原始投影线段；River实线、Lake Centerline虚线；图例区分两者。名称引线只指向River。
- 日本海标签无“（东海）”括注；保留黄海等原有其他地理标注。区域和局部图按镜头范围省略画外海域名称，没有强行挪动地理标签。三八线仍为历史分界参考。
- 全尺寸地图可辨虚线符号与端点连续关系；局部图最清楚。480×270全景、图册及动态缩略图的湖泊段只有少量像素，短虚线和底部小字辨读有限，不能据缩略图作精细水系审查。这是明确保留的观看尺度限制，不宣称低分辨率下完全消除误读。
- MC01在抽象转换阶段撤去真实地图及湖泊虚线；MC02地图展开和收拢中保留分类；MC03沿完整路径揭示，最终两段River与湖泊虚线均可见。未增加战场、部队或军事路线。
- 保持已批准设计结论，不重新评分或另选主方向。独立审查仍应实际播放三份MP4，复核运动观看体验与缩略图中的短虚线辨识。

## 8. 第一轮保护与范围核对

`round-01-preservation.json` 中28个文件的SHA-256全部一致；渲染、主质量检查与补充检查分别执行这一保护。没有改动 `creative/style-frames/round-01/`、原始档案、字体或地理数据。基线以外的代码修改仅针对地图分类、标签锚点、检查和审查入口。

## 9. 失败、限制与交付状态

最终没有未解决的编译、几何、渲染、解码、确定性或第一轮哈希失败。此前系统Python依赖不足、沙箱内Playwright启动停滞及GitHub DNS失败已采用现有虚拟环境／获批的沙箱外执行解决，保留于本报告。

Natural Earth 1:10m仍是现代概化底图；局部3.2×放大不增加地形精度，不用于1950年河道、桥梁、渡口、道路、山脊或战术态势。没有新增此类素材。缩略图短虚线可读性与正式片头的地图停留时间留给独立审查，本轮不修改已批准叙事设计。

本报告和成果一起提交仓库 main，提交主题为 `Rebuild Yalu hydrography consistently across static and motion maps`。本报告所在提交即成果版本，具体提交哈希与远端推送验证见交付回复（避免在提交内部自引用其尚未产生的哈希）。完成后停止，等待 ChatGPT 独立审查。

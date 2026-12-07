# TASK_MAP_001 · 鸭绿江水系一致性与地图重建

状态：ChatGPT 已在 main 分支更新地图构建源代码；等待 Codex 本地重建、渲染和验收。  
优先级：高。  
范围：只修正地图数据分类、标注和第二轮地图/动态预览；不进入完整纪录片制作。

## 1. 任务目标

统一 SF02-A 静态地图、MC01/MC02/MC03 动态概念中的鸭绿江数据处理，并消除海域名称的无语境括注。保留原始 Natural Earth 几何，不手绘、不删除、不平滑、不补点。

## 2. 已核对的原始数据

Natural Earth Rivers + Lake Centerlines 5.0.0 中，name=Yalu 的原始几何为：

| featurecla | 线段点数 | 记录说明 |
|---|---:|---|
| River | 251 | 河流线段 |
| River | 31 | 同一 River 记录中的第二个独立线段 |
| Lake Centerline | 26 | 穿过湖泊的中心线段 |

三个线段通过来源端点连接。去除两处重复连接点后，拼接路径应为 306 个顶点。短线段不是应被删除的错误数据；Natural Earth 自己的说明也明确区分 River 与 Lake Centerline，湖泊中心线不应作为河流名称标签锚点。

原始几何审计结果见 creative/style-frames/round-02/MAP_DATA_AUDIT.md。该文件记录了原始featurecla、点数、共享端点和306点拼接结果。

## 3. 已提交的源代码修改

以下文件已由 ChatGPT 写入 GitHub main：
- scripts/round02_common.py：分开载入 RIVERS 与 LAKE_CENTERLINES；增加只按原始端点拼接的 stitch_paths。
- scripts/build_round02.py：静态地图将 River 绘为实线、Lake Centerline 绘为虚线；地图图例区分两者；地图主标注仅保留“日本海”；LOD 与构建清单记录几何分类和拼接顶点数。
- scripts/build_motion02.py：动态连续路径由全部 River 与 Lake Centerline 线段拼接；真实地图阶段区分两类线段。
- creative/style-frames/round-02/motion/motion.js：MC01、MC03 的真实地图阶段显示湖泊中心线虚线叠层。

Codex 不要重复发明另一套几何处理逻辑。先检查这些改动，再按下面步骤构建；若发现错误，记录原因并修正。

## 4. 必须完成的执行步骤

在项目根目录依次执行：

~~~bash
python -m compileall scripts
python scripts/build_round02.py
python scripts/build_motion02.py
python scripts/write_review02.py
python scripts/render_round02.py --static --motion
python scripts/check_round02.py
~~~

若环境中的 Python 命令是 python3，则统一使用 python3。

## 5. 验收标准

### 数据
- 运行时报告的 River feature parts 应为 [251, 31]（顺序可不同）。
- Lake Centerline feature parts 应为 [26]。
- stitch_paths 输出应为 306 个顶点。
- 拼接必须通过原始端点连接；不得用最近点吸附、插值、平滑或手工绘制来掩盖不连接的数据。
- 若数据版本或结构不匹配，停止并报告，不得静默丢弃任何线段。

### 静态地图
- SF02-A 全景、区域、局部以及 SF02-B 图册均重新生成。
- River 为蓝色实线，Lake Centerline 为蓝色虚线。
- 鸭绿江文字标签锚定在 River，不锚定 Lake Centerline。
- 图例清楚区分“河流”和“湖泊中心线”。
- 海域主标签只显示“日本海”，不得显示“（东海）”。
- 38°N 仍标注为历史分界参考，不得改成现代军事分界线。
- 查看 1920×1080 全尺寸与 480×270 缩略图，确认虚线不会被误看成断裂、错误河道或装饰线。

### 动态概念
- MC01、MC02、MC03 全部重新生成。
- 在真实地图阶段，湖泊中心线以虚线区别于河流实线。
- MC01 只有在地图真实显示时显示湖泊中心线叠层；抽象形态转译阶段不能残留地理线。
- MC03 的河流揭示必须使用完整拼接路径；不能只显示 251 点最长线段。
- MC02 的地图镜头同样应包含所有 River 线段与 Lake Centerline。
- 抽象线条仍明确是视觉转译，不表示河流、边界或军事路线发生变化。

### 工程
- 三个 MP4 均完整解码，规格仍为 1920×1080、30fps、240帧、8秒、无音轨。
- 确定性 seek 检查通过。
- offline review 页面资源无缺失。
- 第一轮 round-01-preservation 哈希全部不变。
- QUALITY_CHECK.json、LOD.json、build-manifest.json 更新。
- 不删除第一轮文件，不改动无关历史素材。

## 6. 交付物

完成后新增：

creative/style-frames/round-02/MAP_AUDIT_REPORT.md

报告至少包含：
1. 实际读取的 Natural Earth featurecla、线段点数、端点和拼接结果；
2. 重新生成的静态图和动态文件路径；
3. 全尺寸、缩略图、关键帧和最终 MP4 解码检查结果；
4. 第一轮文件保护检查结果；
5. 尚存的地图限制。

将修改和生成的文件提交 GitHub，提交信息建议：
“Rebuild Yalu hydrography consistently across static and motion maps”

## 7. 不在本任务范围内

- 不制作完整纪录片、正式旁白、配音、音乐或长片分镜；
- 不增加未经核实的 1950 年河道、道路、桥梁、山脊、部队位置或战场路线；
- 不改变 SF01-A、SF02-A、MC03 已获批准的视觉方向；
- 不把地图局部放大解释为获得了更高精度。

任务完成后停止，等待 ChatGPT 独立查看新输出。
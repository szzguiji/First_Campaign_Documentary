# 第二轮来源与许可增补

日期：2026-12-07。本轮沿用第一轮的合法本地素材，完整来源、许可、版本及原文件路径见 [第一轮素材来源](../round-01/ASSET_SOURCES.md) 与项目根目录 `assets/source-manifest.json`。没有新增图片素材、生成历史照片或虚构文件。

## 继续使用的输入

- Natural Earth Land 5.1.1、Rivers + Lake Centerlines 5.0.0，Public Domain。海岸、水系仍是现代概化参照，不等同1950年的原始地图或历史水文。
- U.S. Army / Harry S. Truman Library & Museum，照片67-7417，NAID 350288017，1950-08-12，馆方标注Public Domain。[馆方原记录](https://www.trumanlibrary.gov/photograph-records/67-7417)。第二轮保留原始明暗及全幅内容，没有额外压暗或生成修补。
- Noto Sans CJK SC Regular/Bold 2.004、Noto Serif CJK SC Regular 2.003，SIL OFL 1.1；许可和完整原字体仍在 `assets/fonts/`。SVG嵌入重新生成的字体子集，并逐字检查缺字。

## 新增核对：照片与第一次战役的时间关系

[国防部《抗美援朝第一仗》](https://www.mod.gov.cn/gfbw/gfjy_index/js_214151/4923276.html?big=fan)记述第一次战役期间1950-10-25的首次交战；结合馆方给出的照片日期1950-08-12，本轮明确标注照片“早于第一次战役”，不将其作为第一次战役现场。

[中国军网《第一阶段以运动战为主要作战形式》](https://www.81.cn/2020zt/2020-10/15/content_9919252.htm)对东西线结束日期有分别表述。此问题与手册已提示的研究边界一致，本轮不在画面中填入统一结束日，不把艺术优化扩展成完整战史审定。上述网页于2026-12-07在线核对，仅保存本增补中的链接和适用范围，未声称已保存网页副本。

## 动态线形与几何处理

2026-12-07 对原始 Natural Earth Rivers + Lake Centerlines 5.0.0 Shapefile 进行字段与几何审计。name=Yalu 包含：
- featurecla=River：一个记录，两个独立线段，分别为251与31个节点；
- featurecla=Lake Centerline：一个记录，26个节点。

三个线段的端点相接。按原始端点连接、去掉两处重复连接点后，形成306个节点的连续路径。它们不是三条互不相关的河流，也不能把26节点的Lake Centerline当成River标签对象。

地图制图规则：
- River 线段使用蓝色实线；
- Lake Centerline 使用蓝色虚线，不作为鸭绿江名称标签锚点；
- MC01、MC03等需要连续路径的抽象转译使用全部三个来源线段拼接，但在真实地图阶段仍用虚线叠层标明湖泊中心线；
- 拼接只在原始几何端点进行，不进行最近点吸附、平滑或手工补线。

Natural Earth对Lake Centerline的说明指出，这类线段表示穿过湖泊的河流部分，河名标签应只放在River特征上：[Natural Earth说明](https://www.naturalearthdata.com/forums/topic/river-tapers-via-stroke-weight-attribute/)。

## 海域名称说明

第二轮地图主标注统一为“日本海”，不再添加无语境的“（东海）”括注。韩国外交部主张使用“东海”或与“日本海”并列；日本外交部则主张仅使用“日本海”，并以IHO S-23为依据。两者是相关政府的官方立场，不应把争议写成已获各方一致解决。

- [韩国外交部：East Sea命名立场](https://www.mofa.go.kr/eng/wpge/m_5435/contents.do)
- [日本外交部：IHO与日本海名称说明](https://www.mofa.go.jp/policy/maritime/japan/iho.html)

地图采用单一主标签是版面清晰度决策；来源说明保留命名争议，不借地图设计表达主权立场。
## 项目内工具

新增Playwright 1.65.3、greenlet 3.5.6、imageio-ffmpeg 0.8.2，仅安装在项目 `.venv/`。Playwright使用本机已有Chrome，不下载或安装系统浏览器。编码实际使用包提供的FFmpeg，版本见 `QUALITY_CHECK.json`。依赖清单见 `scripts/requirements-round02.txt`；依赖包自身许可随包保留，生成的MP4不包含可执行工具代码。

所有源场景、图片、字体与地理数据在本地可用。没有运行时外网依赖，没有付费、注册账号或上传私人资料。

## TASK_MAP_001 重建补充

本次沿用上述来源，未新增地理数据或档案素材。MC01 的真实水系阶段直接绘制两段 River 实线与 Lake Centerline 虚线；MC03 用完整306点路径控制揭示遮罩，遮罩下仍分别绘制原始分类线段。此实现替代早期的底色遮盖叠层，避免淡入时实线透出，未改动原始几何或已批准的动态设计。名称锚点统一使用251点 River 中的原始顶点（126.13779296875003°E，41.057245184369116°N）。

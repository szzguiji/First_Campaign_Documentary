# 素材、地理与许可记录

核对日期：2026-12-07。仅记录本轮实际使用内容。网页中的其他战史叙述不视为已审定旁白。

## 1. 地理几何

| 素材 | 已下载版本与位置 | 来源 / 许可 | 本轮使用 |
|---|---|---|---|
| Natural Earth 1:10m Land | 5.1.1；`assets/geodata/ne_10m_land/`；原ZIP保留 | [官方物理数据](https://www.naturalearthdata.com/downloads/10m-physical-vectors/)，[官方使用条款](https://www.naturalearthdata.com/about/terms-of-use/)；Public Domain | 陆地多边形边缘形成海岸线，两版地图共用 |
| Natural Earth 1:10m Rivers + Lake Centerlines | 5.0.0；`assets/geodata/ne_10m_rivers_lake_centerlines/`；原ZIP保留 | 同上；Public Domain | 仅筛选 `name=Yalu` 的两条记录，26与282个节点 |

数据版本读取各包内 VERSION.txt，而非把整个Natural Earth项目笼统写成某一版本。官方页面与条款快照保留于 `assets/sources/natural-earth-physical.html` 和 `natural-earth-terms.html`。数据可修改、嵌入与传播；本项目仍在图内署名。

这套数据是现代概化基础地理，不能重建1950年的河道、岛屿、岸线或水库状态。鸭绿江按数据原样概化，源端与河口的端点不代表精确历史水文边界；未手补未知河段。没有加载现代行政区、国界、军事分界线或道路数据。大面积相同陆地颜色只编码陆地，不表示政治归属或部队控制。

## 2. 投影、点位与历史参照

两图共用WGS84 Lambert等角圆锥投影：中央经线127.5°E，纬度原点38°N，标准纬线33°N与45°N；绘图比例为0.00068像素/米。地图平移和裁切不同，未做非等比拉伸。北箭头按其所在位置的局部真北投影方向旋转。200km比例尺由38°N处WGS84测地线投影计算，不能当作各处绝对无误差的测量工具。

| 可见内容 | 核对依据 | 使用范围 |
|---|---|---|
| 平壤位置 | [澳大利亚退伍军人事务部 Anzac Portal 地图说明](https://anzacportal.dva.gov.au/wars-and-missions/korean-war/strategic-map)，Map features | 39°N、125°45′E，概化城市锚点 |
| 汉城位置 | 同一来源 | 37°34′N、126°58′E，概化城市锚点；不声称精确历史城界 |
| 汉城 / 首尔中文译名 | [首尔市政府中文译名说明](https://news.seoul.go.kr/culture/archives/527299)，[韩国外交部2005-10-24公告](https://www.mofa.go.kr/www/brd/m_4080/view.do?page=1&pitem=102026&seq=292439) | 图内1950语境使用“汉城”；对应今天的首尔，不把2005年的中文译名更新称作城市迁址 |
| 三八线 | Anzac Portal关于战前分界的说明；[美国国务院历史文献 FRUS 1952–1954, Korea, Part 2, Document 932](https://history.state.gov/historicaldocuments/frus1952-54v15p2/d932) | 计算纬度38°的投影曲线；注为历史分界参考。与1953年停战军事分界不同，亦不表示1950年秋战线 |
| 鸭绿江、黄海、日本海与周边位置 | Natural Earth水系名称及Anzac Portal Map features | 仅取基础地理关系；日本海下附“东海”名称，不把海域名称作为主权边界判断 |

Anzac Portal正文已通过检索工具完整查看；项目内下载其HTML两次超时，故未伪造网页快照，`assets/source-manifest.json`明确记录该限制。其战役阶段划分和具体行动日期不用于本轮设计，亦未拿来核验手册中全部战史。

## 3. 真实档案照片

SF01-B使用《Refugees in Korea》，U.S. Army，Harry S. Truman Library & Museum，档号 **67-7417**，NAID **350288017**，日期 **1950-08-12**。

- [馆方原始记录与权利说明](https://www.trumanlibrary.gov/photograph-records/67-7417)
- [NARA托管原图](https://catalog.archives.gov/medialz/presidential-libraries/truman/photographs/67/67-7417.jpg)
- [Wikimedia辅助交叉核对页](https://commons.wikimedia.org/wiki/File:Refugees_in_Korea.jpg)
- 原文件：`assets/archive/67-7417.jpg`，800×621。馆方页面快照：`assets/sources/truman-67-7417.html`。

馆方标注Public Domain，可自由使用。记录描述为收到撤离命令后沿道路南行的难民队列，关联地点为Pohang。画面文字采用较保守的“撤离中的朝鲜平民”，没有把具体村镇或战斗位置写进画面。它只服务1950年的战争背景，不能成为第一次战役现场证据。

处理：完整画幅按比例放大，SVG透明暗场叠加；无翻转、生成填充、人物替换或所谓AI修复。原始照片中的损痕和清晰度被保留。图内有作者、馆藏号、日期及适用范围说明。

## 4. 字体

| 原字体 | 读取到的版本 | 使用 | 许可 |
|---|---|---|---|
| Noto Sans CJK SC Regular | 2.004 | 说明、地图、数字与拉丁字母 | SIL OFL 1.1 |
| Noto Sans CJK SC Bold | 2.004 | 现代主义片头与地图标题 | SIL OFL 1.1 |
| Noto Serif CJK SC Regular | 2.003 | 档案片头、图册与部分地理标题 | SIL OFL 1.1 |

[官方字体仓库](https://github.com/notofonts/noto-cjk)，[Sans许可](https://github.com/notofonts/noto-cjk/blob/main/Sans/LICENSE)，[Serif许可](https://github.com/notofonts/noto-cjk/blob/main/Serif/LICENSE)。原字体与两个完整许可文本均在 `assets/fonts/`。SVG嵌入子集更名为Frame Sans / Frame Bold / Frame Serif；字体允许嵌入与修改，字体本身仍受OFL约束。生成脚本逐字校验cmap，没有用随机系统字体代替缺字。

## 5. 项目原创与未使用素材

构图、文字编排、线条隐喻、纸色承托、图框与透明遮罩为本轮原创设计。没有引用历史人物原话；没有生成假档案或“艺术重建”照片。没有付费素材、账号注册、系统级软件安装或私有文件上传。

目前没有首次战役现场的专门档案照片，也没有1950年水文或地形高程数据。它们不是本轮四张基础风格帧的必需素材；需要相应镜头时再开展专门核验。

## 6. 可追溯文件

`assets/source-manifest.json`记录每项已下载资产的原URL、访问日期、字节数及SHA-256。地图ZIP内包含原README、版本与许可说明。额外历史名称来源仅作在线核对，未下载整站；相关URL与适用范围已在本文件保留。后续内容如与已核验史实冲突，应修正内容，不以本轮设计作为史实依据。

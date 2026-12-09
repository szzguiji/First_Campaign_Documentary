# PROJECT_STATUS.md
# 《第一次碰撞：云山》项目状态与协作记录

> 项目类型：16:9 电影化历史纪录片（人物体验与历史解释双线融合）  
> 主题事件：1950年云山战斗  
> 目标交付：1920×1080、30fps、独立播放 MP4；当前新主题以约13分钟为弹性预算，以正式旁白和分镜为准  
> 当前状态：用户已选择新片《第一次碰撞：云山》，创作方向为历史纪录片与人物体验双线融合、电影化沉浸克制。新导演方案 V1.0 已创建并提交审阅；暂不启动完整旁白，先进行人物材料与档案素材可行性审查。旧《1950：不对称的战争》V1.7及旁白V1.8均保留为历史项目文件。

## 1. 项目目标

制作一部具有独立视觉语言和历史解释能力的现代设计型 MG 历史纪录片，而不是交互网页、PPT 或网页录屏。

**当前叙事命题：** 一个普通志愿军战士进入陌生战场，并在云山迎来与美军的一次重要大规模正面碰撞。人物体验线带领观众进入历史，历史解释线补足人物无法知道的全局。旧《1950：不对称的战争》为历史方案，保留但不再作为当前新片主标题。

以历史转折为主线，以当时各方对局势的预期、误判与实际发展之间的反差组织故事；以地图解释地理关系，以可追溯的历史档案建立真实感。

创作原则：
- 历史准确性、地理真实性和素材授权优先于视觉效果。
- 画面应帮助观众理解历史关系，而不是重复显示旁白。
- 允许主动提出更好的创意表达，但不牺牲史实。
- 最终交付是独立播放的视频文件（MP4）。

## 2. 项目基础与决策文件

| 文件 | 作用 | 状态 |
|---|---|---|
| AGENTS.md | 项目使命、协作方式、真实性与工程边界 | 已更新为当前阶段 |
| ART_DIRECTION_V1.0.md | 第一轮创意基线 | 保留为历史基线 |
| ART_DIRECTION_V1.1.md | 当前视觉执行基线 | 已获用户批准 |
| PROJECT_STATUS.md | 实际进度与下一步 | 持续更新 |
| TASK_MAP_001.md | 鸭绿江水系一致性与地图重建任务 | 已完成并通过独立验收 |

## 3. 已完成工作

### 第一轮与第二轮视觉探索

- 第一轮四张静态风格帧已完成。
- 第二轮四张静态优化、三级地图、三个动态概念已完成。
- ChatGPT 已独立查看拼版、全尺寸静帧、缩略图、地图层级、动态解码帧、源代码和来源记录。
- 第二轮通过当前艺术探索阶段审查。

### 已批准的视觉方向 V1.1

**主片头：SF01-A。主地图：SF02-A。主片头动态：MC03。**

辅助语言：
- SF01-B：真实档案与人物叙事；
- SF02-B：图册式资料解释；
- MC01：解释性转场；
- MC02：选择性地图揭示。

完整规则见 ART_DIRECTION_V1.1.md。

## 4. 当前地图工作

### 原始数据审计结果

Natural Earth Rivers + Lake Centerlines 5.0.0 中，name=Yalu 包含：
- featurecla=River：两个独立线段，分别为251与31个节点；
- featurecla=Lake Centerline：一个线段，26个节点。

三段通过原始端点相接。去除两处重复连接点后，连续路径为306个顶点。此前动态代码只取最长的251点线段，造成动态地图遗漏。

### TASK_MAP_001 重建与独立验收

Codex 已在 2026-12-07 完成重建、渲染、质量检查与交付，成果提交：b9175caeadfaf939796c5fb4330156fde1aadcf1。

- 交付报告：creative/style-frames/round-02/MAP_AUDIT_REPORT.md
- 独立验收：creative/style-frames/round-02/CHATGPT_INDEPENDENT_MAP_REVIEW.md
- 结论：TASK_MAP_001 通过；River/Lake Centerline分类、306点几何、静态地图、动态概念和工程证据均符合任务要求。
- 非阻断限制：短Lake Centerline在480×270全景缩略图中辨识度有限；全尺寸1080p可辨，正式镜头需要时用局部镜头或停留解释，不为缩略图改变真实几何。
- 第一轮28个受保护文件哈希未变化。

### 已提交的源代码修改

ChatGPT 已更新 GitHub main 分支中的：
- scripts/round02_common.py
- scripts/build_round02.py
- scripts/build_motion02.py
- creative/style-frames/round-02/motion/motion.js
- creative/style-frames/round-02/ASSET_SOURCES.md
- creative/style-frames/round-02/map-system/MAP_SYSTEM.md
- creative/style-frames/round-02/MOTION_CONCEPTS.md
- scripts/write_review02.py

当前制图规则：
- River 使用蓝色实线；
- Lake Centerline 使用蓝色虚线；
- 鸭绿江名称标签只锚定River；
- 动态连续路径使用三段来源几何端点拼接，真实地图阶段仍区分虚线中心线；
- 地图主标注只显示“日本海”；韩国与日本政府的命名立场在来源说明中记录。

**地图重建与独立验收已完成。** 本轮生成的PNG、MP4、GIF、关键帧、质量检查、地图审计报告和独立审查记录均已提交。原始几何审计记录：creative/style-frames/round-02/MAP_DATA_AUDIT.md。任务定义：TASK_MAP_001.md。

## 5. 第一次战役历史研究

已建立并保留版本：
- research/first-campaign/RESEARCH_BRIEF_V0.1.md（首轮基线）
- research/first-campaign/RESEARCH_BRIEF_V0.2.md（历史基线）
- research/first-campaign/RESEARCH_BRIEF_V0.3.5.md（第三轮综合研究稿）
- research/first-campaign/SOURCE_REGISTER.md（已更新至V0.3.5）
- research/first-campaign/CHRONOLOGY_DRAFT.md（首轮基线）
- research/first-campaign/CHRONOLOGY_DRAFT_V0.2.md（历史基线）
- research/first-campaign/CHRONOLOGY_DRAFT_V0.3.5.md（跨国时间线）
- research/first-campaign/NARRATIVE_STRUCTURE_V0.1.md（历史基线）
- research/first-campaign/NARRATIVE_STRUCTURE_V0.2.md（第三轮修订结构）
- research/first-campaign/NARRATION_V1.0.md（第一版旁白，保留为历史版本）
- research/first-campaign/NARRATION_V1.1.md（创作重写稿，保留为历史版本）
- research/first-campaign/NARRATION_V1.2.md（历史版本）
- research/first-campaign/NARRATION_V1.3.md（历史版本）
- research/first-campaign/NARRATION_V1.5.md（基于Claude V1.4的收敛修订稿）
- research/first-campaign/NARRATION_V1.6.md（历史版本；叙事与史实修订稿）
- research/first-campaign/NARRATION_V1.7.md（历史版本：以“信号”作为主线，压缩番号；保留）
- research/first-campaign/NARRATION_V1.8.md（在V1.7基础上恢复必要的军、师、团番号；云山保留关键营级信息；作为当前旁白基线保留）
- research/first-campaign/NARRATIVE_DESIGN_V1.9.md（旧主题电影化叙事设计，保留）
- research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.1.md（新主题导演方案：七段结构，8:50，440秒旁白/90秒无旁白，双主体、六高光、情绪落点与核验闸门；等待用户审阅）
- research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.2.md（融合修订版：四幕七段、时间预期母题、志愿军主视点与指挥决策线、云山高潮、东线非同步对照、胜利后的现实落点、史实边界和H01一分钟样片概念；等待用户审阅）
- research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.3.md（吸收V1.2评审意见：10秒冷开场、日期标尺、10月21日部署调整、云山11月1日观察哨、东西线日期跨度图、冬季宿营扩展、干粮袋回扣、11月9日文件对照；等待用户审阅）
- research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.3_FACT_GATES.md（V1.3配套史实核验、素材权利与制作闸门；未解决事项继续保留待核状态）
- research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.4.md（吸收V1.3第二轮评审：冷开场延迟揭晓、圣诞节归属标记、战役日期底轴、云山三步信息链与真静音、冬季宿营方案剖面图、梁兴初前置、章级口播字符量目标；等待用户审阅）
- research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.4_FACT_GATES.md（V1.4配套史实核验、来源层级、关键原文回查、素材权利与制作闸门；未解决事项继续保留待核状态）
- research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.7.md（吸收V1.6独立审稿：重排开场、结尾17秒归期回收、云山志愿军视点与人物线、H04素材开拍闸门、东京电报证据限定）
- research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.7_FACT_GATES.md（V1.7事实核验与制作闸门；含FRUS C 68572核验及云山材料分源）
- research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.7_REVIEW_RESPONSE.md（V1.6独立审稿意见逐条处理记录）
- research/first-campaign/ASYMMETRY_FACT_CHECK_V1.0.md（第一轮26项史实与馆藏核验；20项限定可用、3项降精度、3项暂不采用）
- research/first-campaign/NARRATION_ASYMMETRY_V1.0.md（新主题初稿，保留）
- research/first-campaign/NARRATION_ASYMMETRY_V1.1.md（人物与战斗叙事强化稿；新增冯树凭口述材料，恢复云山人员结局，待审）
- research/first-campaign/NARRATION_ASYMMETRY_V1.2.md（指挥责任与战争压力版；补入出兵准备、指挥层调整、战后汽车供应及第38军总结；暂按11分钟设计）
- research/first-campaign/NARRATION_ASYMMETRY_V1.2_REVIEW.md（新主题V1.2独立创作审稿；指挥者真实选择、云山双主体、后勤回环与节奏优化）
- research/first-campaign/NARRATION_ASYMMETRY_V1.3.md（决策与责任版，沈阳会议空援问题与11月8日汽车电报首尾呼应；第38军提前铺垫，云山2:40；待复审）
- research/first-campaign/NARRATION_ASYMMETRY_V1.5.md（融合V1.3与Claude V1.4；补充十天准备与空援预计、云山炮兵和亲历者资料、11月9日回电及苏联空军参战限定；13:00弹性预算，待审）
- research/first-campaign/NARRATION_ASYMMETRY_V1.7.md（基于Claude V1.6及四项核验；主题立题、伤亡统计范围、空援限定、11月9日跨方文件、云山日期与番号精修；待复审）
- research/first-campaign/AUDIOVISUAL_REVIEW_ASYMMETRY_V1.7.md（纸面视听审查、七章预演、章级时间审计、60秒样片候选及验收边界；非实际渲染审查）
- research/first-campaign/NARRATION_ASYMMETRY_V1.8.md（录音前校正稿；13:20候选预算；保留V1.7）
- research/first-campaign/NARRATION_ASYMMETRY_V1.8_FACT_REVIEW.md（29组事实逐项登记、复查与证据边界；不等于全部原件取得）
- research/first-campaign/NARRATION_ASYMMETRY_V1.8_READTHROUGH.md（纯口播、数字读法、章级估时与实测空栏；未录音）
- research/first-campaign/NARRATION_V1.2_REVIEW.md（ChatGPT独立审稿报告，含创作评价、重点史实复核与修改优先级）
- research/first-campaign/UNIT_AND_FRONT_CROSSWALK_V0.3.5.md（部队与战线对照表）
- research/first-campaign/FACT_CHECK_MATRIX_V0.1.md（首轮基线）
- research/first-campaign/FACT_CHECK_MATRIX_V0.2.md（历史基线）
- research/first-campaign/FACT_CHECK_MATRIX_V0.3.5.md（第三轮事实核验矩阵）
- research/first-campaign/DECISION_PROCESS_NOTE_V0.1.md（首轮基线）
- research/first-campaign/DECISION_PROCESS_NOTE_V0.2.md
- research/first-campaign/FIRST_CONTACT_DISPUTE_NOTE_V0.1.md
- research/first-campaign/KOREAN_ARCHIVAL_MAP_NOTE_V0.1.md

当前研究重点与V0.3.5新增结论：
1. 中方第一次战役、韩国国家记录院第一次攻势与美军官方阶段划分仍需并列说明；
2. 第42军第124师、第126师、第125师的任务已拆分：第42军主力（欠第125师）在东线，第125师战役期间配属第38军参加西线；
3. 已明确区分美海军陆战队第7团与美陆军第7步兵师，避免将苏洞和赴战水库方向的战斗混为一谈；
4. 西线主力退至清川江以南，但英联邦第27旅和美军第19步兵团仍在江北桥头阵地，11月4日至6日继续作战；
5. 补入澳大利亚第3营在博川的战斗，作为英联邦部队视角；
6. 黄草岭11月6日为撤出命令日期，11月7日为实际撤出日期；
7. 补入彭德怀11月4日电报、毛泽东11月5日回电，但当前依据官方大事记引文，原始电报仍待获取；
8. 中方“歼敌1.5万余人”只作为中方统计口径；未核实“15,990”，不使用；
9. 韩国《韩国战争史》第4卷覆盖1950-09-15至11-30，是应优先获取的卷册；
10. 仍待获取2025年韩国军史论文全文、韩国《韩国战争史》第4卷全文，并核对第31步兵团与第126师接触的11月6日/8日日期冲突。

当前研究文件是初步基线，不是正式历史脚本。2025年韩国军史论文目前只读到KCI中英文摘要和书目记录，全文待获取；韩国国防部军史档案中的CIA Daily Korean Summary目前只有目录元数据，原件未取得。未完整阅读的学术著作仍标明“书目核对”。

## 6. 当前阶段工作表

| 工作项 | 状态 | 说明 |
|---|---|---|
| 视觉方向 V1.1 | 已批准 | 用户已确认 SF01-A + SF02-A + MC03 |
| 第二轮艺术审查 | 已完成 | 见 round-02/CHATGPT_INDEPENDENT_REVIEW.md |
| 鸭绿江数据审计 | 已完成初步核验 | 原始Shapefile字段、点数与端点已检查 |
| 地图源代码修正 | 已完成 | 已提交并用于重建 |
| 静态地图重新渲染 | 已完成 | 六张全尺寸图及缩略图已生成 |
| 动态概念重新渲染 | 已完成 | MC01、MC02、MC03均重新生成 |
| 地图独立验收 | 已通过 | 见 MAP_AUDIT_REPORT.md 与 CHATGPT_INDEPENDENT_MAP_REVIEW.md |
| 第一次战役史料研究 | V0.3.5综合研究稿已完成，等待用户审阅 | 新增东西线任务、部队对照、清川江桥头阵地、博川、彭德怀/毛泽东电报及分期核验；仍非最终史实定稿 |
| 导演方案 V1.3 | 已创建，等待用户审阅 | 吸收V1.2评审意见，创作方案与史实核验附件分开 |
| V1.3史实核验附件 | 已创建，等待用户审阅 | 保留日期、单位、统计、档案来源和素材权利边界；未核事项不自动升级 |
| 导演方案 V1.4 | 已保留为历史版本 | 已由V1.5承接并进一步修订，不覆盖旧文件 |
| V1.4史实核验附件 | 已保留为历史版本 | 其来源层级和核验任务由V1.5附件继续承接并扩展 |
| 导演方案 V1.5 | 已保留为历史版本 | 由V1.6、V1.7承接，不覆盖 |
| V1.7独立导演审稿 | 已完成，建议有条件退回修改 | 见 DIRECTOR_PLAN_ASYMMETRY_V1.7_INDEPENDENT_REVIEW.md；主要问题为开场时间回溯、云山视点/日期顺序、结尾归期逻辑与样片代表性 |
| V1.5史实核验附件 | 已保留为历史版本 | 相关证据边界由V1.7附件继续承接 |
| V1.5评审处理记录 | 已保留为历史版本 | 不覆盖 |
| 素材来源与权利登记 | 已创建 | 新建assets/ASSET_RIGHTS_REGISTER.md；云山骡马炮兵影像来源和权利仍待核验 |
| 韩国官方史料与原始档案 | 已找到首批来源，继续补充 | 韩国国家记录院第一次攻势页面、1950年第6师作战图、2025年军史研究论文摘要；论文全文与部分档案原件仍待获取 |
| 事实核验与正式时间线 | V0.3.5阶段性完成 | 已修正关键部队混淆与清川江桥头阵地表述；首次接触、6/8日日期冲突、战果统计仍待核 |
| 正式旁白稿 | V1.8临时试读基线 | 2305字候选读法，13:20预算；逐项事实审查有条件通过，真实试读未完成 |
| 配音与配乐 | 未开始 | 不提前制作正式音轨 |
| 动态分镜 | 未开始 | 以正式旁白为依据 |
| 95秒开场样片 | 未开始 | 按正片0:00—1:35真实节奏验证0:45揭晓与10月13日决策停留 |
| 完整纪录片MP4 | 未开始 | 最终交付 |

## 7. 下一步工作顺序

### 当前阶段：V1.7独立审稿完成，V1.7.1结构修订待执行

1. 用户审阅 DIRECTOR_PLAN_ASYMMETRY_V1.7_INDEPENDENT_REVIEW.md；当前结论为“有条件退回修改”，不是对V1.7的最终批准。
2. 基于审稿报告创建新的 DIRECTOR_PLAN_ASYMMETRY_V1.7.1.md，保留V1.7原文件；重点修正第一章背景回溯、云山时间顺序与志愿军视点、结尾三份文件的关系句和归期时间视觉、H04样片范围。
3. V1.7.1完成后，对云山日期顺序、11月9日东京电报措辞、结尾旁白与素材来源做简短事实边界复核。
4. 用户确认V1.7.1后，才依据新时间表重排 NARRATION_ASYMMETRY_V1.8，形成 NARRATION_ASYMMETRY_V1.9；不得把V1.8旧章级时间码直接套入新方案。
5. 对V1.9独立进行逐句史实审查，重点核对10月9—13日决策、三八线警告与CIA评估、第116师观察所与冯树凭回忆、11月4—5日电报、11月9日三地材料、11月24—25日衔接及冬季宿营方案。
6. 完成自然普通话人声试读，按实际录音重算章节时长；不得以字数估算冒充试听结果。
7. H01按新开场时间表制作；H04只验证一段连续的志愿军主视点微叙事，并且必须先通过真实素材闸门。
8. 关键史实与素材授权通过后，再进入完整动态分镜、正式配音、全片动画与MP4渲染。

### 继续保留的研究收尾事项

- 获取《中国人民解放军历史资料丛书〈抗美援朝战争·文献〉》相关原文，核对十天准备期限、两个月空军预计、10月13日决策及11月4—5日电报。
- 获取韩国《韩国战争史》第4卷全文并逐页核对。
- 获取2025年韩国军史论文全文；不得用摘要代替全文结论。
- 继续核查第31步兵团与第126师接触的11月6日/8日日期冲突。
- 尽可能取得彭德怀11月4日电报、毛泽东11月5日回电原件或权威影印件。
- 获取云山中方原始作战命令、作战日志和部队日记，解决16:40/19:30等时间口径及两条观察哨记录之间的关系；在此之前主片不写具体小时。
- 核对文击回忆原始采访材料、观察日志和冯树凭采访原始材料及可用范围。
- 为骡马牵引火炮、山地道路、炮兵支援寻找真实且可授权的照片/影像；如无合格素材，只用图标式抽象示意。
- 核对HOBJ1833、卡帕恩等档案照片的原图、馆藏说明、裁切和使用权。
- 保持中、美、韩统计口径分离；无法统一时不在旁白中使用数字。

不得跳过实际审查，也不得因制作进度而把未核实内容写成确定史实。

## 8. ChatGPT、Codex与用户的分工

| 角色 | 主要职责 |
|---|---|
| ChatGPT | 创意总监、艺术指导、历史研究顾问、独立审片与质量审查 |
| Codex | 技术导演、视觉设计执行、动画开发、工程管理、渲染与版本交付 |
| 用户 | 项目最终决策者；确认重要创意方向、授权和阶段验收 |

ChatGPT不默认接受Codex自评，应检查实际输出。Codex应交付可查看的真实作品，不只提供计划或代码清单。用户已批准的ART_DIRECTION_V1.1仍为视觉基线；旧V1.8旁白与V1.9设计保留；新主题导演方案V1.7及配套事实核验闸门、评审处理记录已提交，等待用户审阅。

## 9. 状态更新记录

| 阶段 | 更新 |
|---|---|
| 项目启动 | 建立独立视频项目；确定最终产品为MP4动画纪录片 |
| 第一轮 | 四张静态风格帧完成并通过初步审查 |
| 第二轮 | 四张静态优化、三级地图、三个动态概念完成 |
| 独立审查 | 第二轮通过当前艺术探索阶段 |
| 视觉决策 | 用户批准ART_DIRECTION_V1.1.md |
| 地图审计 | 发现Yalu River与Lake Centerline三段连接；动态旧代码遗漏两段 |
| 地图源代码 | 已完成静态与动态重建，并通过ChatGPT独立验收；见提交b9175ca |
| 地图独立验收 | TASK_MAP_001通过；480px缩略图短虚线辨识度有限，作为非阻断限制记录 |
| 电影化叙事设计 | NARRATIVE_DESIGN_V1.9保留；未创作旧主题V1.9旁白 |
| 新主题导演方案 | 2026-12-09提交DIRECTOR_PLAN_ASYMMETRY_V1.1.md，待审阅 |
| 新主题导演方案V1.3 | 2026-12-09提交DIRECTOR_PLAN_ASYMMETRY_V1.3.md及FACT_GATES附件，待审阅 | 吸收V1.2评审：冷开场、日期标尺、10月21日决策线、云山观察哨、双线日期跨度、冬季宿营与干粮袋回扣 |
| 历史研究 | 已提交V0.3.5综合研究稿、跨国时间线、事实矩阵、部队对照表与NARRATIVE_STRUCTURE_V0.2；仍有少数原始档案待获取 |

## 10. 当前状态一句话摘要

**导演方案 V1.7 与配套事实核验闸门、评审处理记录已创建，等待用户审阅；V1.8仍为临时旁白基线，尚未完成V1.9重排、关键原始文献回查、自然人声试读、素材授权终审、95秒样片或正式分镜。**

## 11. 2026-12-09 导演方案 V1.5 更新

- 新建 research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.5.md，保留V1.1—V1.4。
- 新建 research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.5_FACT_GATES.md 与 DIRECTOR_PLAN_ASYMMETRY_V1.5_REVIEW_RESPONSE.md。
- 新建 assets/ASSET_RIGHTS_REGISTER.md，明确云山骡马炮兵、山地道路、卡帕恩照片、难民照片等素材的来源和权利核验要求。
- 云山补回第39军攻占云山的结果字幕和“云山被攻占，彭德怀还要看全局”转折；不把11月2日攻占云山说成整个战斗当天全部结束。
- 将文击回忆中的炮兵观察所与中方战史记载的第116师观察所分开；使用“对面部队”，不擅自指认具体单位。
- 中国国防报材料记录16:40发起全面进攻，中国军网页面采用19:30总攻时间口径。原始作战日志未取得前，主片只用11月1日日期级表述，不写小时。
- 日期底轴移至第六章开头，增加10月27日第42军主力到达东线节点；第五章原时间线位置改为从部队符号转向普通人的过渡。
- 冬季宿营改为三个图标式概念符号，主画面短标签“报告中的方案”，不画剖面、尺寸和结构细节。
- 11月9日北京、华盛顿文件依次单独出现，不并置；梁兴初姓名仍只在第三章出现一次，结尾以第38军单位标记回扣。
- 三处真静音分别约2秒、4秒、6秒；95秒开场样片按正片0:00—1:35节奏制作。
- 分章非口播比例目标：01 20%、02 30%、03 25%、04 30%、05 25%、06 30%、07 25%；全片旁白起稿约2040—2137字，最终以自然人声试读为准。
- 下一步：用户审阅V1.5；确认后重排NARRATION_ASYMMETRY_V1.8形成V1.9，再做史实审查、叙事审稿、自然人声试读和95秒样片。用户确认前不启动旁白V1.9和动画制作。


## 12. 2026-12-09 导演方案 V1.7 更新

- 新建 research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.7.md；V1.1—V1.6全部保留。
- 新建 research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.7_FACT_GATES.md，记录10月决策顺序、云山材料分源、11月9日三份文件及素材开拍闸门。
- 新建 research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.7_REVIEW_RESPONSE.md，逐条记录V1.6独立审稿意见的吸收、调整和待核事项。
- 第一章改为10月9日沈阳会议→10月12日前后苏方空军支援预计→原定出兵命令暂缓→必要背景与10月13日维持出兵方针；“两个月”约0:45揭晓，三八线警告细节放回第二章。
- 云山改为5:45—6:05炮兵支援、6:05—6:25第116师观察所战史记载、6:25—6:45进攻与冯树凭对本部队战斗/炮兵支援的回忆；文击回忆移出主旁白。
- 结尾重新分配：北京15秒、华盛顿20秒、东京15秒、第38军总结10秒、11月24—25日12秒、圣诞节标记回收17秒、片尾静音6秒。
- 新增H04开拍前真实素材闸门：至少确认一项来源与使用权清楚的人物/档案/实物/历史影像，否则不拍空样片。
- 外部核对FRUS d792 / C 68572：东京时间1950年11月9日15:19；麦克阿瑟个人判断空中力量能阻止鸭绿江方向增援，并计划约11月15日发动攻势。该电报不等于再次承诺圣诞节前结束战争。华盛顿收件时间未注明，FRUS编者仅按时差推测。
- 当前阶段仍是V1.7导演方案审阅；用户确认前不启动V1.9旁白重排、正式配音、完整动态分镜或全片动画。


## 13. 2026-12-09 V1.7独立导演审稿

- 新建 research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.7_INDEPENDENT_REVIEW.md，完成对V1.7主方案、事实核验闸门、V1.6审稿报告、V1.8旁白和试读工作包的独立纸面审查。
- 审稿结论为“有条件退回修改”。肯定V1.7对开场揭晓顺序、云山材料分源、FRUS C 68572限定和H04素材闸门的修正。
- P0问题：第一章在10月12日之后插入六月/九月背景，未明确标示回溯；云山先出现11月4日返回人数、后揭晓11月2日攻占云山，日期顺序倒置；云山后半段75秒（约44%）转向美军三个营和卡帕恩材料，志愿军主视点不够稳定；三份11月9日材料尚缺明确的叙事归纳句；结尾“11月25日停住”与“归期没有到来”的时间视觉需统一。
- P1问题：三个时间锚点尚未成为贯穿中段的叙事骨架；干粮袋“三阶段”回环的实际画面未落实；第六章标题可从“胜利之后的电报”调整为更准确的“初战之后的难题”；H04应验证一段连续微叙事，而不是50秒压缩全章。
- V1.7新时间预算与V1.8旧章节时间码存在分配差异，V1.9必须以V1.7.1确认后的新时间表为准。
- 未修改V1.7、V1.8；未启动V1.7.1、V1.9、正式配音或动态分镜。下一步先完成V1.7.1结构修订并交用户审阅。


## 14. 2026-12-09 新片《第一次碰撞：云山》导演方案 V1.0

- 用户确认创作方向：C，历史纪录片与人物体验双线融合；整体气质为电影化、沉浸、克制。
- 新建 research/first-campaign/DIRECTOR_PLAN_FIRST_COLLISION_UNSAN_HYBRID_V1.0.md（397行），作为新片名和新叙事定位下的导演方案初稿。
- 作品建议时长约15分钟（14—16分钟弹性区间）；云山是唯一完整展开的主要战斗，第一次战役仅提供必要背景。
- 叙事采用人物体验线＋历史解释线。人物暂定为不具名综合性人物，拟以第116师普通战士为组织背景，但必须先核实；证据不足则降级为不特指的匿名普通士兵体验视角。
- 第一人称只能作为明确标注的综合性叙事重构，不得伪装成真实口述；不得编造姓名、籍贯、家庭、对白、具体战斗行动、伤亡和战后命运。
- 方案包括六段叙事结构、双线切换规则、视听系统、事实分级、素材授权闸门、电影参考、两段样片验证和通过标准。
- 下一步不是写完整旁白，而是进行人物材料与档案素材可行性审查；之后制作约90秒序幕样片和约120秒云山核心样片。
- 旧《1950：不对称的战争》V1.7、V1.8旁白和审稿文件保留，不覆盖；新方案需独立评审与确认。

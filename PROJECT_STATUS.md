# PROJECT_STATUS.md
# 《1950：战争并未结束》项目状态与协作记录

> 项目类型：16:9 历史科普 MG 动画纪录片  
> 副标题：抗美援朝第一次战役  
> 目标交付：1920×1080、30fps、独立播放 MP4；暂定8–9分钟，以正式旁白和分镜为准  
> 当前状态：视觉方向 V1.1 已获用户批准；TASK_MAP_001 已通过独立验收；历史研究 V0.3.5 已提交；旁白 V1.0—V1.8均保留；V1.9电影化叙事设计方案已提交，等待用户审阅；尚未创作V1.9旁白，暂不进入正式配音。

## 1. 项目目标

制作一部具有独立视觉语言和历史解释能力的现代设计型 MG 历史纪录片，而不是交互网页、PPT 或网页录屏。

**核心叙事命题：** 为什么一场在1950年秋被部分联合国军指挥层和官兵认为可能很快结束的战争，进入了新的阶段？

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
- research/first-campaign/NARRATIVE_DESIGN_V1.9.md（电影化叙事设计方案：冷开场、三次转折、云山高潮、东西线对照、战后沉静与结尾回环；等待用户审阅）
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
| 韩国官方史料与原始档案 | 已找到首批来源，继续补充 | 韩国国家记录院第一次攻势页面、1950年第6师作战图、2025年军史研究论文摘要；论文全文与部分档案原件仍待获取 |
| 事实核验与正式时间线 | V0.3.5阶段性完成 | 已修正关键部队混淆与清川江桥头阵地表述；首次接触、6/8日日期冲突、战果统计仍待核 |
| 正式旁白稿 | V1.8保留为当前旁白基线；V1.9结构方案待审阅 | V1.0—V1.8均保留。V1.9不做逐句润色，而按冷开场—警告与预期—北进—两水洞/楚山—云山高潮—东线对照—战争代价—结尾回环重组；约8分50秒设计，尚未开始正式旁白写作 |
| 配音与配乐 | 未开始 | 不提前制作正式音轨 |
| 动态分镜 | 未开始 | 以正式旁白为依据 |
| 30–60秒样片 | 未开始 | 地图、史料和叙事审查后制作 |
| 完整纪录片MP4 | 未开始 | 最终交付 |

## 7. 下一步工作顺序

### 当前最优先：用户审阅《NARRATIVE_DESIGN_V1.9.md》
地图重建任务TASK_MAP_001已通过独立验收。历史研究V0.3.5、叙事结构V0.2和V1.2独立审稿报告均已提交。V1.8保留必要的军、师、团番号，作为当前旁白事实基线。用户指出V1.8整体偏理性梳理、情绪张力不足，因此已建立NARRATIVE_DESIGN_V1.9.md：采用云山三个营命运分岔的冷开场；回溯外交警告、CIA评估与威克岛预期；经10月24日北进命令（待核）进入两水洞/楚山和云山；把云山三个营、救援未能打通作为全片高潮；东线作为有日期约束的对照；再以清川江桥头阵地、难民档案与后勤困难沉静收束；最后以11月9日文件和11月24—25日新攻势形成回环。当前请用户审阅电影化叙事方案，不是审阅新旁白。方案通过后先完成P0史实核验，再创作V1.9旁白。V1.0—V1.8全部保留。

### 研究收尾事项
1. 获取并逐页研读2025年韩国军史论文全文，核对脚注和参考文献。
2. 获取韩国国防部《韩国战争史》第4卷（1950-09-15至11-30），不以第5卷替代。
3. 核对第31步兵团与第126师接触的11月6日/8日日期冲突。
4. 尽可能取得彭德怀11月4日电报、毛泽东11月5日回电原件或权威影印件。
5. 保持中、美、韩战果统计口径分离；无法统一时不在旁白中使用数字。
6. 用户审阅NARRATIVE_DESIGN_V1.9.md；通过后核验10月24日命令及云山三个营时间线等P0事项，再创作V1.9旁白。

### 后续
1. 旁白音色测试；
2. 原创或授权明确的配乐与声音设计；
3. 根据正式旁白制作动态分镜；
4. 制作30–60秒样片并独立审查；
5. 扩展完整视频工程，渲染并验收MP4。

不得跳过实际审查，也不得因时间表而把未核实内容写成确定史实。

## 8. ChatGPT、Codex与用户的分工

| 角色 | 主要职责 |
|---|---|
| ChatGPT | 创意总监、艺术指导、历史研究顾问、独立审片与质量审查 |
| Codex | 技术导演、视觉设计执行、动画开发、工程管理、渲染与版本交付 |
| 用户 | 项目最终决策者；确认重要创意方向、授权和阶段验收 |

ChatGPT不默认接受Codex自评，应检查实际输出。Codex应交付可查看的真实作品，不只提供计划或代码清单。用户已批准的ART_DIRECTION_V1.1是当前视觉基线；V1.8保留为旁白基线；V1.9电影化叙事设计方案已提交，等待用户审阅。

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
| 电影化叙事设计 | NARRATIVE_DESIGN_V1.9已提交，等待用户审阅；尚未创作V1.9旁白 |
| 历史研究 | 已提交V0.3.5综合研究稿、跨国时间线、事实矩阵、部队对照表与NARRATIVE_STRUCTURE_V0.2；仍有少数原始档案待获取 |

## 10. 当前状态一句话摘要

**视觉方向V1.1已获用户批准；TASK_MAP_001已通过独立验收；第一次战役历史研究已整合至V0.3.5；V1.8保留为旁白基线；V1.9电影化叙事设计方案已提交，等待用户审阅；P0史实核验、V1.9旁白、逐句终审和完整试读尚未完成，暂不进入正式配音。**
# PROJECT_STATUS.md
# 《1950：战争并未结束》项目状态与协作记录

> 项目类型：16:9 历史科普 MG 动画纪录片  
> 副标题：抗美援朝第一次战役  
> 目标交付：1920×1080、30fps、独立播放 MP4；当前新主题以约13分钟为弹性预算，以正式旁白和分镜为准  
> 当前状态：《1950：不对称的战争》导演创作方案 V1.2 已创建并提交审阅；四幕七段、13:20暂定预算。V1.8仍为临时试读基线，尚未重排旁白、完成自然人声试读、档案权利审核或样片。

## 1. 项目目标

制作一部具有独立视觉语言和历史解释能力的现代设计型 MG 历史纪录片，而不是交互网页、PPT 或网页录屏。

**当前拟采用的叙事命题：** 物质优势为何没有直接决定第一次战役的战场表现？初战成功为何仍受持续作战条件限制？新工作片名《1950：不对称的战争》，待用户确认；原片名与历史版本保留。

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
| 韩国官方史料与原始档案 | 已找到首批来源，继续补充 | 韩国国家记录院第一次攻势页面、1950年第6师作战图、2025年军史研究论文摘要；论文全文与部分档案原件仍待获取 |
| 事实核验与正式时间线 | V0.3.5阶段性完成 | 已修正关键部队混淆与清川江桥头阵地表述；首次接触、6/8日日期冲突、战果统计仍待核 |
| 正式旁白稿 | V1.8临时试读基线 | 2305字候选读法，13:20预算；逐项事实审查有条件通过，真实试读未完成 |
| 配音与配乐 | 未开始 | 不提前制作正式音轨 |
| 动态分镜 | 未开始 | 以正式旁白为依据 |
| 30–60秒样片 | 未开始 | 地图、史料和叙事审查后制作 |
| 完整纪录片MP4 | 未开始 | 最终交付 |

## 7. 下一步工作顺序

### 当前最优先：V1.8真实临时试读及样片素材审核
在聊天中新主题导演方案V1.0及反馈基础上完成V1.1：合并装备开场、补足入朝与计划调整、云山双主体、六个高光、胜利之后的情绪落点和克制结尾；8:50为设计预算。保留旧主题、旧旁白、历史研究和已批准视觉基线。第一轮关键核验已完成；用户要求正式创作并强调情绪表达。NARRATION_ASYMMETRY_V1.0.md已提交，按核验边界重写七章，采用楚山水壶、云山人员照片及战后遗骸寻找、冬季宿营报告与难民行李等真实细节。V1.1新增2020年冯树凭采访作为人物线索，并按DPAA恢复云山人员结局和情节停顿；保留V1.0。V1.2根据用户新增指挥压力视角，补入10月12—13日出兵准备转折、10月21日调整、各军任务、11月8日汽车供应与11月13日战役总结；用户允许适当延长片长。V1.7已经提交；当前待审阅V1.7、逐句终审及完整试读，不宣称已达到设计片长或录音定稿。

### 研究收尾事项
1. 获取并逐页研读2025年韩国军史论文全文，核对脚注和参考文献。
2. 获取韩国国防部《韩国战争史》第4卷（1950-09-15至11-30），不以第5卷替代。
3. 核对第31步兵团与第126师接触的11月6日/8日日期冲突。
4. 尽可能取得彭德怀11月4日电报、毛泽东11月5日回电原件或权威影印件。
5. 保持中、美、韩战果统计口径分离；无法统一时不在旁白中使用数字。
6. V1.8已完成录音前文字校正和29组史实审查，使用NARRATION_ASYMMETRY_V1.8_READTHROUGH.md做真实试读，按实际时间重新分配章级节奏；核验样片素材后再制作60秒样片并独立审片。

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

ChatGPT不默认接受Codex自评，应检查实际输出。Codex应交付可查看的真实作品，不只提供计划或代码清单。用户已批准的ART_DIRECTION_V1.1仍为视觉基线；旧V1.8旁白与V1.9设计保留；新主题导演方案V1.1已提交，等待用户审阅。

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
| 历史研究 | 已提交V0.3.5综合研究稿、跨国时间线、事实矩阵、部队对照表与NARRATIVE_STRUCTURE_V0.2；仍有少数原始档案待获取 |

## 10. 当前状态一句话摘要

**V1.8已作为临时试读基线提交，29组事实复查及读稿计时工作包已归档；原始电报、部分跨方档案及素材权利仍待核，尚未实际试听、锁定配音、制作样片或正式分镜。**

## 7. 2026-12-09 导演方案 V1.2 更新

- 新建 research/first-campaign/DIRECTOR_PLAN_ASYMMETRY_V1.2.md；保留 V1.1，不覆盖旧版。
- 新主题的导演结构采用四幕七段：0:00—3:55时间预期；3:55—5:15战场迷雾；5:15—9:35云山与东线；9:35—13:20胜利之后与归期未至。
- 三个时间锚点为“十天”“两个月，甚至更久”“圣诞节”，分别代表准备期限、空军支援预计、麦克阿瑟个人归期预期；不可包装成对等的正式时间表。
- 志愿军为主要叙事视点；彭德怀及各级指挥员的决策链为人物主线。美方与韩方材料作为必要的独立视角，不做机械的双方平均分配。
- 云山为唯一主要战斗高潮；东线只作为同一战役阶段的另一条战线，不以交叉剪辑制造同日同步。难民照片地点不详，不绑定云山、黄草岭或苏洞。
- 下一步：用户审阅 V1.2；通过后重排 NARRATION_ASYMMETRY_V1.8，随后独立史实审查、叙事审稿、自然人声试读和H01一分钟样片。完整分镜与正式录音暂不启动。

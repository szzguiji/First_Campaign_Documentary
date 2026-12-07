# 鸭绿江水系原始数据审计 V0.1

审计日期：2026-12-07  
数据源：Natural Earth Rivers + Lake Centerlines 5.0.0  
原始文件：assets/geodata/ne_10m_rivers_lake_centerlines/  
审计方法：直接读取DBF属性字段与SHP几何记录，检查featurecla、线段点数及共享端点；不是从渲染图反推。

## 1. 原始要素

DBF中name=Yalu的记录有两条：

| DBF零基记录索引 | featurecla | 线段结构 | 点数 |
|---:|---|---|---:|
| 154 | Lake Centerline | 1条线段 | 26 |
| 155 | River | 2条线段 | 251、31 |

## 2. 共享端点

- River 251点线段起点与 Lake Centerline 26点线段起点相同；
- Lake Centerline 26点线段终点与 River 31点线段终点相同；
- 通过反转Lake Centerline方向，可以将三个原始线段按端点连接为一条连续路径。

共享端点（WGS84经纬度）：
- 125.33643°E, 40.64138°N
- 124.95923°E, 40.45392°N

连续路径两端：
- 西南端：124.37021°E, 40.09826°N
- 东北端：128.09058°E, 41.91750°N

## 3. 拼接结果

原始点数总和：251 + 31 + 26 = 308。  
连接时去除两处重复端点：308 - 2 = **306个顶点**。

拼接只使用原始共享端点，不进行吸附、插值、平滑或人工补线。当前更新后的构建函数应在端点连接不唯一或点数不符时抛出错误，而不是静默丢弃几何。

## 4. 制图规则

- River的两个线段以蓝色实线绘制；
- Lake Centerline以蓝色虚线绘制；
- 鸭绿江名称只锚定在River特征上；
- 动态抽象转译可以使用306点连续路径；真实地图阶段仍以虚线叠层保留Lake Centerline分类；
- 不把该现代概化水系当作1950年的精细水文资料，也不据此绘制战术路线。

Natural Earth关于Lake Centerline的说明指出，这类线段表示穿过湖泊的河流部分，河名标签应放在River特征上：
https://www.naturalearthdata.com/forums/topic/river-tapers-via-stroke-weight-attribute/

## 5. 验收状态

本文件只完成原始数据审计。脚本已更新，但静态地图、动态概念和MP4仍待Codex重建与视觉验收。完整渲染验收报告应另存为MAP_AUDIT_REPORT.md。
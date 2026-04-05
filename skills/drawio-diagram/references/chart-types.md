# 图表类型样式速查

所有边样式都应包含 `references/connection-guide.md` 中的完整参数。

## 目录
1. [UML 类](#uml-类)（用例图、活动图、状态机图、时序图）
2. [业务流程类](#业务流程类)（流程图、泳道、BPMN、EPC）
3. [规划管理类](#规划管理类)（看板、故事地图、路线图、时间线）
4. [架构与基础设施类](#架构与基础设施类)（架构图、C4、网络拓扑、威胁模型）
5. [知识结构类](#知识结构类)（概念图、思维导图、韦恩图）
6. [设计与展示类](#设计与展示类)（线框图、组织架构图、信息图、ER 图）

---

## UML 类

### 用例图

```
参与者:    shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;fontColor=#37352F;fontSize=12;
用例:      ellipse;whiteSpace=wrap;html=1;fillColor=#EBF5FF;strokeColor=#4A9EDB;fontColor=#37352F;fontSize=12;rounded=1;arcSize=12;
系统边界:  rounded=1;whiteSpace=wrap;html=1;dashed=1;fillColor=none;strokeColor=#E3E2DE;verticalAlign=top;fontStyle=1;fontSize=14;fontColor=#787774;arcSize=8;
```

布局：参与者放左右两侧，用例居中，系统边界框包围。一张图不超过 10 个用例。

### 活动图

```
初始节点:   ellipse;html=1;fillColor=#37352F;strokeColor=#37352F;  (24x24)
终止节点:   doubleEllipse;html=1;fillColor=#37352F;strokeColor=#37352F;  (24x24)
活动:      rounded=1;whiteSpace=wrap;html=1;fillColor=#EBF5FF;strokeColor=#4A9EDB;fontColor=#37352F;fontSize=12;arcSize=12;
判断/合并:  rhombus;whiteSpace=wrap;html=1;fillColor=#FFFCEB;strokeColor=#C9A84C;fontColor=#37352F;fontSize=12;
分叉/汇合:  fillColor=#787774;strokeColor=#787774;  (宽200,高5)
```

**泳道**：用并排容器实现，颜色交替：
```xml
<mxCell id="lane_user" value="用户" style="rounded=0;whiteSpace=wrap;html=1;container=1;collapsible=0;fillColor=#FFF4EB;strokeColor=#D4874E;verticalAlign=top;fontStyle=1;fontSize=14;fontColor=#37352F;" vertex="1" parent="1">
  <mxGeometry x="0" y="60" width="240" height="500" as="geometry"/>
</mxCell>
<mxCell id="lane_system" value="系统" style="rounded=0;whiteSpace=wrap;html=1;container=1;collapsible=0;fillColor=#EBF5FF;strokeColor=#4A9EDB;verticalAlign=top;fontStyle=1;fontSize=14;fontColor=#37352F;" vertex="1" parent="1">
  <mxGeometry x="240" y="60" width="240" height="500" as="geometry"/>
</mxCell>
```

### 状态机图

```
初始/终止:  同活动图
状态:      rounded=1;whiteSpace=wrap;html=1;fillColor=#EBF5FF;strokeColor=#4A9EDB;fontColor=#37352F;fontSize=12;arcSize=12;
复合状态:   rounded=1;whiteSpace=wrap;html=1;container=1;collapsible=0;fillColor=#FAFAFA;strokeColor=#E3E2DE;verticalAlign=top;fontStyle=1;fontSize=14;fontColor=#37352F;arcSize=8;
```

转换标签格式：`事件 [条件] / 动作`。状态控制在 5-8 个。

### 时序图

```
生命线:     shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;html=1;container=1;collapsible=0;recursiveResize=0;outlineConnect=0;portConstraint=eastwest;fillColor=#EBF5FF;strokeColor=#4A9EDB;fontColor=#37352F;fontSize=12;rounded=1;arcSize=12;
激活条:     fillColor=#FAFAFA;strokeColor=#E3E2DE;  (width=10)
同步消息:   实线实心箭头
异步消息:   实线开放箭头 endArrow=open;
返回消息:   虚线开放箭头 dashed=1;endArrow=open;
```

布局：左→右排列生命线，消息从上到下按时间顺序。

---

## 业务流程类

### 流程图

```
开始/结束:  ellipse;whiteSpace=wrap;html=1;fillColor=#EEFBF3;strokeColor=#5CB68A;fontColor=#37352F;fontSize=12;
处理步骤:   rounded=1;whiteSpace=wrap;html=1;fillColor=#EBF5FF;strokeColor=#4A9EDB;fontColor=#37352F;fontSize=12;arcSize=12;
判断:      rhombus;whiteSpace=wrap;html=1;fillColor=#FFFCEB;strokeColor=#C9A84C;fontColor=#37352F;fontSize=12;
输入/输出:  shape=parallelogram;perimeter=parallelogramPerimeter;whiteSpace=wrap;html=1;fixedSize=1;fillColor=#FFF4EB;strokeColor=#D4874E;fontColor=#37352F;fontSize=12;
```

### BPMN

```
开始事件:   shape=mxgraph.bpmn.shape;perimeter=mxPerimeter.ellipsePerimeter;symbol=general;fillColor=#EEFBF3;strokeColor=#5CB68A;
结束事件:   shape=mxgraph.bpmn.shape;perimeter=mxPerimeter.ellipsePerimeter;symbol=terminate;fillColor=#FFF0EE;strokeColor=#CF7B6D;outline=end;
任务:      shape=mxgraph.bpmn.shape;perimeter=mxPerimeter.rectanglePerimeter;symbol=general;fillColor=#EBF5FF;strokeColor=#4A9EDB;fontColor=#37352F;fontSize=12;rounded=1;
排他网关:   shape=mxgraph.bpmn.shape;perimeter=mxPerimeter.rhombusPerimeter;symbol=exclusiveGw;fillColor=#FFFCEB;strokeColor=#C9A84C;
并行网关:   shape=mxgraph.bpmn.shape;perimeter=mxPerimeter.rhombusPerimeter;symbol=parallelGw;fillColor=#FFFCEB;strokeColor=#C9A84C;
```

### EPC（事件驱动过程链）

```
事件:      shape=hexagon;六角形;fillColor=#FFF4EB;strokeColor=#D4874E;
功能:      圆角矩形;fillColor=#EBF5FF;strokeColor=#4A9EDB;
逻辑连接:   圆形;标注 AND/OR/XOR;fillColor=#FAFAFA;strokeColor=#E3E2DE;
```

---

## 规划管理类

### 看板

```
列容器:   container=1;collapsible=0;fillColor=#FAFAFA;strokeColor=#E3E2DE;verticalAlign=top;fontStyle=1;fontSize=14;
卡片:     fillColor=#FFFFFF;strokeColor=#E3E2DE;shadow=1;arcSize=12;
优先级:   小色块 — 红#FFF0EE / 橙#FFF4EB / 绿#EEFBF3
```

布局：3-5 列水平排列，卡片垂直堆叠。列宽 200-250px。

### 故事地图

```
用户活动(顶部骨架): fillColor=#EBF5FF;strokeColor=#4A9EDB;fontSize=14;fontStyle=1;
用户任务(第二行):   fillColor=#FFFCEB;strokeColor=#C9A84C;fontSize=12;
用户故事(下方):     fillColor=#FFF4EB;strokeColor=#D4874E;fontSize=12;
发布分隔线:         strokeColor=#CF7B6D;strokeWidth=2;dashed=1;
```

### 路线图 / 时间线

```
阶段条:   fillColor=#EBF5FF;strokeColor=#4A9EDB;
里程碑:   shape=mxgraph.flowchart.document;fillColor=#FFF4EB;strokeColor=#D4874E;
时间轴:   strokeColor=#787774;strokeWidth=2;endArrow=classic;
```

---

## 架构与基础设施类

### 架构图

```
容器/分层: container=1;collapsible=0;verticalAlign=top;fontStyle=1;fontSize=14;arcSize=8;
数据库:    shape=cylinder3;boundedLbl=1;backgroundOutline=1;size=15;fillColor=#EEFBF3;strokeColor=#5CB68A;
```

分层配色：入口层橙色(#FFF4EB/#D4874E)，核心层蓝色(#EBF5FF/#4A9EDB)，执行层紫色(#F3F0FF/#9B87C4)，数据层绿色(#EEFBF3/#5CB68A)。

### C4 模型

```
Person:    shape=mxgraph.c4.person2;fillColor=#37352F;fontColor=#FFFFFF;
软件系统:  fillColor=#4A9EDB;fontColor=#FFFFFF;（范围内）
外部系统:  fillColor=#FAFAFA;fontColor=#787774;（范围外）
容器:     fillColor=#EBF5FF;strokeColor=#4A9EDB;
组件:     fillColor=#FAFAFA;strokeColor=#E3E2DE;
```

建议每个 C4 层级独立 diagram page。

### 威胁模型

```
进程:      圆角矩形;fillColor=#EBF5FF;strokeColor=#4A9EDB;
数据存储:   shape=partialRectangle;fillColor=#EEFBF3;strokeColor=#5CB68A;
外部实体:   方形;fillColor=#FAFAFA;strokeColor=#E3E2DE;
信任边界:   dashed=1;strokeColor=#CF7B6D;strokeWidth=2;container=1;
```

---

## 知识结构类

### 概念图

```
概念节点:  fillColor=#EBF5FF;strokeColor=#4A9EDB;
核心概念:  fillColor=#FFF4EB;strokeColor=#D4874E;fontSize=14;fontStyle=1;sketch=1;jiggle=0.6;
```

核心概念居中，相关概念辐射。**连线必须有标签**（"包含"、"依赖"等）。

### 思维导图

```
中心主题:  ellipse;fillColor=#FFF4EB;strokeColor=#D4874E;fontSize=16;fontStyle=1;
一级分支:  fillColor=#EBF5FF;strokeColor=#4A9EDB;fontSize=14;fontStyle=1;
二级分支:  fillColor=#EEFBF3;strokeColor=#5CB68A;fontSize=12;
三级分支:  fillColor=#F3F0FF;strokeColor=#9B87C4;fontSize=12;
```

中心向四周放射，每级颜色不同，连线无箭头。

### 韦恩图

```
集合圆:   ellipse;opacity=50;
```

`opacity=50` 让重叠区域可见。2-4 个集合为宜，每个集合不同色系。

---

## 设计与展示类

### 线框图

```
页面框架:  fillColor=#FFFFFF;strokeColor=#E3E2DE;container=1;
按钮:     fillColor=#4A9EDB;strokeColor=#3A8ECB;fontColor=#FFFFFF;
输入框:   fillColor=#FFFFFF;strokeColor=#E3E2DE;fontColor=#787774;align=left;
```

draw.io 有 Mockups、Bootstrap、Android、iOS 组件库可启用。

### 组织架构图

```
人员/部门: fillColor=#EBF5FF;strokeColor=#4A9EDB;
高管层:    fillColor=#FFF4EB;strokeColor=#D4874E;fontSize=14;fontStyle=1;
汇报线:   strokeColor=#E3E2DE;endArrow=none;
```

树形层级，上→下。汇报线无箭头。

### 信息图

```
步骤编号:  ellipse;fillColor=#4A9EDB;fontColor=#FFFFFF;fontSize=16;fontStyle=1;aspect=fixed;
步骤内容:  fillColor=#EBF5FF;strokeColor=#4A9EDB;
粗箭头:   shape=mxgraph.arrows2.arrow;fillColor=#4A9EDB;strokeColor=none;
```

3-7 个步骤，编号圆 + 内容块成对出现。

### ER 图

```xml
<mxCell value="&lt;b&gt;用户表 (user)&lt;/b&gt;&lt;hr&gt;id: bigint PK&lt;br&gt;name: varchar(50)"
  style="shape=table;startSize=30;container=0;collapsible=0;childLayout=tableLayout;fontSize=12;align=left;overflow=fill;html=1;fillColor=#EBF5FF;strokeColor=#4A9EDB;fontColor=#37352F;" />
```

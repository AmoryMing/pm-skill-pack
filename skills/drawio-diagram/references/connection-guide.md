# 连线规范

连线质量直接决定图的可读性。画带连线的图时必读此文件。

## 目录
1. [边样式参数](#边样式参数)
2. [端口控制](#端口控制)
3. [布局策略](#布局策略)
4. [Waypoint 使用](#waypoint-使用)

---

## 边样式参数

```
主流程连线:  edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#787774;strokeWidth=1.5;endSize=8;jumpStyle=arc;jumpSize=6;
虚线连线:   edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#E3E2DE;strokeWidth=1.5;dashed=1;endSize=8;jumpStyle=arc;jumpSize=6;
强调连线:   edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#4A9EDB;strokeWidth=2;endSize=8;jumpStyle=arc;jumpSize=6;
跨模块连线: edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#C15F3C;strokeWidth=2;dashed=1;endSize=8;jumpStyle=arc;jumpSize=6;sketch=1;jiggle=1;
```

关键参数说明：
- `rounded=1`：转角圆滑
- `orthogonalLoop=1`：防止自环边重叠
- `jettySize=auto`：自动计算连线出口长度，避免线紧贴节点
- `jumpStyle=arc;jumpSize=6`：线条交叉时画弧线跳跃
- `endSize=8`：箭头清晰可见

---

## 端口控制

生成连线时**必须显式指定 exitX/exitY 和 entryX/entryY**，否则 draw.io 自动猜测连接点，导致线条杂乱。

端口坐标系：`(0,0)` = 左上角，`(1,1)` = 右下角，`(0.5,0.5)` = 中心。

### 垂直布局（上→下，最常用）

```
从底部出发:  exitX=0.5;exitY=1;exitDx=0;exitDy=0;
进入顶部:    entryX=0.5;entryY=0;entryDx=0;entryDy=0;
```

### 水平布局（左→右）

```
从右侧出发:  exitX=1;exitY=0.5;exitDx=0;exitDy=0;
进入左侧:    entryX=0;entryY=0.5;entryDx=0;entryDy=0;
```

### 分支（一个节点多条出线）

```
左分支出口:   exitX=0.25;exitY=1;exitDx=0;exitDy=0;
右分支出口:   exitX=0.75;exitY=1;exitDx=0;exitDy=0;
```

### 回退/返回连线（走侧边）

```
从左侧出发:  exitX=0;exitY=0.5;exitDx=0;exitDy=0;
进入左侧:    entryX=0;entryY=0.5;entryDx=0;entryDy=0;
```

### 完整边 XML 示例

```xml
<mxCell id="e1" value="" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#787774;strokeWidth=1.5;endSize=8;jumpStyle=arc;jumpSize=6;exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;" edge="1" source="node_a" target="node_b" parent="1">
  <mxGeometry relative="1" as="geometry"/>
</mxCell>
```

---

## 布局策略

### 1. 节点对齐

```
好：节点中心对齐，连线直上直下
   [A]
    |
   [B]
    |
   [C]

差：节点错位，连线被迫多次转弯
   [A]
      \
       [B]
      /
   [C]
```

### 2. 减少交叉

当一个节点连向多个下游时，按目标 X 坐标从左到右分配出口点：

```xml
<!-- A → B(左) 和 A → C(右)，用不同出口 -->
<mxCell style="...exitX=0.25;exitY=1;...entryX=0.5;entryY=0;..." source="A" target="B"/>
<mxCell style="...exitX=0.75;exitY=1;...entryX=0.5;entryY=0;..." source="A" target="C"/>
```

### 3. 回退/循环连线

当流程需要"返回"上方节点时，**必须**用侧边端口 + waypoint 绕行：

```xml
<mxCell style="...dashed=1;exitX=0;exitY=0.5;...entryX=0;entryY=0.5;..." edge="1" source="D" target="B" parent="1">
  <mxGeometry relative="1" as="geometry">
    <Array as="points">
      <mxPoint x="50" y="350"/>
      <mxPoint x="50" y="150"/>
    </Array>
  </mxGeometry>
</mxCell>
```

---

## Waypoint 使用

在 `<mxGeometry>` 中添加 `<Array as="points">` 手动控制路径：

| 使用时机 | 必要性 |
|---------|--------|
| 回退/循环连线 | 必须 |
| 跨越多层的长连线 | 建议 |
| 多条线汇聚到同一节点 | 建议 |

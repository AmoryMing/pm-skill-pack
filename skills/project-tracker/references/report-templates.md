# 报告模板

## Draw.io 配色方案

所有图表统一使用以下配色，确保状态一目了然：

| 状态 | 填充色 | 边框色 | 标签 |
|------|--------|--------|------|
| 已完成 | `#d5e8d4` | `#82b366` | 已完成 |
| 进行中 | `#fff2cc` | `#d6b656` | 进行中 |
| 阻塞/逾期 | `#f8cecc` | `#b85450` | 阻塞 |
| 待启动 | `#dae8fc` | `#6c8ebf` | 待启动 |
| 审核中 | `#e1d5e7` | `#9673a6` | 审核中 |
| 已取消 | `#f5f5f5` | `#666666` | 已取消 |

## Draw.io 流程图模板

交付流水线，节点按状态着色。根据实际项目数据调整节点数量和连线。

```xml
<mxGraphModel>
  <root>
    <mxCell id="0"/>
    <mxCell id="1" parent="0"/>
    <!-- 标题 -->
    <mxCell id="title" value="项目状态 - YYYY-MM-DD" style="text;html=1;fontSize=16;fontStyle=1;align=center;" vertex="1" parent="1">
      <mxGeometry x="200" y="20" width="400" height="30" as="geometry"/>
    </mxCell>
    <!-- 图例 -->
    <mxCell id="leg1" value="已完成" style="rounded=1;fillColor=#d5e8d4;strokeColor=#82b366;fontSize=10;" vertex="1" parent="1">
      <mxGeometry x="50" y="70" width="60" height="25" as="geometry"/>
    </mxCell>
    <mxCell id="leg2" value="进行中" style="rounded=1;fillColor=#fff2cc;strokeColor=#d6b656;fontSize=10;" vertex="1" parent="1">
      <mxGeometry x="120" y="70" width="60" height="25" as="geometry"/>
    </mxCell>
    <mxCell id="leg3" value="阻塞" style="rounded=1;fillColor=#f8cecc;strokeColor=#b85450;fontSize=10;" vertex="1" parent="1">
      <mxGeometry x="190" y="70" width="60" height="25" as="geometry"/>
    </mxCell>
    <mxCell id="leg4" value="待启动" style="rounded=1;fillColor=#dae8fc;strokeColor=#6c8ebf;fontSize=10;" vertex="1" parent="1">
      <mxGeometry x="260" y="70" width="60" height="25" as="geometry"/>
    </mxCell>
    <mxCell id="leg5" value="审核中" style="rounded=1;fillColor=#e1d5e7;strokeColor=#9673a6;fontSize=10;" vertex="1" parent="1">
      <mxGeometry x="330" y="70" width="60" height="25" as="geometry"/>
    </mxCell>
    <!-- 任务节点：根据实际数据替换 -->
    <!-- 已完成任务示例 -->
    <mxCell id="t1" value="任务标题&lt;br&gt;&lt;font style='font-size:10px'&gt;负责人&lt;/font&gt;" style="rounded=1;whiteSpace=wrap;fillColor=#d5e8d4;strokeColor=#82b366;" vertex="1" parent="1">
      <mxGeometry x="100" y="130" width="160" height="60" as="geometry"/>
    </mxCell>
    <!-- 进行中任务示例 -->
    <mxCell id="t2" value="任务标题&lt;br&gt;&lt;font style='font-size:10px'&gt;负责人&lt;/font&gt;" style="rounded=1;whiteSpace=wrap;fillColor=#fff2cc;strokeColor=#d6b656;" vertex="1" parent="1">
      <mxGeometry x="320" y="130" width="160" height="60" as="geometry"/>
    </mxCell>
    <!-- 连线 -->
    <mxCell id="e1" style="edgeStyle=orthogonalEdgeStyle;" edge="1" source="t1" target="t2" parent="1">
      <mxGeometry relative="1" as="geometry"/>
    </mxCell>
  </root>
</mxGraphModel>
```

## Draw.io 泳道模板

按状态列分组（看板风格）：

```xml
<mxGraphModel>
  <root>
    <mxCell id="0"/>
    <mxCell id="1" parent="0"/>
    <!-- 泳道：待启动 -->
    <mxCell id="lane1" value="待启动" style="shape=swimlane;startSize=30;fillColor=#dae8fc;strokeColor=#6c8ebf;" vertex="1" parent="1">
      <mxGeometry x="20" y="20" width="200" height="400" as="geometry"/>
    </mxCell>
    <!-- 泳道：进行中 -->
    <mxCell id="lane2" value="进行中" style="shape=swimlane;startSize=30;fillColor=#fff2cc;strokeColor=#d6b656;" vertex="1" parent="1">
      <mxGeometry x="240" y="20" width="200" height="400" as="geometry"/>
    </mxCell>
    <!-- 泳道：已完成 -->
    <mxCell id="lane3" value="已完成" style="shape=swimlane;startSize=30;fillColor=#d5e8d4;strokeColor=#82b366;" vertex="1" parent="1">
      <mxGeometry x="460" y="20" width="200" height="400" as="geometry"/>
    </mxCell>
    <!-- 任务卡片放入对应泳道 -->
  </root>
</mxGraphModel>
```

## Markdown 状态报告模板

```markdown
# 项目状态报告

**日期**：YYYY-MM-DD
**报告人**：项目追踪器（AI）
**数据来源**：看板、GitLab、Redmine

---

## 溯源索引（Backlinks）

### 对话记录

| 链接 | 主题 | 涉及项目 | 关键产出 |
|------|------|---------|---------|

### 项目产出文件

| 文件 | 来源 | 用途 |
|------|------|------|

### Memory 引用

| 条目 | 内容 |
|------|------|

---

## 概览

| 指标 | 数值 |
|------|------|
| 任务总数 | X |
| 已完成 | X |
| 进行中 | X |
| 审核中 | X |
| 待启动 | X |
| 阻塞 | X |

## 阻塞项与风险

| 任务 | 状态 | 原因 | 需要的行动 | 负责人 |
|------|------|------|-----------|--------|
| [任务名] | 阻塞 | [描述] | [谁/做什么] | [姓名] |

## 近期活动（最近 7 天）

- [日期] [活动描述]

## 任务明细

| ID | 标题 | 状态 | 负责人 | 数据来源 | 备注 |
|----|------|------|--------|---------|------|
| PROJ-1 | ... | 已完成 | ... | 看板 | ... |

## 交叉对照

| 看板任务 | GitLab 分支/MR | Redmine 工单 | 状态一致 |
|---------|---------------|-------------|---------|
| PROJ-1 | feature/proj-1 | #1234 | 是 |

## 附件

- `YYYY-MM-DD-项目名-tracker.drawio` — 可视化状态图

---

*由 project-tracker skill 生成*
```

## PM 行动简报模板

```markdown
# PM 行动简报

**日期**：YYYY-MM-DD
**PM**：[姓名]

## 今天要做的事

| # | 何时 | 方式 | 找谁 | 内容 | 原因 |
|---|------|------|------|------|------|
| 1 | 今天 | 钉钉消息 | [姓名]（[角色]）| "[消息内容]" | 简单确认 |
| 2 | 明后天 | 30min 会议 | [参会人列表] | 议题：... | 需讨论细节 |

## 消息草稿

### 消息 1：给 [姓名]

```
[可直接复制发送的完整消息]
```

### 消息 2：给 [姓名]

```
[可直接复制发送的完整消息]
```

## 会议邀请

```
会议名称：[名称]
时长：30 分钟
参会人（必须）：[列表]
知会（会后同步）：[列表]

议程：
  1. [议题] — [负责人]（X 分钟）
  2. [议题] — [负责人]（X 分钟）
  3. 下一步确认（3 分钟）
```

## 条件触发

| 如果 | 那么 |
|------|------|
| [条件 A] | [行动 A] |
| [条件 B] | [行动 B] |
```

## 待办事项模板

### 群消息版（直接发群里）

```
[会议名] 待办 (M/D)

☐ [动宾短句] —— [负责人]
☐ [动宾短句] —— [负责人]（[紧急标注]）
☐ [动宾短句] —— [负责人A] & [负责人B]
```

要求：一屏看完，每条一行，不超过 15 条，不含表格。

### 归档版（项目追踪用）

```markdown
# 待办事项清单

**项目**：[项目名]
**生成日期**：YYYY-MM-DD
**信息来源**：[会议纪要 / Redmine / 历史对话 / ...]

## 会议关键结论

- [结论 1]
- [结论 2]

## 待办事项

| # | 待办内容 | 产出物 | 负责人 | 协作方 | 截止时间 | 来源 | 状态 |
|---|---------|--------|--------|--------|---------|------|------|
| 1 | [动宾结构] | [交付什么] | [人名] | [人名] | [日期] | [来源] | ☐ |

## 配置项/模板定义（如有）

| 列 | 字段名 | 说明 | 示例 |
|----|--------|------|------|

## 依赖关系

[文字或 ASCII 图示]

---

*由 project-tracker skill 生成 · YYYY-MM-DD*
```

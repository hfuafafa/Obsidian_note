# 如何开启或关闭移动侦测与人形侦测

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-DET-001 |
| title | 如何开启或关闭移动侦测与人形侦测 |
| models | 通用 |
| firmware | any |
| audience | 终端用户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（支持移动侦测的摄像机）
- 固件：any
- 不适用：开启了但不触发（见 [[002-移动侦测不触发]]）

## 现象
- 用户想打开或关闭移动侦测，或想从「只检测人形」改为检测其他目标（如车辆）。

## 终端用户：先做什么
1. 打开 APP，进入摄像机设置。（来源：Camera_FAQ_Knowledge_Base.md#chunk68）
2. 点「移动侦测报警」。（来源：Camera_FAQ_Knowledge_Base.md#chunk68，#chunk73）
3. 打开或关闭该开关，即可开启或关闭移动侦测。（来源：Camera_FAQ_Knowledge_Base.md#chunk68）
4. 若希望摄像机检测车辆而不只是人形：在同一页面关闭「人形侦测」开关。原文该步骤选择设备时写作「选择未检测到人体移动的摄像机」，表述不清，待核实。（来源：Camera_FAQ_Knowledge_Base.md#chunk73）

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 移动侦测开关路径：APP → 摄像机设置 → 移动侦测报警 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk68` | B |
| 关闭「人形侦测」以检测车辆 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk73` | B（原文表述不清，待核实） |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk68 #chunk73 合并翻译重组 | #chunk68 #chunk73 | 编写专家 / 待终审 |

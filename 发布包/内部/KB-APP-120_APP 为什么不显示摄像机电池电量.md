# APP 为什么不显示摄像机电池电量

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-APP-120 |
| title | APP 为什么不显示摄像机电池电量 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：枪球机型支持；其他机型不显示（原库未给出具体型号）
- 固件：any

## 现象
- 用户在 APP 的设备列表或设置中找不到电池电量信息。

## 终端用户：先做什么
1. 确认自己的机型：只有枪球机型才在 APP 中显示电量，其他机型不显示电量是正常的（来源：Camera_FAQ_Knowledge_Base.md#chunk198、#chunk197）。
2. 若机型是枪球机但仍不显示：联系卖家/客服，并提供设备型号、固件版本、APP 版本、设备页截图。

## B端客户：排查与根因
- 根因概述：APP 电量显示功能仅枪球机型支持，其他机型不支持（来源：Camera_FAQ_Knowledge_Base.md#chunk198、#chunk197）。
- 需向 FAE 提供（仅枪球机不显示时）：设备型号、固件版本、APP 版本、设备页截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| APP 电量显示仅枪球机型支持，其他机型不支持 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk198`、`#chunk197` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk198`、`#chunk197` | 编写专家 / 待终审 |

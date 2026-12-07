# 如何关闭报警提示音

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-DET-010 |
| title | 如何关闭报警提示音 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（含接入基站的设备）
- 固件：any
- 不适用：设备该响铃时不响（见 [[012-设备触发报警时不响铃]]）

## 现象
- 用户觉得报警声音太吵或不需要，想关闭报警提示音。

## 终端用户：先做什么
1. 打开 APP → 设备设置 → 报警设置，关闭报警声音。（来源：Camera_FAQ_Knowledge_Base.md#chunk79）
2. 也可进入 APP → 设置 → 智能侦测，关闭报警。（来源：Camera_FAQ_Knowledge_Base.md#chunk79）
3. 了解音量来源：通过 APP 手动触发的报警使用对讲音量；由设备触发的报警使用报警音量设置。原文未给出这两个音量的具体调节入口，待核实。（来源：Camera_FAQ_Knowledge_Base.md#chunk79）

## B端客户：排查与根因
- 关闭入口有两处：设备设置 → 报警设置 → 关闭报警声音；APP 设置 → 智能侦测 → 关闭报警。（来源：Camera_FAQ_Knowledge_Base.md#chunk79）
- 报警音量行为：APP 手动触发时音量取对讲音量；设备触发时音量取报警音量设置。接入基站的设备也可能因触发方式不同而音量不同。（来源：Camera_FAQ_Knowledge_Base.md#chunk79）
- 需向 FAE 提供：型号、固件版本、报警设置页截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 关闭报警声音的两个入口 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk79` | B |
| 报警音量与触发方式的对应关系；基站设备可能不同 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk79` | B（原文机翻表述混乱，待核实） |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk79 中「关闭报警声音」与「报警音量行为」部分翻译重组 | #chunk79 | 编写专家 / 待终审 |

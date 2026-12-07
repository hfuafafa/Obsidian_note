# 摄像机频繁自动重启

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-CONN-008 |
| title | 摄像机频繁自动重启 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用
- 固件：不限
- 不适用：无

## 现象
摄像机在使用过程中反复自动重启。

## 终端用户：先做什么
1. 检查摄像机是否使用了随机附带的电源适配器，并确认电源线没有被自行加长（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk4）。
2. 若电源线被延长过，请恢复使用原装电源线和适配器后观察是否仍频繁重启（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk4）。
3. 仍无法解决：联系卖家/客服，并提供 <型号、固件版本、电源适配器规格标签照片、现象视频>。

## B端客户：排查与根因
- 供电规格（原文表述不清，待核实）：摄像机出厂配置为 `12V` `1A` 电源供电，原文同时提到 `12W` 输出功率以保证设备正常工作（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk4）。
- 根因概述：未经授权延长电源线会造成设备供电不足，从而频繁重启（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk4）。
- 需向 FAE 提供：<型号、固件版本、电源适配器规格、是否延长过电源线>。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 出厂配置 `12V` `1A` 电源；原文另提 `12W` 输出功率 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk4` | B（原文表述不清，待核实） |
| 私自延长电源线导致供电不足、频繁重启 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk4` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk4 翻译重组 | 百炼原库镜像 chunk4 | 编写专家 / 待终审 |

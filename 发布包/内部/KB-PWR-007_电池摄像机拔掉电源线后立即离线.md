# 电池摄像机拔掉电源线后立即离线

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PWR-007 |
| title | 电池摄像机拔掉电源线后立即离线 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：电池供电摄像机
- 固件：any
- 不适用：常电机型（拔电离线属正常）

## 现象
电池摄像机插着电源线时在线，一拔掉电源线设备就立刻离线。

## 终端用户：先做什么
1. 把设备接上电源充足电（见 [[002-电池摄像机如何充电及充满需要多久]]）后，再拔掉电源线测试。
2. 若充电后仍立即离线：联系卖家或客服，并提供型号、固件版本、充电时长和现象说明。

## B端客户：排查与根因
- 根因概述：电池摄像机使用内置电池进行低功耗待机，拔电后立即离线可能是内置电池电量耗尽（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk166）。
- 根因概述：电池连接可能松动（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk166）。
- 根因概述：原文另给出一种可能——供电芯片损坏：只接电源适配器时可供电，拔掉后电池无法供电；原文建议更换新机（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk166）。
- 返修判定：充足电后拔电仍立即离线，按原文口径属电池连接或供电芯片问题，建议更换。
- 需向 FAE 提供：型号、固件版本、充电时长、电池电压（如有）、拔电后现象录屏。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 拔电立即离线：电池耗尽、电池连接松动，充电后再测 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk166` | B |
| 供电芯片损坏为可能原因之一，建议更换 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk166` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk166 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk166 | 编写专家 / 待终审 |

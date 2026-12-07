# 低功耗摄像机因电量低频繁离线

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PWR-011 |
| title | 低功耗摄像机因电量低频繁离线 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：低功耗电池/太阳能摄像机
- 固件：any
- 不适用：4G 信号或流量问题导致的离线（见 [[004-4G摄像机信号满格但连不上或离线]]）

## 现象
低功耗摄像机频繁离线、唤不醒，APP 提示电量低。

## 终端用户：先做什么
1. 若设备是未充电直接安装的：取下设备充满电后再安装（见 [[002-电池摄像机如何充电及充满需要多久]]）。
2. 若配太阳能板：确认太阳能板朝南、倾斜 45° 安装，且无任何遮挡；玻璃遮挡也不行（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk174）。
3. 若安装位置长期有人或物移动：在 APP 中适当降低智能侦测灵敏度或调整侦测区域，减少触发次数（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk174）。
4. 仍无法解决：联系卖家或客服，并提供型号、固件版本、安装环境照片、APP 电量截图。

## B端客户：排查与根因
- 根因概述：设备未充电就直接安装，低电量上线（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk174）。
- 根因概述：太阳能板安装不正确——应朝南 45°、无遮挡，玻璃遮挡也不行（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk174）。
- 根因概述：监控位置长期有物体或人移动，触发过于频繁；正常电池机的电量约可支撑每天 90 次触发（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk174）。
- 需向 FAE 提供：型号、固件版本、每日触发次数、灵敏度设置、太阳能板安装照片、电量曲线截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 三种情况：未充电直接安装；太阳能板需朝南 45° 无遮挡；触发过于频繁（正常约 90 次/天） | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk174` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk174 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk174 | 编写专家 / 待终审 |

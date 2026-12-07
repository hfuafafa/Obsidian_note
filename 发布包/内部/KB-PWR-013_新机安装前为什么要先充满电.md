# 新机安装前为什么要先充满电

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PWR-013 |
| title | 新机安装前为什么要先充满电 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：电池/低功耗摄像机（含物联网卡机型）
- 固件：any
- 不适用：常电机型

## 现象
用户收到新机后直接安装，设备很快没电停止工作；或询问为什么安装前要先充电。

## 终端用户：先做什么
1. 收到设备后，先用随附充电线把设备充满电再安装（充电方式见 [[002-电池摄像机如何充电及充满需要多久]]）。
2. 原因说明：按国家运输协议，所有电子设备运输时电量不应高于 30%，新机到手时电量较低（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk158）。
3. 充满电后设备可持续工作更长时间，避免短时间因电量耗尽而需要重新充电（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk158）。
4. 若不先充电就安装使用，设备可能因电量不足很快停止工作，导致监控中断并需要拆机充电（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk158）。

## B端客户：排查与根因
- 根因概述：运输规定要求电子设备出货电量不高于 30%，新机初始电量低（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk158）。
- 销售建议：指导用户安装前先充满电。
- 需向 FAE 提供（新机充满电后仍快速耗尽时）：型号、固件版本、充电记录、每日触发次数。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 运输规定电量不高于 30%；安装前先充电以保证工作时间、避免监控中断 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk158` | B |
| 原文标题为「Cannot Install After IoT Card Purchase」（购买物联网卡后无法安装），与正文内容（安装前先充电）不对应，原文表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk158` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk158 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk158 | 编写专家 / 待终审 |

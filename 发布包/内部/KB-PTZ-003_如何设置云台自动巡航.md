# 如何设置云台自动巡航

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PTZ-003 |
| title | 如何设置云台自动巡航 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：带云台的摄像机，通用
- 固件：any
- 不适用：巡航运行一段时间后自己停了（见 [[004-云台巡航运行4小时后自动停止]]）；预置位调不出来（见 [[005-预置位无法调用调不出]]）

## 现象
- 用户希望摄像机按设定好的几个位置自动轮流转动查看，但不知道如何设置。

## 终端用户：先做什么
1. 打开 APP，进入设备设置（来源：Camera_FAQ_Knowledge_Base.md#chunk186）。
2. 进入「云台设置」（PTZ Settings）（来源：Camera_FAQ_Knowledge_Base.md#chunk186）。
3. 把云台转到需要的位置，逐一设置预置位（来源：Camera_FAQ_Knowledge_Base.md#chunk186）。
4. 开启「自动巡航」（Auto-Cruise）（来源：Camera_FAQ_Knowledge_Base.md#chunk186）。
5. 说明：定点巡航和定时巡航单次最长 4 小时，4 小时后自动停止，以防止电机过热（来源：Camera_FAQ_Knowledge_Base.md#chunk189）。
6. 仍无法设置：联系卖家/客服，并提供设备型号、固件版本、APP 版本、设置页截图。

## B端客户：排查与根因
- 设置路径：设备设置 → 云台设置 → 设置预置位 → 开启自动巡航（来源：Camera_FAQ_Knowledge_Base.md#chunk186）。
- 限制：定点巡航、定时巡航均有 4 小时上限，超时自动停止，原因是防止电机过热（来源：Camera_FAQ_Knowledge_Base.md#chunk189）。
- 原文表述不清，待核实：原库同一条目末尾附带一句「NVR 画面翻转：Video Management → Edit Channel → Image Flip」，与巡航设置无关，未纳入本卡操作步骤。
- 需向 FAE 提供：设备型号、固件版本、APP 版本、设置页截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 路径：设备设置 → 云台设置 → 设置预置位 → 开启自动巡航 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk186` | B |
| 定点巡航、定时巡航最长 4 小时，之后自动停止，防止电机过热 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk189` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk186`、`#chunk189` | 编写专家 / 待终审 |

# 新 UI 录像机「定时录像」与「常录」的区别

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-025 |
| title | 新 UI 录像机「定时录像」与「常录」的区别 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：新 UI 的 NVR/录像机
- 固件：any
- 不适用：旧 UI 录像机

## 现象
用户不清楚录像计划里「定时」「常录」「自定义」的区别，或发现录像没有被标记为事件录像。

## B端客户：排查与根因
- 说明：「定时」「常录」两个概念都是 7×24 小时录像；录像过程中有事件发生时，该段会被标记为事件录像，否则为定时录像（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk136）。
- 说明：若希望全程录像且不产生事件标记，应选择「自定义录像」；其次还需在「智能检测设置」→「自定义检测区域」中清除检测区域（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk136）。
- 需向 FAE 提供（录像标记异常时）：录像机型号、固件版本、录像计划与检测区域设置截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 定时/常录均为 7×24 录像，事件时标记为事件录像；全程不标事件选自定义录像并清除检测区域 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk136` | B |
| 原文标题为「New UI VCR Hourly Backup Setting」，与正文内容（录像计划含义）不完全对应，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk136` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk136 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk136 | 编写专家 / 待终审 |

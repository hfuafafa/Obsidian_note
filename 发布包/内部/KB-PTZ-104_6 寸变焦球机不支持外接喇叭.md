# 6 寸变焦球机不支持外接喇叭

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PTZ-104 |
| title | 6 寸变焦球机不支持外接喇叭 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：6 寸变焦球机（原文未给出具体型号，待确认）
- 固件：any
- 不适用：其他支持音频输入的机型

## 现象
用户询问 6 寸球机能否接喇叭实现喊话/对讲，或反映接上喇叭后无声音。

## B端客户：排查与根因
- 根因概述：6 寸变焦球机不带音频输入线，硬件上不支持喇叭（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk105）。
- 选型建议：需要外接喇叭或音频输入的项目，不要选用 6 寸变焦球机。
- 需向 FAE 提供（需确认替代机型时）：项目需求、型号。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 6 寸变焦球机无音频输入线，不支持喇叭 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk105` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk105 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk105 | 编写专家 / 待终审 |

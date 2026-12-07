# 电池摄像机每半小时自动重启并转动云台

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PWR-009 |
| title | 电池摄像机每半小时自动重启并转动云台 |
| models | 通用 |
| firmware | any |
| audience | B端客户、FAE |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：电池供电云台摄像机
- 固件：any
- 不适用：常电云台机自动转动（另行排查）

## 现象
电池云台摄像机每隔约半小时自动重启一次，重启时云台会转动一下。

## B端客户：排查与根因
- 根因概述：电池机识别到 TF 卡处于异常状态后，会每半小时执行一次重启复位，云台随之转动（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk173）。
- 排查方法：取出 TF 卡在电脑上检测，或更换一张 TF 卡后观察是否仍每半小时重启（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk173）。若需对原卡格式化：⚠️ 此操作会清空卡内全部数据，执行前请确认。
- 需向 FAE 提供：型号、固件版本、TF 卡品牌容量与格式化方式、重启时间间隔记录。

## FAE：技术排查
> 内部信息，禁止外发。

- 判定依据：重启周期固定为半小时且伴随云台复位 → 优先查 TF 卡识别状态（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk173）。
- 对策：更换或重新格式化 TF 卡后复测；仍复现则抓日志确认卡检测逻辑。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 电池机识别到卡异常状态后每半小时重启复位，云台随之转动 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk173` | B |
| 原文仅一句，未说明何种卡异常及处置步骤，原文表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk173` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk173 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk173 | 编写专家 / 待终审 |

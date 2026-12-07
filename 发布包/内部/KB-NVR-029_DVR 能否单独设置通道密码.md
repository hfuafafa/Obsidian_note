# DVR 能否单独设置通道密码

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-029 |
| title | DVR 能否单独设置通道密码 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 DVR
- 固件：any
- 不适用：NVR 整机的登录密码设置

## 现象
用户希望对 DVR 的某一个通道单独设置访问密码。

## B端客户：排查与根因
- 结论：DVR 不支持单独设置通道密码（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk143）。
- 需向 FAE 提供（有此需求的项目）：项目需求、机型。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| DVR 不支持单独设置通道密码 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk143` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk143 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk143 | 编写专家 / 待终审 |

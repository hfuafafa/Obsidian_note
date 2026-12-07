# 如何修改摄像机密码

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-APP-107 |
| title | 如何修改摄像机密码 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（原库未给出型号）
- 固件：any
- 不适用：忘记密码需要清除（见 [[102-忘记摄像机密码怎么办]]）

## 现象
- 用户想给摄像机设置或修改设备密码，不知道入口在哪里。

## B端客户：排查与根因
- 原库「Camera Password Change Guide」条目仅包含一张图片链接，没有文字说明，无法据此给出操作路径（来源：Camera_FAQ_Knowledge_Base.md#chunk27）。
- 可确定的限制：密码中不允许使用 `#`、`&`、`%`、`-`、`"` 这 5 个特殊字符（来源：Camera_FAQ_Knowledge_Base.md#chunk29）。
- 需向 FAE 提供：设备型号、固件版本、APP 版本，由 FAE 实机确认修改路径后补充本卡。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 原库「修改摄像机密码」条目只有一张图片、无文字步骤，原文表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk27` | B |
| 密码不允许的特殊字符 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk29` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk27` | 编写专家 / 待终审 |

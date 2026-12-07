# NVR 3.0 起无法自定义录像覆盖天数

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-030 |
| title | NVR 3.0 起无法自定义录像覆盖天数 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR；固件 3.0 及以上
- 固件：3.0 及以上
- 不适用：3.0 以下版本；定制版本

## 现象
用户在 NVR 的录像设置中找不到「自定义天数覆盖旧文件」的选项。

## B端客户：排查与根因
- 结论：NVR 从 3.0 版本开始不再支持自定义天数来覆盖旧文件，定制版本除外（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk144）。
- 排查方法：核对 NVR 固件版本是否为 3.0 及以上；若有该功能需求，确认为定制版本。
- 需向 FAE 提供：NVR 型号、固件版本、是否定制版本。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 3.0 起不支持自定义天数覆盖旧文件，定制版本除外 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk144` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk144 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk144 | 编写专家 / 待终审 |

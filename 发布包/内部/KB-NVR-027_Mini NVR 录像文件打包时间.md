# Mini NVR 录像文件打包时间

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-027 |
| title | Mini NVR 录像文件打包时间 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：Mini NVR
- 固件：any
- 不适用：其他型号 NVR

## 现象
用户询问 Mini NVR 的录像文件多久打包成一个文件，或回放中录像片段过短/过长。

## B端客户：排查与根因
- 规格（原文表格）（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk140）：

  | 存储类型 | 定时打包 | 事件打包 |
  |---------|---------|---------|
  | 硬盘 | 1 小时（整点） | 约 30 秒 |
  | TF 卡 | 10 分钟（或文件大小 >64M） | 约 20 秒 |

- 需向 FAE 提供（打包时长与上表不符时）：Mini NVR 型号、固件版本、存储类型、录像文件列表截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 硬盘：定时 1 小时（整点）/事件约 30 秒；TF 卡：定时 10 分钟（或 >64M）/事件约 20 秒 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk140` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk140 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk140 | 编写专家 / 待终审 |

# NVR 添加设备后提示编码格式不支持

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-006 |
| title | NVR 添加设备后提示编码格式不支持 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR 与 IPC
- 固件：any
- 不适用：室内枪球机预览卡在加载界面（见 [[015-室内枪球机预览卡在加载界面]]）

## 现象
在 NVR 上添加摄像机后，通道提示「编码不支持」或画面不显示。

## B端客户：排查与根因
- 根因概述：原文处置口径为 IPC 编码格式与 NVR 不匹配，需改为 H264 并降低主、子码流分辨率（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk99）。原文未说明是哪种编码格式不被支持，待核实。
- 排查步骤：
  1. 用 IPC 搜索工具，或在电脑浏览器登录 IPC 的网页配置页（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk99）。
  2. 将 IPC 主码流、子码流的编码格式修改为 H264（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk99）。
  3. 降低主、子码流的分辨率（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk99）。
  4. 在 NVR 上重新添加设备（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk99）。
- 需向 FAE 提供：NVR 与 IPC 型号、固件版本、修改前后的编码格式与分辨率、提示截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 用搜索工具或 IPC 网页把主、子码流改为 H264 并降低分辨率后再添加 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk99` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk99 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk99 | 编写专家 / 待终审 |

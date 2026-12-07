# NVR 录像制式（PAL/NTSC）与摄像机不一致

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-024 |
| title | NVR 录像制式（PAL/NTSC）与摄像机不一致 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR/DVR
- 固件：any
- 不适用：—

## 现象
用户发现录像制式与摄像机标称制式不同，或询问制式以哪一端为准。

## B端客户：排查与根因
- 结论：视频制式由 NVR（DVR）设置决定，不由所接摄像机决定；例如 NVR 设为 PAL，则无论摄像机本身制式如何，所有通道都以 PAL 录制（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk134）。
- 排查方法：需要改变制式时，在 NVR 设置中修改，而不是改摄像机。
- 需向 FAE 提供（制式异常时）：NVR 型号、固件版本、制式设置截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 制式由 NVR 设置决定；NVR 为 PAL 时所有通道按 PAL 录制 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk134` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk134 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk134 | 编写专家 / 待终审 |

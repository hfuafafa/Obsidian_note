# 摄像机画面模糊不清晰

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-IMG-002 |
| title | 摄像机画面模糊不清晰 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用
- 固件：any
- 不适用：画面整体翻转（见 [[001-摄像机画面上下颠倒或左右翻转]]）；画面周期性由糊变清（见 [[009-画面周期性由模糊变清晰]]）

## 现象
实时预览画面模糊、看不清细节，远处的物体无法辨认。

## 终端用户：先做什么
1. 用干净的软布擦拭摄像机镜头。
2. 观察镜头表面是否有雾气或污垢，若有请清理干净。
3. 若镜头支持调焦，确认焦距已调到合适位置。
4. 在 APP 的实时预览中点击清晰度按钮，切换到「高清」或「超清」模式。
5. 若切换后仍模糊，检查手机与摄像机之间的网络是否稳定；网络较差时画面会自动降低清晰度。
6. 仍无法解决：联系卖家或客服，并提供型号、固件版本和现象截图。

## B端客户：排查与根因
- 根因概述：镜头表面有雾气或污垢会导致画面模糊（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk87）。
- 根因概述：焦距设置不正确会导致画面模糊（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk87）。
- 根因概述：网络带宽不足时设备会自动降低画质，表现为模糊（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk87）。
- 排查方法：在同一网络环境下分别用标清和高清模式预览，对比清晰度是否随码流变化；若高清模式下清晰度正常，则问题在网络带宽而非镜头。
- 需向 FAE 提供：型号、固件版本、现象截图、预览时的清晰度档位、网络环境说明（WiFi 或 4G）。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 擦镜头、检查雾气污垢、确认焦距、检查网络带宽、切换高清/超清模式 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk87` | B |
| 网络差会导致自动降低画质 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk87` | B |
| 画面由糊变清属另一现象，见 chunk97 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk97` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk87 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk87 | 编写专家 / 待终审 |

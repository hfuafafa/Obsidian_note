# 如何在 APP 中远程重启摄像机

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-CONN-007 |
| title | 如何在 APP 中远程重启摄像机 |
| models | 通用 |
| firmware | any |
| audience | 终端用户 |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用
- 固件：不限
- 前提：摄像机必须在线

## 现象
用户希望通过 APP 远程重启摄像机，或远程恢复出厂设置。

## 终端用户：先做什么
1. 打开 APP，进入「摄像机设置」→「高级设置」页面，可找到远程重启设备的按钮（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk8）。
2. 同一页面也有恢复出厂设置的按钮（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk8）。
3. ⚠️ 此操作会清除摄像机的全部设置并解除绑定，恢复出厂后需要重新配网，执行前请确认。
4. 以上远程操作只能在摄像机在线时执行；摄像机离线时，远程重启和恢复出厂功能均不可用（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk8）。
5. 仍无法解决：联系卖家/客服，并提供 <型号、固件版本、现象截图>。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| APP 摄像机设置 → 高级设置 中有远程重启与恢复出厂按钮 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk8` | B |
| 远程操作仅在线时可用，离线时不可用 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk8` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk8 翻译重组 | 百炼原库镜像 chunk8 | 编写专家 / 待终审 |

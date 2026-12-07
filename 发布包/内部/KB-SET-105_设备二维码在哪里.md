# 设备二维码在哪里

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-SET-105 |
| title | 设备二维码在哪里 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：WiFi 摄像机、NVR
- 固件：any
- 不适用：二维码破损或丢失（见 [[106-二维码破损或没有二维码时如何添加设备]]）

## 现象
- 用户添加设备时找不到要扫描的二维码。

## 终端用户：先做什么
1. 摄像机：查看设备机身标签、产品包装盒或用户说明书，三者之一会有二维码；要连接摄像机时，扫描机身上的二维码即可（来源：Camera_FAQ_Knowledge_Base.md#chunk237）。
2. NVR：把 NVR 接上显示器，二维码显示在 NVR 监视器画面上；原库写的是画面右下角（来源：Camera_FAQ_Knowledge_Base.md#chunk250）。
3. 仍找不到：联系卖家/客服，并提供设备型号、机身标签照片。

## B端客户：排查与根因
- 摄像机二维码位置：机身标签、包装盒、说明书（来源：Camera_FAQ_Knowledge_Base.md#chunk237）。
- NVR 二维码位置：NVR 接显示器后在监视器画面上显示（来源：Camera_FAQ_Knowledge_Base.md#chunk250）。
- 原文表述不清，待核实：同一条目中先写「右下角」，随后又写「左下角」（left down side），两处位置矛盾，需实机确认。
- 需向 FAE 提供：设备型号、显示器画面照片。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 摄像机二维码在机身标签、包装盒、说明书 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk237` | B |
| NVR 二维码在监视器画面右下角 / 左下角，两处说法矛盾，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk250` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk237`、`#chunk250` | 编写专家 / 待终审 |

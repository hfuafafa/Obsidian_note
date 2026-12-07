# 添加设备失败怎么办

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-SET-104 |
| title | 添加设备失败怎么办 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：WiFi 摄像机、4G 摄像机
- 固件：any
- 不适用：添加时提示 ID 不正确或用户名/密码错误（见 [[010-添加设备时提示ID不正确]]、[[011-添加设备时提示用户名或密码错误]]）

## 现象
- 在 APP 中添加设备时，一直连接中或直接提示添加失败。

## 终端用户：先做什么
1. 确认输入的 WiFi 密码正确，且密码中不含特殊字符（来源：Camera_FAQ_Knowledge_Base.md#chunk241）。
2. 确认 WiFi 频段正确（配网需 2.4GHz，见 [[103-如何添加WiFi摄像机]]）（来源：Camera_FAQ_Knowledge_Base.md#chunk241、#chunk236）。
3. 原库另要求「WiFi 未加密」，含义不清，待核实；若路由器开启了特殊加密方式，可先按第 1、2 步核对后再试（来源：Camera_FAQ_Knowledge_Base.md#chunk241）。
4. 检查摄像机与路由器之间是否距离过远，影响信号强度和连接；可先把摄像机移近路由器再添加（来源：Camera_FAQ_Knowledge_Base.md#chunk241）。
5. 4G 摄像机：确认流量卡已插入且被设备识别，并且流量充足（来源：Camera_FAQ_Knowledge_Base.md#chunk241）。
6. 仍失败：联系卖家/客服，并提供设备型号、APP 中的失败提示截图、WiFi 频段。

## B端客户：排查与根因
- 原库列出的检查项（来源：Camera_FAQ_Knowledge_Base.md#chunk241）：
  1. WiFi 密码正确且不含特殊字符；
  2. WiFi 频段正确、WiFi 未加密；
  3. 摄像机与路由器距离过远导致信号弱；
  4. 4G 机型：流量卡已插入并被识别、流量充足。
- 原文表述不清，待核实：第 2 项「WiFi 未加密」（原文 wifi is not encrypted）含义矛盾——第 1 项又要求输入 WiFi 密码；推测指路由器未启用特殊加密/认证方式，需 FAE 确认。
- 需向 FAE 提供：设备型号、固件版本、APP 版本、失败提示截图、路由器型号与加密方式、WiFi 频段。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 检查 WiFi 密码正确且无特殊字符、频段正确、距离、4G 卡识别与流量 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk241` | B |
| 「WiFi 未加密」原文表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk241` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk241` | 编写专家 / 待终审 |

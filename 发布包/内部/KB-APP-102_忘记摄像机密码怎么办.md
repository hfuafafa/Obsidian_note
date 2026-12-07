# 忘记摄像机密码怎么办

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-APP-102 |
| title | 忘记摄像机密码怎么办 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用
- 固件：any
- 不适用：NVR 登录密码（见 [[103-忘记NVR登录密码怎么重置]]）；APP 账号密码（见 [[101-忘记APP登录密码怎么重置]]）

## 现象
- 用户之前给摄像机设置过设备密码，现在忘记，无法查看或连接。

## 终端用户：先做什么
1. 确认要找回的是「设备密码」而不是 APP 登录密码；设备密码没有查询途径，只能清除（来源：Camera_FAQ_Knowledge_Base.md#chunk19）。
2. ⚠️ 此操作会把摄像机从当前账号移除，执行前请确认。在 APP 中进入设备设置 → 「删除设备」→ 确认（来源：Camera_FAQ_Knowledge_Base.md#chunk19、#chunk181）。
3. ⚠️ 此操作会恢复出厂设置，设备上的网络配置会丢失，执行前请确认。按复位键复位摄像机，具体按法见 [[101-如何复位摄像机]]（来源：Camera_FAQ_Knowledge_Base.md#chunk19、#chunk235）。
4. 复位后需要重新配网：按 [[103-如何添加WiFi摄像机]] 重新添加，添加后设备密码为空（来源：Camera_FAQ_Knowledge_Base.md#chunk19）。
5. 仍无法解决：联系卖家/客服，并提供设备型号、固件版本、现象截图。

## B端客户：排查与根因
- 根因概述：摄像机密码由用户自行设置，原库没有后台查询或找回密码的途径，处理办法只有删除设备 → 复位 → 重新添加，复位后默认密码为空（来源：Camera_FAQ_Knowledge_Base.md#chunk19）。
- 需向 FAE 提供：设备型号、固件版本、用户现象截图；不需要用户提供密码本身。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 忘记摄像机密码时需删除设备、复位并重新添加 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk19` | B |
| 摄像机默认密码为空 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk19` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk19` | 编写专家 / 待终审 |

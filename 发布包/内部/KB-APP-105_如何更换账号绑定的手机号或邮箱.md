# 如何更换账号绑定的手机号或邮箱

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-APP-105 |
| title | 如何更换账号绑定的手机号或邮箱 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用
- 固件：any
- 不适用：只想修改 APP 登录密码（见 [[101-忘记APP登录密码怎么重置]]）

## 现象
- 用户想更换账号绑定的手机号或邮箱，但在 APP 中找不到修改入口。

## 终端用户：先做什么
1. 了解规则：账号绑定的手机号或邮箱不支持直接修改（来源：Camera_FAQ_Knowledge_Base.md#chunk24）。
2. ⚠️ 此操作会把当前账号下的全部设备移除，云存储等购买记录仍留在原账号，执行前请确认。在旧账号中逐台删除所有设备（设备设置 → 「删除设备」→ 确认）（来源：Camera_FAQ_Knowledge_Base.md#chunk24、#chunk181）。
3. 用新的手机号或邮箱注册新账号，见 [[118-如何注册APP账号]]（来源：Camera_FAQ_Knowledge_Base.md#chunk24）。
4. 把设备重新添加到新账号，见 [[103-如何添加WiFi摄像机]]；若设备已被旧账号绑定而无法添加，需先在旧账号删除或按 [[106-二维码破损或没有二维码时如何添加设备]] 处理（来源：Camera_FAQ_Knowledge_Base.md#chunk24）。
5. 仍无法解决：联系卖家/客服，并提供设备型号、现象截图。

## B端客户：排查与根因
- 根因概述：账号与手机号/邮箱一一绑定，没有「换绑」功能，更换只能通过「删除全部设备 → 新账号 → 重新添加」实现（来源：Camera_FAQ_Knowledge_Base.md#chunk24）。
- 注意：设备删除后，云存储订阅仍归属原购买账号，新账号添加同一设备不能继续使用原云存储（来源：Camera_FAQ_Knowledge_Base.md#chunk181）。
- 需向 FAE 提供：设备型号、用户现象截图、添加设备时的报错截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 账号绑定的手机号/邮箱不能直接更换 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk24` | B |
| 更换方法：删除当前账号全部设备 → 用新手机号/邮箱注册新账号 → 重新添加设备 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk24` | B |
| 删除设备后云存储仍归属原购买账号 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk181` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk24` | 编写专家 / 待终审 |

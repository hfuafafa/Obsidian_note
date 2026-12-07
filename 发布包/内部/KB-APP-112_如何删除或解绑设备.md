# 如何删除或解绑设备

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-APP-112 |
| title | 如何删除或解绑设备 |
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
- 不适用：运营商定制机型的解绑（见 [[106-联通定制摄像机如何解绑]]）

## 现象
- 用户想把摄像机从当前账号移除（删除/解绑），例如换手机、换账号或转让设备。

## 终端用户：先做什么
1. 打开 APP，进入该设备的「设置」（来源：Camera_FAQ_Knowledge_Base.md#chunk181）。
2. ⚠️ 此操作会把设备从当前账号移除，之后需要重新添加才能再次查看，执行前请确认。点击「删除设备」→ 确认（来源：Camera_FAQ_Knowledge_Base.md#chunk181）。
3. 删除后若要重新添加，见 [[103-如何添加WiFi摄像机]]。
4. 仍无法删除：联系卖家/客服，并提供设备型号、APP 版本、现象截图。

## B端客户：排查与根因
- 规则：删除设备后，云存储订阅仍归属于购买云存储的账号；用新账号添加同一台设备，不能继续使用已有的云存储（来源：Camera_FAQ_Knowledge_Base.md#chunk181）。
- 规则：一个云存储订阅只能绑定一台摄像机（来源：Camera_FAQ_Knowledge_Base.md#chunk26）。
- 需向 FAE 提供：设备型号、APP 版本、删除时的报错截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 删除路径：设备设置 → 删除设备 → 确认 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk181` | B |
| 删除后云存储仍归属购买账号，新账号添加同一设备不能继续使用 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk181` | B |
| 一个云存储订阅只能绑定一台摄像机 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk26` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk181`、`#chunk26` | 编写专家 / 待终审 |

# 购买云存储后没有云录像

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REC-014 |
| title | 购买云存储后没有云录像 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 严重 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（已购买云存储的 WiFi / 4G 摄像机）
- 固件：any
- 不适用：本地 SD 卡不录像（见 [[004-摄像机不录像]]）；套餐有效期问题（见 [[018-云存储有效期与到期后录像去向]]）

## 现象
- 已付费购买云存储，但云回放中没有录像或没有上传。

## 终端用户：先做什么
1. 确认云录像开关已打开：APP → 设备设置 → 存储设置 → 云服务管理 → 云录像开关。（来源：Camera_FAQ_Knowledge_Base.md#chunk42）
2. 若套餐为移动触发型云录像，需开启智能侦测（移动侦测），否则不会产生云录像；开启方法见 [[001-如何开启或关闭移动侦测与人形侦测]]。（来源：Camera_FAQ_Knowledge_Base.md#chunk42）
3. 检查摄像机网络连接是否正常。（来源：Camera_FAQ_Knowledge_Base.md#chunk42）
4. 确认云存储套餐已成功激活（购买或兑换后是否显示生效）。（来源：Camera_FAQ_Knowledge_Base.md#chunk42）
5. 仍无法解决：联系卖家或客服，并提供型号、固件版本、云存储页面截图、云服务管理页截图。

## B端客户：排查与根因
- 常见原因一：APP 中「云录像开关」未打开，路径为设备设置 → 存储设置 → 云服务管理 → 云录像开关。（来源：Camera_FAQ_Knowledge_Base.md#chunk42）
- 常见原因二：移动触发型云录像依赖智能侦测，未开启智能侦测则无录像上传。（来源：Camera_FAQ_Knowledge_Base.md#chunk42）
- 常见原因三：设备网络不通；常见原因四：套餐未成功激活。（来源：Camera_FAQ_Knowledge_Base.md#chunk42）
- 开通云存储不会关闭本地 SD 卡录像，两者可同时工作，可用于交叉判断是否为单纯的上传问题。（来源：Camera_FAQ_Knowledge_Base.md#chunk53）
- 需向 FAE 提供：型号、固件版本、设备 ID、云存储订单状态截图、云服务管理页截图、问题时间段。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 云录像开关路径；移动型云录像需开启智能侦测；检查网络；确认套餐激活 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk42` | B |
| 云存储不关闭本地 SD 卡录像 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk53` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk42 翻译重组，引用 #chunk53 的说明 | #chunk42 #chunk53 | 编写专家 / 待终审 |

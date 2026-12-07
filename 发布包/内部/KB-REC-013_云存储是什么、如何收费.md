# 云存储是什么、如何收费

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REC-013 |
| title | 云存储是什么、如何收费 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（原库说明仅 WiFi 与 4G 摄像机支持云存储）
- 固件：any
- 不适用：购买后不生效（见 [[014-购买云存储后没有云录像]]）；套餐参数（见 [[015-如何购买云存储]]）

## 现象
- 用户询问云存储是什么、是否免费、与 SD 卡录像有什么区别。

## 终端用户：先做什么
1. 了解收费模式：云存储属于付费增值服务，不是摄像机的基础功能；免费使用时支持 SD 卡本地录像和实时预览。（来源：Camera_FAQ_Knowledge_Base.md#chunk41）
2. 了解云存储的作用：开通后，录像会自动上传到云端。（来源：Camera_FAQ_Knowledge_Base.md#chunk43）
3. 云存储的录像类型分两种：移动触发型——检测到移动时上传；全天连续型——全天录制并上传。（来源：Camera_FAQ_Knowledge_Base.md#chunk43）
4. 原文列出的云存储相对 SD 卡的优势：全天连续的实时云端监控；设备损坏或 SD 卡被取走后录像仍在；存储空间不限；高速回放；屏蔽第三方广告。（来源：Camera_FAQ_Knowledge_Base.md#chunk43）
5. 需要购买时参考 [[015-如何购买云存储]]；资费口径以官方商城为准。

## B端客户：排查与根因
- 云存储为付费增值服务；免费版只包含 SD 卡本地录像与实时预览。（来源：Camera_FAQ_Knowledge_Base.md#chunk41）
- 云存储分为「移动触发」与「全天连续」两种录像类型。（来源：Camera_FAQ_Knowledge_Base.md#chunk43）
- 原文优势列表中「存储空间不限」「屏蔽第三方广告」两条表述可疑，含义待核实。（来源：Camera_FAQ_Knowledge_Base.md#chunk43）
- 原库说明只有 WiFi 与 4G 摄像机支持云存储。（来源：Camera_FAQ_Knowledge_Base.md#chunk44）
- 需向 FAE 提供：型号、联网方式（WiFi / 4G）。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 云存储为付费增值服务；免费版支持 SD 卡本地录像与实时预览 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk41` | B |
| 云存储定义、两种录像类型、相对 SD 卡的优势列表 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk43` | B（优势列表部分表述可疑，待核实） |
| 仅 WiFi 与 4G 摄像机支持云存储 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk44` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk41 #chunk43 合并翻译重组，补充 #chunk44 的适用机型说明；未写任何价格 | #chunk41 #chunk43 #chunk44 | 编写专家 / 待终审 |

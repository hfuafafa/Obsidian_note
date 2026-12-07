# 下载或注册 APP 时被要求填写信用卡信息

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-APP-122 |
| title | 下载或注册 APP 时被要求填写信用卡信息 |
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

## 现象
- 用户在下载或注册 APP 时，页面要求填写信用卡（银行卡）信息。

## 终端用户：先做什么
1. 知道规则：官方 APP 的下载和注册都不需要信用卡信息（来源：Camera_FAQ_Knowledge_Base.md#chunk227）。
2. 核对下载渠道：官方 APP 应从 Apple App Store、Google Play 等官方应用商店获取，或扫描产品包装盒/说明书上的二维码下载（来源：Camera_FAQ_Knowledge_Base.md#chunk227）。
3. 若是在网页或广告中下载的，可能是点了广告或下载了非官方 APP，请删除后按第 2 步重新下载（来源：Camera_FAQ_Knowledge_Base.md#chunk227）。
4. 说明：只有在 APP 内购买云存储、流量套餐等增值服务时才需要付款信息（来源：Camera_FAQ_Knowledge_Base.md#chunk227）。
5. 已填写信用卡信息并产生扣费：联系发卡银行处理，并联系卖家/客服说明情况。
6. 仍有疑问：联系卖家/客服，并提供手机型号、下载来源截图、提示页面截图（不要提供卡号等支付信息）。

## B端客户：排查与根因
- 根因概述：官方 APP 下载与注册不需要信用卡信息；出现该要求通常是点击了广告或安装了非官方 APP（来源：Camera_FAQ_Knowledge_Base.md#chunk227）。
- 话术要点：引导用户扫描产品包装盒或说明书上的二维码下载官方 APP；信用卡信息只在 APP 内购买云存储、流量套餐等时使用（来源：Camera_FAQ_Knowledge_Base.md#chunk227）。
- 需向 FAE 提供（仅当官方 APP 本身出现该提示时）：APP 版本、下载来源、提示页面截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 官方 APP 下载与注册不需要信用卡信息 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk227` | B |
| 出现该要求可能是点了广告或下载了非官方 APP；应扫描包装盒/说明书二维码下载 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk227` | B |
| 信用卡信息仅在 APP 内购买云存储、流量套餐等时使用 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk227` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk227` | 编写专家 / 待终审 |

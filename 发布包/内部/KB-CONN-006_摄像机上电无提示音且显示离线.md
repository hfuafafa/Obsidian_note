# 摄像机上电无提示音且显示离线

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-CONN-006 |
| title | 摄像机上电无提示音且显示离线 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 严重 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用
- 固件：不限
- 不适用：无

## 现象
摄像机通电后没有自检提示音，APP 中显示离线。

## 终端用户：先做什么
1. ⚠️ 此操作会清除摄像机的网络配置，复位后需要重新配网，执行前请确认。复位设备，观察设备自检时是否有提示音（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk7）。
2. 若复位后仍无提示音，更换一个电源适配器，重启设备后听是否有提示音（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk7）。
3. 若以上两步都没有提示音，可判断为硬件问题，需要联系卖家返修；请提供 <型号、固件版本、电源适配器规格、现象视频>。

## B端客户：排查与根因
- 排查顺序：复位后听自检提示音；更换电源适配器后重启听提示音（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk7）。
- 返修判定：复位和更换电源适配器后均无提示音，判为硬件问题，走返修（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk7）。
- 需向 FAE 提供：<型号、固件版本、电源适配器规格、上电现象视频>。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 复位听自检提示音 → 换电源适配器重启听提示音 → 均无则判硬件问题返修 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk7` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk7 翻译重组 | 百炼原库镜像 chunk7 | 编写专家 / 待终审 |

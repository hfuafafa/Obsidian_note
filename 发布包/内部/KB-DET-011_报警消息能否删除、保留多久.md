# 报警消息能否删除、保留多久

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-DET-011 |
| title | 报警消息能否删除、保留多久 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用
- 固件：any
- 不适用：删除 SD 卡录像（见 [[010-如何删除SD卡上的录像]]）；删除云端录像（见 [[011-如何删除云存储录像]]）

## 现象
- 用户想删除 APP 报警消息列表中的某条消息或其附带的视频，或询问消息能保留多久。

## 终端用户：先做什么
1. 了解规则：APP 中的报警推送消息无法手动删除，会在 3 天后自动清除。（来源：Camera_FAQ_Knowledge_Base.md#chunk80）
2. 通过报警推送收到的视频也无法在 APP 中删除，同样在 3 天后自动删除。（来源：Camera_FAQ_Knowledge_Base.md#chunk76）
3. 如需长期保存某段录像，请在 3 天内从回放中下载到手机（见 [[007-如何下载录像到手机]]）。

## B端客户：排查与根因
- 报警推送消息：不可手动删除，3 天后自动清除。（来源：Camera_FAQ_Knowledge_Base.md#chunk80）
- 报警推送附带的视频：不可通过 APP 删除，3 天后自动删除。（来源：Camera_FAQ_Knowledge_Base.md#chunk76）
- 可疑表述：原库在「报警消息保留策略」下附有一张表，写「APP 报警消息 10 秒 / 云存储录像 30 秒」，数值与「保留 3 天」的口径不一致，疑为报警视频片段时长而非保留时长，待核实。（来源：Camera_FAQ_Knowledge_Base.md#chunk80）
- 需向 FAE 提供：型号、APP 版本、报警消息列表截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 报警推送消息不可手动删除，3 天后自动清除；附表「APP 报警消息 10 秒 / 云存储录像 30 秒」 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk80` | B（附表含义不明，待核实） |
| 报警推送视频不可在 APP 删除，3 天后自动删除 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk76` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk80 与 #chunk76 中报警消息部分合并翻译重组 | #chunk76 #chunk80 | 编写专家 / 待终审 |

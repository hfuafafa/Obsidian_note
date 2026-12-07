# 如何删除 SD 卡上的录像

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REC-010 |
| title | 如何删除 SD 卡上的录像 |
| models | 通用 |
| firmware | any |
| audience | 终端用户 |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（录像保存在摄像机本地 SD 卡上的情况）
- 固件：any
- 不适用：删除云端录像（见 [[011-如何删除云存储录像]]）；删除报警消息（见 [[011-报警消息能否删除、保留多久]]）

## 现象
- 用户想删除摄像机 SD 卡上的部分或全部录像。

## 终端用户：先做什么
⚠️ 以下删除与格式化操作会永久丢失对应录像，执行前请确认。

1. 在 APP 中删除：打开 APP → 点右下角「我」→「相册」→ 点右上角「编辑」→ 勾选要删除的视频 → 删除。（来源：Camera_FAQ_Knowledge_Base.md#chunk34，#chunk76）
2. 在电脑上删除：断电后取出 SD 卡，用读卡器接到电脑，直接删除视频文件。（来源：Camera_FAQ_Knowledge_Base.md#chunk34，#chunk76）
3. 清空全部录像：在 APP 中格式化 SD 卡，路径为设备设置 → 存储设置 → SD 卡管理 → 格式化。（来源：Camera_FAQ_Knowledge_Base.md#chunk33，#chunk34）

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| APP「相册 → 编辑」删除；取出卡在电脑删除；格式化可一次清空 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk34` | B |
| APP「我 → 相册 → 右上角编辑」删除本地卡录像 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk76` | B |
| 格式化路径 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk33` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk34 与 #chunk76 中本地卡部分合并翻译重组 | #chunk33 #chunk34 #chunk76 | 编写专家 / 待终审 |

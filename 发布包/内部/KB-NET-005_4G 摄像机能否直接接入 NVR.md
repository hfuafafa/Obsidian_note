# 4G 摄像机能否直接接入 NVR

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NET-005 |
| title | 4G 摄像机能否直接接入 NVR |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：4G 摄像机；通用 NVR
- 固件：any
- 不适用：WiFi 摄像机接入 NVR（见 [[002-NVR如何连接网络（有线与无线）]]）

## 现象
用户询问 4G 摄像机能否像 WiFi 摄像机一样直接添加到 NVR 上。

## B端客户：排查与根因
- 结论对照表（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk153）：

  | 场景 | 是否支持 | 原因 |
  |------|---------|------|
  | 4G 摄像机 → 云服务器 → APP | 是 | 标准云端交互方式 |
  | 4G 摄像机 → NVR（直连局域网） | 否 | 4G 经基站分配动态 IP，无法进入 NVR 所在的有线/WiFi 局域网 |

- 选型建议：需要 NVR 本地录像的项目，摄像机应选用 WiFi 或有线机型。
- 需向 FAE 提供（有 4G + NVR 需求时）：项目需求、型号。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 4G 摄像机可走云服务器到 APP；不能直连 NVR，因 4G 为基站动态 IP 无法进入 NVR 局域网 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk153` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk153 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk153 | 编写专家 / 待终审 |

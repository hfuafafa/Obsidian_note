# NVR 如何连接网络（有线与无线）

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-002 |
| title | NVR 如何连接网络（有线与无线） |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR（含有线、无线机型，新 UI 与旧 UI）
- 固件：any
- 不适用：无线 NVR 配对无线摄像机失败（见 [[003-无线NVR配对无线摄像机失败]]）

## 现象
用户不知道 NVR 应如何接入网络，或 NVR 联网后搜索/添加不到摄像机。

## B端客户：排查与根因
- 有线接入：用网线把 NVR 接到路由器（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk118）。
- 无线接入：新 UI 的无线 NVR 默认为 WiFi 连接，旧 UI 的无线 NVR 默认为有线连接；进入「系统设置」→「网络设置」配置（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk118）。

  | UI 版本 | 默认连接方式 |
  |---------|-------------|
  | 新 UI | WiFi |
  | 旧 UI | 有线 |

- 根因概述：无线 NVR 通过 WiFi 连接路由器后，可以 discovery 并添加同一局域网内（有线或无线）的摄像机；但如果 NVR 本身是 WiFi 联网，则无法添加同样通过 WiFi 接入路由器的摄像机（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk118）。
- 根因概述：不论摄像机是有线还是无线接到路由器，只要 NVR 是通过网线接到路由器，就可以添加；只要 NVR 是通过无线接到路由器，就不能添加（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk130）。此条与 chunk118 前半句「可添加同一局域网内有线或无线摄像机」的范围表述不一致，待核实。
- 排查方法：NVR 添加不到摄像机时，先确认 NVR 自身是有线还是 WiFi 联网；WiFi 联网的 NVR 改为网线接路由器后再搜索添加。
- 需向 FAE 提供：NVR 型号、UI 版本、固件版本、NVR 联网方式、摄像机接入方式。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 有线：网线接路由器；无线：新 UI 默认 WiFi、旧 UI 默认有线；系统设置 → 网络设置配置 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk118` | B |
| NVR 经 WiFi 联网时无法添加同样经 WiFi 接入路由器的摄像机 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk118` | B |
| NVR 有线接路由器即可添加有线或无线摄像机；NVR 无线接路由器则不能添加 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk130` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk118、chunk130 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk118 | 编写专家 / 待终审 |

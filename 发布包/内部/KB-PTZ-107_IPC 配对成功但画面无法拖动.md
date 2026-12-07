# IPC 配对成功但画面无法拖动

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PTZ-107 |
| title | IPC 配对成功但画面无法拖动 |
| models | 通用 |
| firmware | any |
| audience | B端客户、FAE |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 IPC（与 NVR 配对使用）
- 固件：any
- 不适用：云台转动角度异常（见 [[105-6寸云台摄像机转动角度异常]]）

## 现象
IPC 已配对成功，但在预览中无法拖动画面（云台不受控）。

## B端客户：排查与根因
- 根因概述：原文将现象归因于 IPC 的有线 IP 与配对后分配的 172.20.14.x 网段冲突，要求把有线 IP 改到非 172.20.14.x 网段（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk84）。⚠️ 原文「Paired but Cannot Scroll Image」含义不够明确，翻译按「配对后画面无法拖动」处理，待核实。
- 排查步骤（方法一）：
  1. 用网线把 IPC 直接接到电脑，把电脑网卡 IP 改为 192.168.1.X（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk84）。
  2. 在电脑浏览器登录 IPC 的 IP 地址，进入「设置」→「网络设置」→「本地访问设置」（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk84）。
  3. 把有线 IP 地址改为非 172.20.14.x 网段，保存（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk84）。
  4. 对 IPC 重新配对（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk84）。
- 排查步骤（方法二）：⚠️ 此操作会清除 IPC 的全部配置（WiFi、密码等），执行前请确认——将 IPC 恢复出厂设置后重新配对（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk84）。
- 需向 FAE 提供：IPC 与 NVR 型号、固件版本、IPC 配对前后的 IP 地址、配对方式。

## FAE：技术排查
> 内部信息，禁止外发。

- 判定依据：配对后 IPC 的 IP 由 192.168.1.x 变为 172.20.14.x（见 [[003-无线NVR配对无线摄像机失败]] 中同一机制），若 IPC 原有线 IP 已处于 172.20.14.x 网段则可能与配对分配的地址冲突（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk84）。
- 对策：按 B 端步骤改网段或恢复出厂后重配；仍无法拖动时收集上述信息升级处理。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| IPC 直连电脑、网卡改 192.168.1.X、网页登录改有线 IP 为非 172.20.14.x 网段后重配对；或恢复出厂后重配对 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk84` | B |
| 原文标题与步骤对应关系不清，原文表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk84` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk84 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk84 | 编写专家 / 待终审 |

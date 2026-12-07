# 无线 NVR 配对无线摄像机失败

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-003 |
| title | 无线 NVR 配对无线摄像机失败 |
| models | 通用 |
| firmware | any |
| audience | B端客户、FAE |
| severity | 严重 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：无线 NVR 与配套无线 IPC
- 固件：any
- 不适用：NVR 联网方式导致无法添加（见 [[002-NVR如何连接网络（有线与无线）]]）

## 现象
无线 NVR 搜索或配对无线摄像机时失败，配对后无画面。

## B端客户：排查与根因
- 带网口的无线 IPC：
  1. 用网线把 IPC 直接接到 NVR（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124）。
  2. 在「视频管理」中搜索 IPC 的有线 IP（默认 192.168.1.x），点击「配对」添加（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124）。
  3. 配对成功后 IP 会变为 172.20.14.x（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124）。
  4. 若不成功：⚠️ 此操作会清除 IPC 全部配置，执行前请确认——将 IPC 恢复出厂设置后重试（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124）。
- 不带网口的无线 IPC：在 NVR 上右键 →「无线添加」发起配对（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124）。
- 无线 NVR 联网失败时的检查项：
  - WiFi 名称最好为英文；密码不能含特殊字符，长度不宜过长，一般 8-10 位最佳（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124）。
  - 连接成功后点击「详情」，查看 NVR 获取的无线 IP 是否为路由器网段；若不是，手动把 IP 改为同一网段（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124）。
  - 无线 WiFi 必须是 2.4G 才能搜索到；WiFi 必须设置密码，无密码的共享 WiFi 无法连接（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124）。
- 无线 NVR 设备无法使用：在「网络设置」→「无线设置」中查看 BSSID 与 ESSID 是否有信息，没有则为无线模块故障（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk125）。
- 返修判定：「无线设置」中 BSSID、ESSID 均无信息的，按原文口径判为无线模块故障，走返修。
- 需向 FAE 提供：NVR 与 IPC 型号、固件版本、WiFi 名称/密码规则、NVR 无线设置页截图（含 BSSID/ESSID 是否为空）。

## FAE：技术排查
> 内部信息，禁止外发。

- 判定依据：配对成功后 IPC 有线 IP 由 192.168.1.x 切换为 172.20.14.x；若 IPC 原有线 IP 落在 172.20.14.x 网段会出现冲突（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124）。
- 判定依据：无线设置页 BSSID/ESSID 为空 → 无线模块未识别（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk125）。
- 对策：按 B 端步骤排除 WiFi 规则与网段问题；无线模块故障走返修。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 带网口 IPC：网线直连 NVR，视频管理搜索 192.168.1.x 配对，成功后变 172.20.14.x；失败则恢复出厂重试 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124` | B |
| 不带网口 IPC：NVR 右键 → 无线添加 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124` | B |
| WiFi 名称英文、密码 8-10 位无特殊字符、2.4G、必须加密；连接后核对无线 IP 网段 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124` | B |
| 无线设置中 BSSID/ESSID 无信息 → 无线模块故障 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk125` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk124、chunk125 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk124 | 编写专家 / 待终审 |

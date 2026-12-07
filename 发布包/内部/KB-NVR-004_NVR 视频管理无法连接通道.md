# NVR 视频管理无法连接通道

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-004 |
| title | NVR 视频管理无法连接通道 |
| models | 通用 |
| firmware | any |
| audience | B端客户、FAE |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR 与 IPC
- 固件：any
- 不适用：认证失败提示（见 [[010-NVR通道提示IPC认证失败或无画面]]）；编码不支持提示（见 [[006-添加设备后提示编码格式不支持]]）

## 现象
在 NVR「视频管理」中添加通道时提示连接失败，通道无法添加或显示离线。

## B端客户：排查与根因
- 根因概述（原文标题「NVR 离线时无法添加」）：NVR 使用无线上网卡上网时，连接摄像机会影响远程预览；无线上网与无线局域网（供配对摄像机使用）在同一块主板上的机型，两者会相互影响（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk129）。原文为机翻，表述不清，待核实。
- 排查步骤：
  1. 删除连接失败的通道，重新搜索摄像机 IP 是否能搜到；通过网络工具 ping 摄像机 IP，看能否 ping 通（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk129）。
  2. 检查摄像机网线是否未插好，重新插拔网线；排除交换机口问题，更换交换机口测试；更换网线测试（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk129）。
  3. 检查摄像机供电是否正常，摄像机尾线口指示灯是否亮（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk129）。
  4. 原文第 4 点：「连接三路摄像机需通过电脑进入摄像机网页修改编码格式和分辨率」——原文表述不清，待核实（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk129）。
- 返修判定：更换网线、交换机口后仍 ping 不通且摄像机指示灯不亮，判为摄像机硬件或供电问题。
- 需向 FAE 提供：NVR 与 IPC 型号、固件版本、摄像机 IP 与 ping 结果、指示灯状态、交换机型号。

## FAE：技术排查
> 内部信息，禁止外发。

- 判定依据：ping 通但添加失败 → 查 IPC 连接数、编码格式与认证（见 [[010-NVR通道提示IPC认证失败或无画面]]、[[006-添加设备后提示编码格式不支持]]）；ping 不通 → 查网线、交换机口、供电（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk129）。
- 对策：按上述分支处理后仍失败，收集信息升级处理。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 无线上网卡联网会影响摄像机连接；无线 WAN 与无线 LAN 同板时相互影响（原文机翻） | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk129` | B |
| 删除通道重搜、ping IP、重插网线/换交换机口/换线、查供电与指示灯 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk129` | B |
| 「三路摄像机需改编码格式与分辨率」一句原文表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk129` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk129 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk129 | 编写专家 / 待终审 |

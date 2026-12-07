# NVR 本地大屏预览卡顿

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-IMG-014 |
| title | NVR 本地大屏预览卡顿 |
| models | 通用 |
| firmware | any |
| audience | B端客户、FAE |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR 及其接入的 IPC；LP 套包
- 固件：any
- 不适用：远程（APP 端）高清模式卡顿（见 [[011-6寸云台摄像机远程高清模式卡顿]]）

## 现象
IPC 接入 NVR 后，在 NVR 本地大屏上预览多路画面时出现卡顿、延迟；远程预览可能正常。

## B端客户：排查与根因
- 根因概述：NVR 预览策略默认为「均衡」，在网络延迟较大时会表现为卡顿；改为「实时」或「流畅」可改善（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98）。
- 预览策略含义：自适应——NVR 根据网络环境在实时、均衡、平滑之间动态调整；实时——网络延迟小时预览延迟更小；平滑——网络延迟大时改善卡顿；均衡——介于实时与平滑之间（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk145）。原文同时使用「Smooth」与「Equalized」，与「平滑/均衡」对应关系待核实。
- 排查步骤：
  1. 用 IPC 搜索工具单独查看 IPC 实时画面是否卡顿，判断问题在 IPC 侧还是 NVR 侧（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98）。
  2. 在 NVR 上进入「视频管理」→「编辑通道」，将预览策略由默认「均衡」改为「实时」或「平滑」，观察是否仍卡顿（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98）。
  3. 升级 NVR 或 IPC 固件到新版本（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98）。
  4. 检查交换机到主机之间的网线，排除接触不良或网线故障（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98）。
  5. 在通道编码设置中降低主、子码流的码率值和分辨率（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98）。
  6. 接入设备数量多时，更换千兆交换机和六类网线（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98）。
  7. 最后一步：⚠️ 此操作会清除 IPC 与 NVR 的全部配置（含通道、网络设置），执行前请确认——将 IPC 和 NVR 恢复出厂设置后重新连接（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98）。
- 需向 FAE 提供：NVR 与 IPC 型号、固件版本、接入路数、码流设置、交换机型号、现象录屏。

## FAE：技术排查
> 内部信息，禁止外发。

- 判定依据：单路 IPC 用搜索工具直连预览正常、NVR 本地多路预览卡顿，则优先怀疑 NVR 解码能力或交换机/网线带宽；单路直连也卡顿则查 IPC 码流与固件（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98）。
- 对策：按 B 端排查顺序逐项排除，仍无法解决时收集上述信息升级处理。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| IPC 接 NVR 大屏卡顿的七步排查：搜索工具看单路、改预览策略、升级固件、查网线、降码流分辨率、换千兆交换机与六类线、恢复出厂重连 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98` | B |
| 预览策略四种模式的含义 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk145` | B |
| 原文 chunk98 语句为机翻，部分条目（网线距离、主副码流）表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk98、chunk145 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk98 | 编写专家 / 待终审 |

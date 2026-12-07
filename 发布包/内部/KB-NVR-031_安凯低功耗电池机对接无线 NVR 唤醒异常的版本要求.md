# 安凯低功耗电池机对接无线 NVR 唤醒异常的版本要求

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-031 |
| title | 安凯低功耗电池机对接无线 NVR 唤醒异常的版本要求 |
| models | 通用 |
| firmware | any |
| audience | B端客户、FAE |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：安凯低功耗电池机；无线 NVR G4S-3、G4H；7 寸屏套包 T8204-3W
- 固件：电池机 v3.6.66 及以上；G4S-3/G4H v3.1.6.0 及以上；T8204-3W v3.1.8.2 及以上
- 不适用：非安凯方案的电池机；4G 摄像机接入 NVR（见 [[005-4G摄像机能否直接接入NVR]]）

## 现象
低功耗电池机接入无线 NVR 后唤不醒、唤醒后出图卡顿或回放异常。

## B端客户：排查与根因
- 版本要求（原文）（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk175）：

  | 设备 | 最低版本 | 原文给出的当前最新版本 |
  |------|---------|----------------------|
  | 安凯电池机 | v3.6.66 及以上 | B3 3.6.70；B4 4.0.8.6 |
  | G4S-3、G4H | v3.1.6.0 及以上 | 3.5.2.0 |
  | T8204-3W 7 寸屏 | v3.1.8.2 及以上 | 3.2.0.0 |

- 原文注明：上述均为量产主板正式发布的版本（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk175）。
- 原文注明：使用低版本对接安凯低功耗电池机，会出现唤不醒、唤醒出图卡顿、回放异常等问题（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk175）。
- 原文另注明：某方案的 7 寸屏机型不支持（原文名称已按规范隐去，待核实）（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk175）。
- 需向 FAE 提供：电池机与 NVR 型号、双方固件版本、NVR 硬件方案、现象描述。

## FAE：技术排查
> 内部信息，禁止外发。

- 判定依据：双方固件均不低于上表最低版本仍异常 → 排查 NVR 硬件方案是否属于原文注明「不支持」的 7 寸屏机型（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk175）。
- 对策：升级到不低于最低版本；属于不支持方案的机型更换 NVR 硬件。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 电池机 ≥ v3.6.66（最新 B3 3.6.70 / B4 4.0.8.6）；G4S-3/G4H ≥ v3.1.6.0（最新 3.5.2.0）；T8204-3W ≥ v3.1.8.2（最新 3.2.0.0） | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk175` | B |
| 低版本对接会唤不醒、出图卡顿、回放异常 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk175` | B |
| 原文写某方案的 7 寸屏不支持，方案名称已隐去，对应机型待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk175` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk175 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk175 | 编写专家 / 待终审 |

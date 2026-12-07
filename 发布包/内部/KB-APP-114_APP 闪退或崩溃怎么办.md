# APP 闪退或崩溃怎么办

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-APP-114 |
| title | APP 闪退或崩溃怎么办 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（与摄像机型号无关）
- 固件：any
- 不适用：APP 能打开但设备离线/无画面（不属于闪退）

## 现象
- 打开 APP 或在 APP 内操作时直接退出到手机桌面（闪退、崩溃）。

## 终端用户：先做什么
1. 在手机应用商店中把 APP 更新到最新版本（来源：Camera_FAQ_Knowledge_Base.md#chunk207）。
2. 仍闪退：卸载 APP 后重新安装（来源：Camera_FAQ_Knowledge_Base.md#chunk207）。
3. 仍闪退：联系卖家/客服/技术支持，并提供手机型号、手机系统版本、APP 版本、闪退时的操作步骤。
4. iPhone 用户可自行提供崩溃日志：设置 → 隐私与安全性 → 分析与改进 → 分析数据 → 找到以 `eseecloud` 开头的文件（`.ips` 文件）（来源：Camera_FAQ_Knowledge_Base.md#chunk207）。

## B端客户：排查与根因
- 根因概述：原库未给出闪退的具体根因，处理顺序为「更新 APP → 卸载重装 → 收集崩溃日志给技术支持」（来源：Camera_FAQ_Knowledge_Base.md#chunk207）。
- Android 崩溃日志位置：文件管理 → 内部存储 → `Android/data/com.generalcomp.luowice/crash`（来源：Camera_FAQ_Knowledge_Base.md#chunk207）。
- 原库另一处写法：在文件管理 → 内部存储 → `Android/data/` 下找到 `com.generalcomp.paisan` 或 `com.juanvision.EseeNetProj` 目录下的 `crash` 文件夹，进入 Android 文件夹后点右上角「压缩」，把压缩包发给技术支持（来源：Camera_FAQ_Knowledge_Base.md#chunk207）。
- iOS 崩溃日志位置：设置 → 隐私与安全性 → 分析与改进 → 分析数据 → 以 `eseecloud` 开头的 `.ips` 文件（来源：Camera_FAQ_Knowledge_Base.md#chunk207）。
- 原文表述不清，待核实：同一切片内出现了三个不同的包名目录（`com.generalcomp.luowice`、`com.generalcomp.paisan`、`com.juanvision.EseeNetProj`），原库未说明各自对应哪个 APP 版本。
- 需向 FAE 提供：手机型号、手机系统版本、APP 版本、复现步骤、上述路径下的崩溃日志文件。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 处理顺序：更新 APP → 卸载重装 → 提供崩溃日志给技术支持 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk207` | B |
| iOS 日志路径：设置 → 隐私与安全性 → 分析与改进 → 分析数据 → `eseecloud*.ips` | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk207` | B |
| Android 日志路径：`Android/data/com.generalcomp.luowice/crash` | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk207` | B |
| 另一处写法：`Android/data/com.generalcomp.paisan`、`Android/data/com.juanvision.EseeNetProj` 下的 `crash`，压缩后发给技术支持；包名不统一，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk207` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk207` | 编写专家 / 待终审 |

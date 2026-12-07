---
description: R2 知识库结构——目录、文件命名、知识 ID、frontmatter 必填字段与取值。新建或修改 知识库/ 下任何文档前必读。
alwaysApply: true
---

# R2 · 知识库结构、命名与 frontmatter

## R2.1 目录结构（MUST）

```
知识库/
├── 00-总览/                 首页、证据分级、回答规范、通用排障流程、术语与型号速查
├── 01-配网与添加设备/        SET
├── 02-离线与掉线/            CONN
├── 03-不开机与异常重启/      BOOT
├── 04-无图像与图像异常/      IMG
├── 05-电源电池与功耗/        PWR
├── 06-录像存储与回放/        REC
├── 07-智能侦测告警与推送/    DET
├── 08-云台按键与音频/        PTZ
├── 09-4G与SIM卡/             NET
├── 10-NVR与套包/             NVR
├── 11-产测配置与升级/        MFG
├── 12-APP与账号/             APP
├── 13-规格参数速查/          SPEC
├── 14-售后流程与返修/        RMA
├── 15-FAE案例库/             CASE（一案例一卡）
├── 16-冲突与待核实台账.md    单文件
└── 99-模板/                  模板（不发布）
```

## R2.2 文件与 ID 命名（MUST）

| 对象 | 规则 | 示例 |
|------|------|------|
| 问题卡文件名 | `<三位序号>-<问题现象>.md`，序号在目录内连续 | `01-WiFi摄像机配网失败.md` |
| 知识 ID | `KB-<类码>-<三位序号>`，全局唯一，写入 frontmatter `id` | `KB-SET-001` |
| 案例卡文件名 | `<日期>-<型号或通称>-<现象简述>.md` | `20261128-天健B4-Q-W6A-开机蓝灯常亮无提示音.md` → 已脱敏见 R1.4 |
| 类码 | SET CONN BOOT IMG PWR REC DET PTZ NET NVR MFG APP SPEC RMA CASE REF | — |

## R2.3 frontmatter（MUST，缺任一必填字段即不得发布）

```yaml
---
id: KB-CONN-003
title: APP 显示离线但能听到现场声音、无画面
category: 02-离线与掉线
audience: [终端用户, B端客户, FAE]        # 可见对象，多选；只写实际包含该层内容的对象
severity: 严重                            # 严重 / 重要 / 普通
status: 已核实                            # 已核实 / 待核实 / 冲突待裁决
evidence_level: A                         # A / B / C / D，定义见 R3.2
evidence:                                 # 逐条列出，可追溯到文件或切片号
  - 工作记录/11.28/海外终端--自研整机--.md
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13
models: [B4-Q-W6A]                        # 适用型号；通用写 [通用]
firmware: 6.9.30.0                        # 不限写 any
updated: 2026-12-07
tags: [离线, 4G, 弱网]
---
```

| 编号 | 规则 | 禁止 |
|------|------|------|
| R2.4 | 每篇文档必须以上述 frontmatter 开头（YAML，`---` 包裹） | ❌ 禁止无 frontmatter 的正文进入 `知识库/`（`99-模板/` 除外） |
| R2.5 | `id` 全局唯一，由 `scripts/bailian_sync.py check` 校验 | ❌ 禁止复用或跳号 |
| R2.6 | `audience` 只能取 `终端用户 / B端客户 / FAE` | ❌ 禁止自造受众名 |
| R2.7 | `status` 与 `evidence_level` 必须满足：`已核实` ⇒ 等级 A 或 B 且 `evidence` 非空；等级 D 只能是 `待核实` | ❌ 禁止把经验推测标成「已核实」 |
| R2.8 | 正文一级标题 = `title`；二级标题固定顺序：`适用范围` → `现象` → `终端用户：先做什么` → `B端客户：排查与根因` → `FAE：技术排查` → `根因与对策` → `来源与证据` → `变更记录`（没有内容的层可省略整节，但顺序不得打乱） | ❌ 禁止把 FAE 调试命令写进「终端用户」小节 |
| R2.9 | 文件保存为 UTF-8（无 BOM）、LF 换行、简体中文 | ❌ 禁止 GBK / UTF-16 |

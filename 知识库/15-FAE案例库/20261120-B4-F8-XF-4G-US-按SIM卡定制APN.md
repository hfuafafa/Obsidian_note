---
id: KB-CASE-003
title: 4G 美版机型按 SIM 卡定制 APN（america.bics）
category: 15-FAE案例库
audience: [B端客户]
severity: 重要
status: 已核实
evidence_level: B
evidence:
  - 工作记录/11.20/旭峰--B4-F8-XF-4G-US--.md
  - APNLIST.json
models: [B4-F8-XF-4G-US]
firmware: 5.6.0.4
updated: 2026-12-07
tags: [4G, APN, ICCID, SIM卡]
---

# 4G 美版机型按 SIM 卡定制 APN（america.bics）

> 特定运营商 SIM 卡（ICCID 前缀 893204）需要专用 APN 才能上网；做法是在固件的 APN 列表（`APNLIST.json`）中按 ICCID 前缀新增 APN，由客户在目标地区插卡验证。

## 适用范围

- 型号：B4-F8-XF-4G-US（客户定制 4G 美版）
- 固件：基于 5.6.0.4 新增 APN
- SIM 卡：ICCID 前缀 `893204`，记录中标注 `MCC/MNC:20809`（位数疑有笔误，见台账）

## 现象

客户在目标地区插入该运营商 SIM 卡后设备无法上网，需要为该卡定制 APN `america.bics`。

## 排查过程

| 步骤 | 动作 | 结果 | 结论 |
|------|------|------|------|
| 1 | 在 `APNLIST.json` 中为 ICCID 前缀 `893204` 增加 APN `america.bics` | 产出修改后的配置与产测配置包 | 完成定制 |
| 2 | 客户在国内用同一固件、同一设备、同前缀 ICCID 的两张 SIM 卡验证 | 2 台设备读取到的 APN 不一致 | 异常 |
| 3 | 插入 TF 卡抓日志对比 | 日志显示两台读取的 APN 不同 | 需继续定位 |
| 4 | 将两张 SIM 卡在两台设备间交换 | 恢复正常 | 与 SIM 卡个体有关 |

## 根因

- 定制本身：该运营商卡需要 APN `america.bics`（来源：工作记录/11.20/旭峰--B4-F8-XF-4G-US--.md）。
- 「同前缀 ICCID 的两张卡 APN 不一致」的原因**尚未定位**，原记录中「交换回来后现象如何」客户未反馈（见台账 CF-010）。

## 对策与验证

1. B 端客户：在目标地区插入对应 SIM 卡后检查设备能否上网。
2. FAE：若同批卡片 APN 不一致，插入 TF 卡抓日志对比两台设备读取到的 APN，再做 SIM 卡交叉交换验证。
3. 验证方式：让客户在对应地区插卡后上网。

## 可复用的经验

- APN 按 ICCID 前缀匹配；排查 APN 问题时「日志对比 + SIM 卡交叉交换」是有效手段。
- APN 列表的内容参见仓库根目录 `APNLIST.json`（结构：ICCID 前缀 → 子前缀 → APN 列表）。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| 需定制 APN `america.bics`，ICCID 前缀 893204 | `工作记录/11.20/旭峰--B4-F8-XF-4G-US--.md` | B |
| APN 列表结构 | `APNLIST.json` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版：由 FAE 工作记录整理 | 工作记录/11.20 | 知识库编写专家 / 待终审 |

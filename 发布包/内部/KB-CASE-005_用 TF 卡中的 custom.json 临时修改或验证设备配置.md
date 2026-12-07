# 用 TF 卡中的 custom.json 临时修改或验证设备配置

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-CASE-005 |
| title | 用 TF 卡中的 custom.json 临时修改或验证设备配置 |
| models | 通用 |
| firmware | any |
| audience | FAE |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 需要临时修改或验证设备参数（MCU 配置、按键、LED 等）的自研整机。

> 内部信息，禁止外发。

## 现象
需要在不重新走产测流程的情况下，临时修改或验证某台设备的配置。

## 操作步骤
1. 确认设备里有没有 TF 卡：
   ```bash
   ls /mnt/tf/
   ```
   有目录才放得进去。
2. 把定制文件放到 TF 卡：
   ```bash
   put custom.json /mnt/tf/
   ```
3. 重启设备触发定制：
   ```bash
   reboot
   ```
4. 验证：
   ```bash
   cat /etc/jffs2/json/System.json
   cat /etc/jffs2/mcu_oem.json
   ```

## 可复用的经验
- `custom.json` 的字段结构示例见仓库根目录 `custom.json`（含 `MCUConfig`、`WorkMode`、`KeyLed`、按键行为 `keyCustom`、指示灯 `ledCustom` 等）。
- 修改后必须重启才会触发定制。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| TF 卡放 custom.json + 重启触发定制；验证命令 | `工作记录/11.25/临时修改或验证配置.md` | B |
| 配置文件结构 | `custom.json` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版：由 FAE 工作记录整理 | 工作记录/11.25 | 知识库编写专家 / 待终审 |

# 修改设备默认配置项示例（将「仅人形录制」默认关闭）

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-MFG-802 |
| title | 修改设备默认配置项示例（将「仅人形录制」默认关闭） |
| models | 通用 |
| firmware | any |
| audience | FAE |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 需要把某个 APP 功能开关的出厂默认值改为关闭的自研整机。

> 内部信息，禁止外发。

## 现象
需求：将设备「仅人形录像」功能默认关闭。

## FAE：技术排查
修改指令：
```bash
app_cmd.sh Config set $.System.WorkMode.IndoorMode true
app_cmd.sh Config set $.Product.Default.System/WorkMode/IndoorMode true
```

核查指令：
```bash
grep -n -i IndoorMode /etc/jffs2/json/System.json
grep -n -i "System/WorkMode/IndoorMode" /etc/jffs2/odm/product.json
```

## 可复用的经验
- 修改默认值要同时改「系统配置」（`System.json`）和「产品默认配置」（`product.json`）两处，改完用 `grep` 核对。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 修改与核查指令 | `工作记录/12.1/app上仅人形录制功能需要改为默认关闭.md` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版：由 FAE 工作记录整理 | 工作记录/12.1 | 知识库编写专家 / 待终审 |

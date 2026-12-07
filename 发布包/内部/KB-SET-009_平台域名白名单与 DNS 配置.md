# 平台域名白名单与 DNS 配置

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-SET-009 |
| title | 平台域名白名单与 DNS 配置 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用
- 固件：不限
- 适用场景：客户网络有防火墙或路由器访问控制，设备无法连接平台

## 现象
客户内网有防火墙/路由器访问控制，设备或平台对接无法连通。

## B端客户：排查与根因
- 需在防火墙/路由器白名单中放行以下域名，以保证 P2P 与云服务连通（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk10）：

| 域名模式 | 协议 |
|------|------|
| `*.dvr163.com` | HTTP / HTTPS |
| `*.aliyuncs.com` | HTTP / HTTPS |
| `*.e-seenet.com` | HTTP / HTTPS |
| `*.kp2p.dvr163.com` | HTTP |

- 白名单的备用 DNS 服务器 IP：`47.74.237.147`（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk10）。
- 需向 FAE 提供：<型号、固件版本、网络拓扑说明、防火墙策略截图>。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 四组需放行的域名及协议 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk10` | B |
| 备用 DNS 服务器 IP `47.74.237.147` | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk10` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk10 翻译重组 | 百炼原库镜像 chunk10 | 编写专家 / 待终审 |

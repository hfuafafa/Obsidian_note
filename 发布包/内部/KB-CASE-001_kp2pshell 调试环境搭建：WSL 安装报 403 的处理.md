# kp2pshell 调试环境搭建：WSL 安装报 403 的处理

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-CASE-001 |
| title | kp2pshell 调试环境搭建：WSL 安装报 403 的处理 |
| models | 通用 |
| firmware | any |
| audience | FAE |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 新装的 Windows 10 / Windows 11 电脑，首次搭建 kp2pshell 调试环境。

## 现象
两台新电脑（Win10 / Win11）执行 `wsl --install` 都提示「无法安装 显示 wsl --install 已禁止(403)」。

## 排查过程
| 步骤 | 动作 | 结果 | 结论 |
|------|------|------|------|
| 1 | 执行 `wsl --install` | 提示已禁止(403) | 默认下载通道被拦截 |
| 2 | 执行 `wsl --install --web-download` | 成功下载并安装 WSL 3.0.5，启用 VirtualMachinePlatform | 有效，需重启生效 |

## 根因
默认安装通道在该网络环境下被禁止，改用 Web 下载通道可绕开。（来源：工作记录/11.16/kp2pshell环境搭建.md）

## 对策与验证
1. 以管理员身份打开终端，执行：
   ```bash
   wsl --install --web-download
   ```
2. 安装完成后**重启电脑**，更改才会生效。
3. 重启后按 kp2pshell 工具挂载文档继续配置（原文附带 `kp2pshell工具挂载.doc`，见来源目录 `11.16/attachments/`）。

## 可复用的经验
- 新电脑搭环境遇到 WSL 403，直接用 `--web-download`，不要反复重试默认命令。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 403 现象与 `--web-download` 解决 | `工作记录/11.16/kp2pshell环境搭建.md` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版：由 FAE 工作记录整理 | 工作记录/11.16 | 知识库编写专家 / 待终审 |

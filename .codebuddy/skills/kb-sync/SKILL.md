---
name: kb-sync
description: 知识库同步流水线（技术工程师 + 技术架构师）。当用户要求「拉取/同步百炼知识库」「发布/推送到百炼」「检查知识库能否发布」「生成发布包」「新增数据来源」时使用。只读命令可直接执行；任何云端写操作必须先获得用户批准。
---

# 技能：知识库同步（流水线 A）

> 规则：`.codebuddy/rules/50-bailian-sync.md`（R5）、`90-workflow-gates.md`（R6）。角色：`technical-engineer`（执行）、`technical-architect`（评估与复核）。

## 启动判定（必须先输出）

```
Gate：流水线=A，范围=N 个文件，云端写操作=有/无，待用户确认项={…}
```

## 标准步骤

1. **S0 影响评估**（架构师）：是否新增来源、百炼接口/字段是否变化、是否触及 R5.3。
2. **S1 脚本实现**（工程师）：仅改 `scripts/bailian_sync.py`；不新增 `requests` 以外的依赖。
3. **S2 本地验证**（按顺序，全部退出码 0）：
   ```bash
   python scripts/bailian_sync.py list
   python scripts/bailian_sync.py pull
   python scripts/bailian_sync.py check
   python scripts/bailian_sync.py build
   ```
   Windows 终端若中文乱码，先执行 `set PYTHONIOENCODING=utf-8`（PowerShell：`$env:PYTHONIOENCODING="utf-8"`）。
4. **S3 批准**（用户）：展示 scope / 索引名 / 文件数，等待明确同意。
5. **S4 发布**（工程师）：
   ```bash
   python scripts/bailian_sync.py push --scope 对外            # dry-run，只打印
   python scripts/bailian_sync.py push --scope 对外 --execute  # 用户批准后
   python scripts/bailian_sync.py smoke <新索引ID>
   ```
6. **S5 复核**（架构师）：索引配置与 R5 一致；`发布包/_release_log.json`、`_smoke.json` 已生成；对外包无 FAE 小节。

## 结果判读

| 现象 | 含义 | 处理 |
|------|------|------|
| `check` ERROR>0 | 存在不得发布的卡片 | 转流水线 B 修正正文，不得改规则绕过 |
| `pull` 退出码 2 | 有文档切片拉取失败 | 查看 `百炼原库镜像/<索引>/_failed.json`，重跑 |
| `retrieve` 命中为空 | 索引仍在解析 | 等待后重试；持续为空则核对文档状态是否 FINISH |
| 鉴权失败 | Key 无效或业务空间不符 | 请用户检查 `config.json`，不要自行更换 Key |

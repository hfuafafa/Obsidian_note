# FAE 问题处理知识库（fae_kb）

把 FAE 工作记录、阿里云百炼现有客服库、硬件参考库整理成一座**中文问题处理知识库**，供 FAE 与客服回答 B 端客户和终端用户的问题。本地仓库（Obsidian 仓库）是唯一事实源，阿里云百炼是发布目标。

## 目录

| 路径 | 用途 |
|------|------|
| `工作记录/` | FAE 原始记录，最高优先级事实来源（只读） |
| `知识库/` | 新知识库正文，按问题现象分 16 个目录，一现象一卡 |
| `百炼原库镜像/` | 现有百炼知识库的本地镜像（切片回拼，只读） |
| `发布包/` | 由知识库生成的发布文件：`对外/`（终端用户 + B 端客户层）、`内部/`（全文） |
| `scripts/bailian_sync.py` | 百炼同步与发布门禁工具 |
| `config.json` | 百炼 API Key（已加入 `.gitignore`，不要提交） |
| `.codebuddy/` | 规则（`rules/`）、角色（`agents/`）、技能（`skills/`）、模板（`templates/`） |

## 常用命令

```bash
python scripts/bailian_sync.py list      # 列出百炼知识索引
python scripts/bailian_sync.py pull      # 镜像现有知识库到本地
python scripts/bailian_sync.py check     # 发布前门禁
python scripts/bailian_sync.py build     # 生成 发布包/
python scripts/bailian_sync.py push --scope 对外            # 预演，不上传
python scripts/bailian_sync.py push --scope 对外 --execute  # 上传并新建索引（需确认后执行）
python scripts/bailian_sync.py smoke <索引ID>               # 检索冒烟
```

Windows 终端中文乱码时先设置 `PYTHONIOENCODING=utf-8`。

## 工作方式

- **知识库同步**：技术工程师 + 技术架构师，见 `.codebuddy/skills/kb-sync/SKILL.md`。
- **知识库整理**：硬件产品经理 + 知识库编写专家 + 技术经理，见 `.codebuddy/skills/kb-curate/SKILL.md`。
- 规则索引：`.codebuddy/rules/00-core.md`。事实冲突以 FAE 工作记录为准，冲突登记在 `知识库/16-冲突与待核实台账.md`。

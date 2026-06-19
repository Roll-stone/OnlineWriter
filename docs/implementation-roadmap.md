# OnlineWriter 复刻路线图

## 总原则

OnlineWriter 采用 clean-room 复刻：

- 学习 OpenWrite 的产品思路和系统边界。
- 不复制源项目代码、样例小说、参考文本。
- 每个阶段先写测试，再实现最小可用功能。
- 每完成一个阶段就提交到 `Roll-stone/OnlineWriter`。

## Phase 0：项目起点

目标：建立仓库约定和复刻边界。

交付：

- README。
- OpenWrite 架构解剖文档。
- OnlineWriter 复刻路线图。
- Python 包骨架。
- 最小 smoke test。

验收：

- `python -m pytest` 能发现并执行基础测试。
- 文档说明许可证边界和复刻策略。

## Phase 1：CLI 与项目初始化

目标：先做一个不依赖 LLM 的小说项目管理器。

命令：

- `onlinewriter init <novel_id>`
- `onlinewriter status`
- `onlinewriter sync --check`
- `onlinewriter sync`

数据结构：

- `novel_config.yaml`
- `data/novels/{novel_id}/src/outline.md`
- `data/novels/{novel_id}/src/story/background.md`
- `data/novels/{novel_id}/src/story/foundation.md`
- `data/novels/{novel_id}/src/characters/`
- `data/novels/{novel_id}/src/world/`
- `data/novels/{novel_id}/data/workflows/book_state.yaml`

验收：

- 初始化后目录完整。
- `status` 能读取当前 novel。
- sync check 能报告派生缓存状态。

## Phase 2：大纲解析与派生缓存

目标：实现长篇小说大纲的可解析真源。

能力：

- Markdown 大纲解析。
- 篇/节/章层级模型。
- 章节 ID、标题、目标字数、戏剧位置、内容焦点、涉及角色、涉及设定。
- `src/outline.md` -> `data/hierarchy.yaml`。

验收：

- 用 fixture 覆盖 1 篇、2 节、5 章。
- 修改 `src/outline.md` 后 `sync --check` 能发现陈旧缓存。
- 同步后 hierarchy 与大纲一致。

## Phase 3：人物、世界观与真相文件

目标：把“确认版设定”和“运行态事实”分开。

能力：

- TOML front matter + Markdown 文档解析。
- 人物文档同步成角色卡。
- 世界规则、术语、时间线、实体文档读取。
- `current_state.md`、`ledger.md`、`relationships.md` 真相文件管理。

验收：

- 人物文档可解析、可同步。
- 真相文件不存在时可创建默认文件。
- 世界实体可按 ID 查询。

## Phase 4：上下文组装

目标：生成章节写作 packet。

能力：

- 大纲窗口。
- 当前章节目标。
- 上一章正文。
- 相关人物文档。
- 相关世界实体。
- 真相文件。
- 风格文件。
- Markdown 和 JSON 两种输出。

命令：

- `onlinewriter context <chapter_id> --show`
- `onlinewriter assemble <chapter_id> --format markdown|json`

验收：

- packet 不依赖 LLM。
- 缺少资料时给出清晰占位或诊断。
- 输出稳定，适合快照测试。

## Phase 5：LLM 适配层

目标：接入模型但不污染业务逻辑。

能力：

- OpenAI-compatible chat。
- OpenAI-compatible tool calling。
- Anthropic 可后置。
- 环境变量配置。
- fake client 测试。

环境变量：

- `LLM_API_KEY`
- `LLM_PROVIDER`
- `LLM_MODEL`
- `LLM_BASE_URL`
- `LLM_TEMPERATURE`
- `LLM_MAX_TOKENS`

验收：

- 无 key 时 CLI 给出友好错误。
- 单元测试不访问真实网络。
- tool calling 消息格式有回归测试。

## Phase 6：ReAct Agent 内核

目标：实现可测试的工具调用循环。

能力：

- ToolDefinition。
- ToolCall。
- ToolResult。
- 工具注册。
- 最大轮数控制。
- 工具错误回填。

验收：

- fake LLM 能连续触发多个工具。
- 缺少参数时返回结构化错误。
- 达到 max turns 时有明确结果。

## Phase 7：Goethe 规划 Agent

目标：实现长会话规划入口。

能力：

- session state。
- 灵感记录。
- 灵感摘要。
- 基础设定草案。
- 角色草案。
- 大纲草案。
- handoff readiness 检查。

命令：

- `onlinewriter goethe`

验收：

- 能恢复上一轮会话摘要。
- 资产不足时拒绝 handoff 并列出缺项。
- 资产满足时生成 handoff manifest。

## Phase 8：Dante 写作 Agent

目标：实现正文推进入口。

能力：

- 读取 handoff。
- 章节 preflight。
- 委派章节写作。
- 委派章节审查。
- 更新 book state。

命令：

- `onlinewriter dante`
- `onlinewriter write next`
- `onlinewriter write ch_001`
- `onlinewriter review ch_001`

验收：

- 无大纲时不能写章。
- 写章前能生成 packet。
- 章节输出保存到 `data/manuscript/arc_*/ch_*.md`。

## Phase 9：风格与来源包

目标：支持用户提供参考文本，并抽取可用风格资产。

能力：

- source pack 目录。
- 文本切块。
- 风格抽取。
- 设定抽取。
- manifest 合成。
- composed style 输出。

命令：

- `onlinewriter style extract <source_id> --source <file>`
- `onlinewriter setting extract <source_id> --source <file>`
- `onlinewriter source review <source_id>`
- `onlinewriter source promote <source_id> --target all`

验收：

- 不保存未授权大段原文到仓库。
- source pack 可审阅、可晋升。
- writer packet 能读取合成风格。

## Phase 10：质量、CI 和发布

目标：让项目可以长期维护。

能力：

- pytest。
- ruff。
- mypy。
- GitHub Actions。
- 示例小说 fixture。
- 用户手册。

验收：

- CI 通过。
- README 能让新用户跑通最小流程。
- 每个核心命令都有测试。

## 下一步执行顺序

1. 完成 Phase 0 提交。
2. 实现 Phase 1 的 `onlinewriter init/status/sync --check`。
3. 为 Phase 2 设计大纲 fixture 和解析模型。
4. 每个 phase 完成后在 GitHub 打 tag 或 milestone。

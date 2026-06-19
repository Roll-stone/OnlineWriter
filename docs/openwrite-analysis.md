# OpenWrite 架构解剖

分析对象：`LiPu-jpg/Openwrite`，默认分支 `main`，版本标识 `5.4.0`。

## 项目定位

OpenWrite 是一个面向长篇小说创作的 Python CLI/Agent 系统。它不是网页编辑器，也不是单次 prompt 模板，而是把“建书、规划、写章、审查、状态结算、风格抽取、上下文组装”放进同一条持续生产线。

日常主入口是：

- `openwrite goethe`：长期规划 Agent，负责灵感汇总、设定、人物、大纲和交接。
- `openwrite dante`：长期正文 Agent，负责章节推进、预检、写作、审查和状态结算。

高级入口包括 `init`、`sync`、`write`、`multi-write`、`review`、`context`、`assemble`、`style`、`setting`、`source`、`radar`、`status`、`doctor`。

## 核心设计

### 1. 单一真源与派生缓存

`data/novels/{novel_id}/src/` 是人工和 AI 共同确认的真源：

- `src/outline.md`
- `src/story/background.md`
- `src/story/foundation.md`
- `src/characters/*.md`
- `src/world/*.md`
- `src/world/entities/*.md`

`data/novels/{novel_id}/data/` 是运行态、缓存和生成物：

- `hierarchy.yaml`
- `characters/cards/*.yaml`
- `planning/*.md`
- `manuscript/arc_*/ch_*.md`
- `world/current_state.md`
- `world/ledger.md`
- `world/relationships.md`
- `workflows/book_state.yaml`
- `workflows/wf_ch_*.yaml`
- `style/fingerprint.yaml`
- `style/composed.md`
- `sources/{source_id}/...`

关键原则：`src/` 可人工编辑，`data/` 多数文件由系统生成或维护。

### 2. 同步链路

`tools/source_sync.py` 判断 `src/` 是否比派生缓存更新，并在运行时读取前自动同步：

- `src/outline.md` -> `data/hierarchy.yaml`
- `src/characters/*.md` -> `data/characters/cards/*.yaml`

如果自动同步后仍然陈旧，则抛错，提示用户先运行 `openwrite sync --check`。

### 3. 上下文组装

写作前会生成 canonical packet，而不是简单拼 prompt。

主要模块：

- `tools/context_builder.py`：生成传统写作上下文，含大纲窗口、角色、伏笔、风格、世界规则、近期正文。
- `tools/chapter_assembler.py`：生成 V2 章节组装包，含角色职责提示词、故事背景、历史篇梗概、当前篇节梗概、上一章、真相文件、人物文档、风格文档、概念文档和 Agent 权限矩阵。

### 4. Agent 与工具调用

基础循环在 `tools/agent/react.py`：

1. 构建 system prompt 和工具定义。
2. 调用 LLM function/tool calling。
3. 执行本地工具。
4. 将工具结果回填给模型。
5. 循环直到模型不再调用工具。

工具分组在 `tools/agent/toolkits.py`：

- Goethe 直接工具：状态、上下文、章节、真相文件、世界查询、关系查询。
- Goethe 动作工具：灵感汇总、基础设定草案、角色草案、大纲草案、风格/设定来源抽取、source pack 审阅/晋升、Dante 交接。
- Dante 直接工具：状态、上下文、章节、真相文件、世界查询、关系查询。
- Dante 动作工具：确认摘要、大纲草案、章节预检、委派写作、委派审查。

### 5. 状态机

书籍状态在 `tools/agent/book_state.py`，阶段包括：

- `discovery`
- `foundation`
- `rolling_outline`
- `chapter_preflight`
- `drafting`
- `review_and_revise`
- `settlement`
- `milestone_review`

Dante 启动时会读取 `book_state.yaml` 和 session state，生成恢复提示，让长会话能继续上次工作。

### 6. 写作与审查

`WriterAgent` 使用两阶段写作：

1. 创意写作。
2. 状态结算：抽取本章客观事实，合并到真相文件。

中间还有低成本规则验证，例如 AI 痕迹、后置验证和状态一致性检查。

`ReviewerAgent` 负责多维审查，包括 OOC、时间线、设定冲突、伏笔、节奏、风格、AI 痕迹、世界规则和关系动态等。

### 7. LLM 适配

`tools/llm/client.py` 把 OpenAI、Anthropic 和自定义兼容端点包成统一接口，支持：

- 普通 chat。
- function/tool calling。
- OpenAI Chat API。
- OpenAI Responses API。
- Anthropic Messages API。
- 流式输出。
- 兼容端点 base URL 归一化。

## 测试资产

源项目有约 403 个测试函数，覆盖：

- CLI。
- 大纲解析和同步。
- 上下文组装。
- 状态机。
- ReAct 工具调用。
- Goethe/Dante session。
- 标准样例项目。
- LLM 客户端。

这说明复刻时不能只写功能，还要先把行为边界测试化。

## 复刻注意事项

- 源项目没有明确许可证：不得直接复制源码和参考小说文本。
- 源项目包含长篇参考文本，可能涉及版权：OnlineWriter 不纳入这些文本。
- 先复刻数据结构和无 LLM 能力，再复刻 Agent。
- LLM 相关功能必须用 fake client 测试，避免测试依赖真实 API key。
- 中文内容和 TOML front matter 是核心数据格式，必须在测试里覆盖编码和解析。

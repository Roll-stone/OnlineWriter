# OnlineWriter

基于热门网文作家协作风格开展蒸馏工作，辅助开展自己的网文创作。

本仓库将按“功能等价、自主实现”的方式复刻并扩展 `LiPu-jpg/Openwrite` 的核心思路：长篇小说不是一次 prompt，而是一条包含规划、设定、滚动大纲、上下文组装、章节写作、审查和状态结算的长期生产线。

## 复刻边界

源项目当前没有明确开源许可证，因此 OnlineWriter 不直接复制其代码、样例小说或参考文本。我们会学习它的产品结构、数据流和测试边界，然后用自己的模块命名、实现细节、文档和测试重新实现。

## 第一阶段目标

- 建立 Python CLI 项目骨架。
- 固化小说项目目录规范：`src/` 作为人工确认真源，`data/` 作为运行态和派生缓存。
- 先实现无需 LLM 的基础能力：`init`、`status`、`sync`、大纲解析、角色卡同步。
- 再接入 LLM、ReAct 工具调用、Goethe 规划会话、Dante 写作会话和审查流水线。

## 当前文档

- [OpenWrite 架构解剖](docs/openwrite-analysis.md)
- [OnlineWriter 复刻路线图](docs/implementation-roadmap.md)

# Agent Workflow

## 任务开始

先确认用户想要的结果，再确认当前仓库状态。读取根级 `AGENTS.md`、目标目录 README、调用方和相关测试。
对于外部系统、时效信息、价格、规范、模型能力或用户明确要求调研的内容，使用可靠的一手资料进行核验。

把任务写成四项短清单。

- 目标结果
- 不变量和边界
- 影响范围
- 可检查的完成条件

## Skill 阶段表

每一步都有明确目标。agent 应先完成当前阶段，再进入下一阶段。没有命中条件的 skill 不加载。

| 阶段 | 要做什么 | 使用的 skill | 目标和产出 |
| --- | --- | --- | --- |
| 1. 接收任务 | 确认结果、边界、影响范围、完成条件，查看工作区状态 | `agentic-workflow` | 一份短任务记录和不变量清单 |
| 2. 建立上下文 | 读取根 `AGENTS.md`、目标目录 README、调用方、配置和相关测试 | `agentic-workflow` | 从入口到输出的调用链 |
| 3. 设计接口 | 只有在模块设计或重构确实发生时，确定模块接口、seam、adapter 和测试面 | `codebase-design` | 小接口、职责边界和可测试的设计决定 |
| 4. 固化领域 | 只有领域词汇、不变量、GLOSSARY 或 ADR 发生变化时，更新模型和决策 | `domain-modeling` | 术语、不变量、ADR 或明确的“不改模型”决定 |
| 5. 外部调查 | 需要版本、官方能力、论文或外部事实时查一手来源并记录日期 | `research` | 可追溯的研究笔记和不确定性 |
| 6. 选择实现方式 | 读取用户规格和现有约束，拆出最小变更 | `implement` 或 `implement-spec` | 实现范围、任务依赖和完成条件 |
| 7. 先写测试 | 新行为、缺陷修复或集成边界先定义公开接口测试 | `tdd` | 能在原问题上失败、修复后通过的测试 |
| 8. 修改代码 | 在 `src/` 中实现，入口只做配置和编排，保持恢复和失败语义 | `code-review-style-guide` | 可读、可维护、类型明确的实现 |
| 9. 调试异常 | 出现失败、慢、错误率高或行为不一致时建立最小反馈环 | `diagnosing-bugs` | 复现、根因、修复和回归证据 |
| 10. 文档化 | 修改 agent 指令、README 或中文技术文档时按受众和文档类型组织 | `writing-for-agents`，中文文档再加 `chinese-doc-writing` | 单一事实源、可导航、可验证的文档 |
| 11. 验证 | 先运行便宜检查，再运行聚焦测试、集成测试和真实样本 | `agentic-workflow`、`code-review-style-guide` | 命令、结果、未执行项和剩余风险 |
| 12. 审查 | 以固定点为基准，分别检查规范和规格，按严重度报告 | `code-review` | findings 优先的审查结果 |
| 13. 准备交付 | 汇总 diff、验证证据、风险和 PR 内容 | `pr` | 可直接提交的 PR 描述和合并风险 |

### 默认路由

普通功能任务使用 `agentic-workflow → implement → tdd → code-review-style-guide → code-review → pr`。

缺陷任务使用 `agentic-workflow → diagnosing-bugs → tdd → code-review-style-guide → code-review → pr`。

调研驱动任务使用 `agentic-workflow → research → implement`，只有产生代码变更时才继续加载 `tdd`、`code-review-style-guide`、`code-review` 和 `pr`。

规范或文档任务使用 `agentic-workflow → writing-for-agents`，中文内容再加载 `chinese-doc-writing`。文档任务不应自动加载实现和测试 skill。

### Matt Pocock skill 的使用边界

Matt Pocock skill 是工具箱，不是每次任务的固定清单。`implement-spec` 依赖外部 spec 和 tickets，本仓库没有这两项时不得调用。`setup-matt-pocock-skills` 只用于首次配置 issue tracker 和领域文档，本仓库已有本地规则时不得重复运行。`research`、`domain-modeling`、`codebase-design` 和 `diagnosing-bugs` 都必须由任务信号触发。

## 修改前

检查工作区是否有用户改动。不要重置、覆盖或删除与当前任务无关的文件。
建立从入口到输出的调用链，记录数据格式、缓存键、并发边界和失败语义。

## 实现中

先处理阻塞关键路径，同时把独立的调查、文档或测试准备工作并行化。
优先沿用现有框架和边界。新增抽象必须减少真实复杂度，不能只为了形式统一。
每个长期运行步骤都要有可观察进度、稳定任务标识、重试边界、断点状态和最终汇总。

## 验证

验证顺序从便宜到昂贵。

1. 语法、格式和静态检查
2. 单元测试和回归测试
3. 关键模块集成测试
4. 小规模真实样本
5. 完整任务或性能测试

验证失败后继续处理不依赖该失败的工作。修复后重跑受影响的验证，不把一次成功的局部测试扩大解释成全局正确。

## 交付

最终说明改动、验证、未验证项、主动采用的假设和已知限制。
如果产生了服务、缓存、临时文件或后台进程，明确它们的状态和清理结果。

## Completion Gate

任务只有在以下条件同时满足时才算完成。

- 目标行为在入口可用。
- 相关测试通过，或未通过项有明确原因。
- 数据和配置边界已记录。
- 文档和索引能到达新增内容。
- 运行产物、临时文件和后台资源状态明确。

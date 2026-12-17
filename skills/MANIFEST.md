# Skill Manifest

本文件记录仓库内置 skill 的来源和维护方式。

## Vendored skills

### Default path

这些 skill 构成普通代码任务的默认路径。只有命中对应任务条件时才加载。

| Skill | 来源 | 版本标识 | 何时使用 | 目标 |
| --- | --- | --- | --- | --- |
| `agentic-workflow` | 本仓库 | 0.1 | 每个任务 | 路由、阶段门、上下文和交付证据 |
| `code-review-style-guide` | 本地 coding-agent skill | 当前工作区副本 | 写或改 Python、测试、日志和注释 | P0–P4 风格和机械自查 |
| `implement` | Matt Pocock skills | 1.3.2 | 用户给出明确实现目标 | 完成功能、测试和验证 |
| `tdd` | Matt Pocock skills | 1.3.2 | 新行为、缺陷修复或集成边界 | 在公开接口建立有效测试 |
| `code-review` | Matt Pocock skills | 1.3.2 | 变更完成、准备合并或用户要求 review | 分离规范轴和规格轴审查 |
| `pr` | Matt Pocock skills | 1.3.2 | 准备 PR 描述 | 汇总变更、证据和合并风险 |

### Conditional path

这些 skill 已经内置，但不应无条件加载。

| Skill | 来源 | 版本标识 | 触发条件 | 不适用时的处理 |
| --- | --- | --- | --- | --- |
| `codebase-design` | Matt Pocock skills | 1.3.2 | 需要设计或重构模块接口、seam 或可测试性 | 仅按现有边界实现 |
| `domain-modeling` | Matt Pocock skills | 1.3.2 | 领域词汇、不变量、GLOSSARY 或 ADR 发生变化 | 不新增领域抽象 |
| `diagnosing-bugs` | Matt Pocock skills | 1.3.2 | 报错、失败、性能回归或行为异常 | 普通功能实现不加载 |
| `research` | Matt Pocock skills | 1.3.2 | 需要外部事实、当前版本、官方文档或论文 | 只依据仓库内事实 |
| `writing-for-agents` | Matt Pocock skills | 1.3.2 | 修改 `AGENTS.md`、skill、README 或 agent 文档 | 普通代码修改不加载 |
| `chinese-doc-writing` | 本地中文文档 skill | 当前工作区副本 | 编写或修改中文技术文档 | 英文文档不加载 |
| `implement-spec` | Matt Pocock skills | 1.3.2 | 存在已批准 spec 和可追踪 tickets | 没有 tickets 时使用 `implement` |
| `setup-matt-pocock-skills` | Matt Pocock skills | 1.3.2 | 首次配置 issue tracker、triage 和领域文档 | 本仓库已完成基础配置，不重复运行 |

## Maintenance rules

- 不要直接修改 vendor skill 的内容来适配单个项目。
- 项目专属规则写在根目录 `AGENTS.md`、`docs/` 和目录 README 中。
- 更新 vendor skill 时，记录来源路径、版本、日期和变更原因。
- 如果上游 skill 引用了同目录附属文件，必须整目录同步，不能只复制 `SKILL.md`。
- 不把密钥、用户数据、运行缓存或生成产物放进 `skills/`。

## Dependency policy

skill 是 prompt 和方法文档，不是运行时 Python 依赖。执行某个 skill 所需的工具必须在任务开始时检查，不得把不可用工具伪装成已经执行。

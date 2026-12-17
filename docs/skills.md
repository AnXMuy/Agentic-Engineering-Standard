# Skills for Coding Agents

本仓库将 skill 作为可审计的本地方法依赖。所有任务先读取 [`skills/agentic-workflow/SKILL.md`](../skills/agentic-workflow/SKILL.md)，再按任务路由加载具体 skill。

## Required routing

| 任务 | 必须加载 | 主要产出 |
| --- | --- | --- |
| 理解或重构代码库 | `codebase-design`，涉及领域约束时加 `domain-modeling` | 调用链、接口、seam、边界、不变量 |
| 实现功能 | `implement`、`tdd`、`code-review-style-guide` | 实现、测试、验证结果 |
| 按规格实现 | `implement-spec`、`tdd`、`code-review-style-guide` | 需求覆盖、实现、回归测试 |
| 调试失败或性能回归 | `diagnosing-bugs`、`tdd` | 复现、根因、修复、回归证据 |
| 外部调研 | `research` | 一手来源、日期、结论、不确定性 |
| 编写 agent 规则 | `writing-for-agents` | 短入口、渐进披露、唯一事实源 |
| 编写中文技术文档 | `chinese-doc-writing`，读者是 agent 时加 `writing-for-agents` | 结构清晰、可验证的文档 |
| 审查变更 | `code-review`、`code-review-style-guide` | 按严重度排序的 findings |
| 准备 PR | `pr` | 提交范围、验证证据、PR 描述 |

## Local paths

具体 skill 位于 [`skills/vendor/`](../skills/vendor/)，入口和来源记录见 [`skills/README.md`](../skills/README.md) 与 [`skills/MANIFEST.md`](../skills/MANIFEST.md)。不要假设 agent 能访问原始安装路径。

## Loading rules

- 只加载当前任务需要的 skill。
- 先读取 `SKILL.md`，只有入口明确引用时才读取附属文件。
- 不把 vendor skill 的全文复制到项目规范中。
- skill 的结果必须落到代码、测试、文档、运行记录或明确的未决事项。
- 不能执行的检查必须明确写出原因。

# Skills

本目录是仓库内置的 coding-agent 方法库。clone 后，agent 直接读取这里的 skill，不依赖当前机器的全局安装。

## 使用顺序

1. 先读 [`agentic-workflow/SKILL.md`](agentic-workflow/SKILL.md)。它是总路由 skill，决定本次任务需要哪些方法。
2. 再按任务类型读取 `vendor/` 中的具体 skill。
3. 只加载当前任务需要的 skill 及其被明确引用的附属文件。
4. skill 的结论必须落到代码、测试、文档、运行记录或明确的未决事项中。

## 内置 skill

| Skill | 用途 |
| --- | --- |
| `agentic-workflow` | 总路由、上下文预算、阶段门和交付检查 |
| `writing-for-agents` | 编写 `AGENTS.md`、README 和 agent 可读的项目说明 |
| `codebase-design` | 设计模块接口、seam、adapter、深模块和可测试性 |
| `domain-modeling` | 建立领域词汇、实体、不变量和 ADR |
| `research` | 外部资料调查、来源分级和结论记录 |
| `implement` | 从目标到实现、测试和验证 |
| `implement-spec` | 按明确规格实现并检查需求覆盖 |
| `diagnosing-bugs` | 复现、定位、修复和回归验证 |
| `tdd` | 以测试先行处理新增行为和缺陷 |
| `code-review` | 按规范轴和规格轴审查变更 |
| `pr` | 准备提交、PR 描述和审查材料 |
| `code-review-style-guide` | P0–P4 代码审查和 Python 风格基线 |
| `chinese-doc-writing` | 中文 README、方案、教程和规范文档 |

## 来源和版本

具体来源、复制日期和许可证信息记录在 [`MANIFEST.md`](MANIFEST.md)。vendor 目录中的内容是本仓库的可审计副本。升级时应整体替换对应 skill，并在 manifest 和 CHANGELOG 中记录版本变化。

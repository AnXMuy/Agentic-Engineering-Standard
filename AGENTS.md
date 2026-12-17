# Agentic Engineering Standard

这是一个可以直接开发的项目工作区，也是本仓库规范的最小入口。执行任务时按以下顺序读取信息。

1. 阅读目标目录的 `README.md`。
2. 阅读 [docs/agent-workflow.md](docs/agent-workflow.md)。
3. 先读取 `skills/agentic-workflow/SKILL.md`，再按任务类型读取对应的 `docs/` 文档和 `skills/`。
4. 修改前列出影响范围、风险和完成条件。
5. 修改后执行与风险匹配的检查，并报告未执行的验证。

## 默认规则

- 正确性优先于速度，性能优化必须有基线和回归证据。
- 只修改任务范围内的文件，保留用户已有改动。
- 可复用代码放在 `src/`，可执行入口放在 `scripts/`，测试放在 `tests/`，临时内容放在 `.cache/` 或 `tmp/`。
- 配置默认值只保留一个来源。用户可操作的默认值放在入口配置区，底层代码接收显式参数。
- 外部数据必须记录来源、版本、授权依据和稳定标识。
- 密钥只从环境变量或受控密钥服务读取，不进入代码、日志和提交。
- 任何完成声明都要附带命令、结果或明确的未验证项。

## 代码要求

- Python 使用完整公开类型、具体命名、窄范围异常和格式化工具。
- 注释说明原因、约束或决策依据，不复述代码行为。
- 不使用 `Any`、无必要的 `getattr`、宽泛异常捕获或只调用一次的抽象层。
- 入口负责配置和编排，领域逻辑放在 `src/`。
- 新增行为必须有测试，修复缺陷必须有能复现原问题的回归测试。

完整规则见 [docs/coding-standard.md](docs/coding-standard.md) 和 [CODE_REVIEW.md](CODE_REVIEW.md)。

## Agent skills

每个任务必须先读取 `skills/agentic-workflow/SKILL.md`，再按任务类型加载 `skills/vendor/` 中的具体 skill。任务到 skill 的映射见 `docs/skills.md`，来源和版本见 `skills/MANIFEST.md`。

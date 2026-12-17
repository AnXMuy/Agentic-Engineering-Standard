# Documentation Map

| 文档 | 适用时机 |
| --- | --- |
| [agent-workflow.md](agent-workflow.md) | 每次任务开始、修改过程和交付 |
| [repository-structure.md](repository-structure.md) | 初始化项目、移动文件、增加目录 |
| [coding-standard.md](coding-standard.md) | 编写或重构代码 |
| [testing-and-validation.md](testing-and-validation.md) | 增加功能、修复缺陷、发布结果 |
| [data-and-provenance.md](data-and-provenance.md) | 采集、转换、生成和训练数据 |
| [documentation-standard.md](documentation-standard.md) | 编写 README、方案、运行手册和变更说明 |
| [skills.md](skills.md) | 选择或编写 coding agent skill |
| [operations.md](operations.md) | 长任务、服务、并发、缓存和恢复 |

```mermaid
graph LR
    workflow[Agent workflow] --> structure[Repository structure]
    workflow --> coding[Coding standard]
    coding --> testing[Testing and validation]
    data[Data and provenance] --> testing
    docs[Documentation standard] --> workflow
    skills[Skills] --> workflow
    operations[Operations] --> testing
```

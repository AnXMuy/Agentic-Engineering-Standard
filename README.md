# Agentic Engineering Standard

Agentic Engineering Standard 是一套面向 coding agent 的开源项目规范模板。
它把项目上下文、代码实现、验证、审查、数据来源、文档和运行操作组织成一条可检查的工程路径。

## 目标

- 让 agent 在较少上下文中获得正确的项目约束。
- 让每次修改都有明确的范围、完成条件和验证证据。
- 让代码、数据、临时产物和缓存有稳定的归属。
- 让不同项目可以复用同一套目录、文档和审查习惯。
- 保留人工决策的位置，不把判断伪装成自动化规则。

## 快速开始

这个仓库本身就是开发工作区。clone 后直接在当前目录创建和修改项目代码，不需要复制或展开模板。

1. 阅读根目录 `AGENTS.md` 和 `README.md`。
2. 在 `src/`、`tests/`、`configs/` 和 `docs/` 中建立项目内容。
3. 按任务需要读取 `docs/` 和 `skills/`。
4. 运行 `./scripts/validate_repository` 检查结构、必需文件和文档链接。
5. 用真实项目目标替换本 README 中的占位说明，并保留规范入口。

## 核心文件

- `AGENTS.md` 是 agent 的短入口，只放所有任务都需要知道的规则。
- `docs/` 保存按需读取的完整规范。
- `skills/` 说明不同任务使用哪类 skill，以及如何避免重复加载上下文。
- `checks/` 保存可以机械执行的检查项。
- 根目录本身就是初始化后的工作区，目录结构可以直接承载正式开发。
- `scripts/` 只保存仓库级命令入口。

## 设计原则

规范采用渐进披露。根级指令保持短小，分支相关的规则放在对应文档和目录 README 中。
规则只维护一个权威来源，项目事实由配置、代码和命令输出提供，文档记录原因、边界和操作路径。

## 规范地图

```mermaid
flowchart TD
    A[任务请求] --> B[读取根级 AGENTS]
    B --> C[读取目标目录 README]
    C --> D[建立影响范围]
    D --> E[修改实现与测试]
    E --> F[运行自动检查]
    F --> G[人工审查风险]
    G --> H[记录结果与剩余风险]
```

## 直接开发

```bash
git clone https://github.com/AnXMuy/Agentic-Engineering-Standard.git my-project
cd my-project
./scripts/validate_repository
```

随后直接告诉 coding agent 要实现的目标。agent 会先读取本仓库的 `AGENTS.md`、目标目录 README 和相关文档，再在当前工作区内修改。

## 贡献

请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [CODE_REVIEW.md](CODE_REVIEW.md)。
规范本身也必须经过测试、链接检查和可执行示例验证。

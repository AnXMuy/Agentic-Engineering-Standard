# Scripts

保存用户执行的 Shell 入口、环境设置和仓库级检查命令。

脚本顶部集中维护可操作的默认参数和有效范围。实现逻辑放在 `src/` 或 `tools/`，脚本负责环境、参数和调用。

常用入口如下。

```bash
./scripts/validate_repository
./scripts/project_env.sh
```

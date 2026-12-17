# Data and Provenance

## Required metadata

每个数据源或生成批次至少记录以下字段。

- source name and stable source identifier
- source version or retrieval date
- license and usage basis
- processing version
- language and filtering policy
- original record identifier
- derived record identifier
- transformation and model configuration
- validation status and failure reason

## Stable identifiers

稳定 ID 应由来源、原始记录、版本和处理版本组成，并通过规范化编码生成。
运行时间可以进入审计信息，不能作为唯一记录身份。

## Lifecycle

```mermaid
flowchart LR
    source[Source] --> raw[Raw snapshot]
    raw --> normalized[Normalized data]
    normalized --> generated[Generated or transformed data]
    generated --> validated[Validated release]
    validated --> consumer[Training or application]
```

每一阶段都应有输入清单、输出清单、版本和失败记录。失败任务可以重试，成功记录不应重复生成或覆盖。

## Sensitive material

凭据、个人信息、受限制数据和内部地址使用受控存储。公开仓库只提交必要的 Schema、脱敏样例和处理说明。

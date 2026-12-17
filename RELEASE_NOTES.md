# incake-connectors 1.0.0-rc.5

- Test date rules against the engine in the incake 0.1.0-beta.4 candidate. The seven original rules use protocol 1. Timestamps and other new date patterns require protocol 2.
- 新增时间戳、英文月份和两位年份规则。180 份只读试读配置由应用提供，尚未通过真实账单审核的格式不能用于自动入账。
- Preserve the original offline bundle for protocol 1. When newer mappings are present, the full offline bundle also includes protocol 2. Both use the same signed history.

## 1.0.0-rc.4

- Open [contribute.html](contribute.html) locally to design an export, preview synthetic transactions and download the four proposal files. 在本机制作格式、预览虚构流水并下载四个提案文件。
- The proposal check reads one format with the trusted reader. The reader matches incake 0.1.0-beta.2. 提案按单个格式审核，读取器与 incake 0.1.0-beta.2 一致。
- Reviewed formats can ship as signed updates or an offline bundle. This release contains six fictional examples and no approved bank exports. 经审核的格式可单独签名分发和离线导入。本版提供六个虚构示例，尚无已审核上线的银行格式。

## 1.0.0-rc.3

- Record manual entries from a [three-column table](GUIDE.md#manual). 用中英文三列模板补记交易。
- Keep developer examples separate from reviewed bank formats. The live directory starts empty. 开发样本与正式格式分列，当前没有经审核上线的银行格式。
- Verify an adopted mapping against its original revision and digest, even after a directory change. 目录变化后，仍可按原版本与摘要校验已采用的映射。

## 1.0.0-rc.2

- Convert selected Firefly III v3 and bank2ynab CSV configurations into local drafts. 将部分已有配置转为本地映射草稿。
- Read seven date patterns and headerless files. Keep the original record number. 支持七种日期格式和无表头文件，保留原始逻辑行号。
- Try four new Harbor examples, including a card statement. 新增四份虚构样本，包含信用卡、缺账号列和缺币种列的情形。

[Try the examples](README.md)　[Conversion guide](GUIDE.md#convert)

## 1.0.0-rc.1

Initial CSV reader with two fictional bank exports, an offline preview and a format guide.

首版提供两个虚构银行示例、离线预览及格式教程。

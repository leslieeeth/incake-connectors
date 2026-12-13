# incake CSV connectors · 账单接入工具

**incake desktop downloads will be announced here when available.** The desktop app is licensed separately.

桌面版开放下载时将在此公告。桌面程序单独授权。

[1.0.0-rc.1 · Release notes / 发行说明](RELEASE_NOTES.md) · [MIT License / 许可](LICENSE)

Turn a single-account deposit CSV into statement facts locally. Python 3.12+ and the standard library are enough. No incake installation, network or bank login is needed.

在本地把单账户存款 CSV 转成账单事实。只需 Python 3.12 或更高版本，无需安装主程序、联网或登录银行。

[Add a third format · 新增第三种格式](GUIDE.md) · [Review · 贡献审查](CONTRIBUTING.md) · [Privacy · 隐私](SECURITY.md)

## Try it · 本地试用

Run these commands from the directory containing `check.py`. On Windows, replace `python3` with `py -3.12` if needed.

在 `check.py` 所在目录执行。Windows 可将 `python3` 换成 `py -3.12`。

```sh
python3 -ISB review.py catalog
python3 -ISB verify.py
python3 -ISB check.py check connectors/north-demo
python3 -ISB check.py check connectors/south-demo
python3 -ISB check.py preview connectors/south-demo --file connectors/south-demo/fixtures/sample.csv
```

`check` compares parsed facts with a hand-written expectation. `preview` prints counts, format ID, revision and mapping digest. Add `--show-facts` only with invented data. The output includes account evidence and transaction descriptions.

`check` 对照人工编写的预期结果。默认预览只打印计数、格式编号、版本和映射摘要。`--show-facts` 会输出账户标识和交易摘要，仅用于虚构样本。

| Fictional format · 虚构格式 | What to look for · 核对重点 |
|---|---|
| [North Demo Bank](connectors/north-demo/fixtures/sample.csv) | Signed amounts, duplicate-looking payments, no declared period. 有符号金额，同日同额两笔都保留，未声明账期。 |
| [South Demo Bank](connectors/south-demo/fixtures/sample.csv) | Separate debit and credit, decimal comma, two periods with a gap. 收支分列，逗号小数，1 月 11–19 日未覆盖，后一段零流水。 |

These examples carry no endorsement from a real bank. The [facts schema](facts.schema.json) is a draft. The reader, mappings, documentation and synthetic examples are available under the [MIT License](LICENSE).

两个示例均为虚构，不代表真实银行支持或背书。[事实协议](facts.schema.json)仍为草案，读取器、映射、文档和合成示例均采用 [MIT 许可](LICENSE)。

## Scope · 边界

- Booked movements in one currency only. Use the original amount and direction. Pending records, holdings, currency exchanges, PDFs and executable rules are outside this format.
- 每份文件仅支持一个账户、一种币种的已记账流水。不支持待入账、持仓、换汇、PDF 或可执行规则。
- The reader reports facts. Account ownership, matching, categorization, entries and reports belong to the selected ledger in the app.
- 工具只提取事实。账户归属、匹配、分类、分录和报表由主程序按当前账本处理。


## Contribute · 参与贡献

To propose a format, start with the [offline walkthrough](GUIDE.md). To report a parser problem, describe a synthetic reproduction in Issues. Do not upload real statements, screenshots, logs or private output. For sensitive problems, follow the [security policy](SECURITY.md).

新增格式请从[离线教程](GUIDE.md)开始。普通解析问题可在 Issues 描述合成复现步骤。请勿上传真实账单、截图、日志或私人输出。敏感问题按[安全说明](SECURITY.md)私下反馈。

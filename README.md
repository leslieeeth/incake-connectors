# incake connectors

[Download the toolkit](https://github.com/leslieeeth/incake-connectors/archive/refs/heads/main.zip)　[中文](#中文)　[incake for Mac](https://github.com/leslieeeth/incake)

## Make a bank or credit card format

1. Extract the toolkit and open **[contribute.html](contribute.html)** in a browser. It works offline.
2. Choose the account type and enter public column headings in export order. Use **Ignore** to keep an unused column in its original position. Check how a purchase and a refund appear in the preview.
3. Download the ZIP. Review all four files, extract them into your working copy, then [check the example and propose it](CONTRIBUTING.md).

The form creates fictional transactions. Never upload a statement, screenshot, account number or private preview. For headerless files, period declarations or other layouts, see the [mapping guide](GUIDE.md) and [configuration converter](GUIDE.md#convert).

## Try a format

Python 3.12 or newer, standard library only. This example contains a purchase, a refund and a payment. Supply the billing currency when the export has no currency column.

~~~sh
python3 -ISB check.py check connectors/harbor-card
python3 -ISB check.py preview connectors/harbor-card --file connectors/harbor-card/fixtures/sample.csv --currency USD
~~~

In incake, open **Accounts → Statement formats** to check for updates. The six bundled examples stay out of the [signed directory](https://github.com/leslieeeth/incake-connectors/tree/catalog/v1). [Request a format](https://github.com/leslieeeth/incake-connectors/issues/new?template=format.yml) or [use the manual template](GUIDE.md#manual).

## 中文

[下载工具包](https://github.com/leslieeeth/incake-connectors/archive/refs/heads/main.zip)　[下载 incake](https://github.com/leslieeeth/incake)

1. 解压工具包，在浏览器打开 **[contribute.html](contribute.html)**，可离线使用。
2. 选择存款或信用卡，按照导出顺序填写公开列名。无关列选「忽略」，保留它的位置。对照预览检查消费和退款的正负方向。
3. 下载 ZIP，逐一查看四个文件，解压到项目副本，再[验证并提交格式](CONTRIBUTING.md)。

表单只生成虚构流水。请勿上传账单、截图、账号或私人预览。无表头、带账期声明等格式可参考[映射教程](GUIDE.md)或[配置转换](GUIDE.md#convert)。

用 Python 3.12 或更新版本运行上方两条命令，即可验证信用卡示例并在本机试读。示例包含一笔消费、一笔退款和一笔还款。没有币种列时，需指定结算币种。

在 incake 的「账户 → 账单格式」检查更新。六个虚构示例仅供开发，不进入[签名目录](https://github.com/leslieeeth/incake-connectors/tree/catalog/v1)。找不到合适格式时，可以[建议新格式](https://github.com/leslieeeth/incake-connectors/issues/new?template=format.yml)或使用[手记模板](GUIDE.md#manual)。

[Review and distribution / 审核与发布](PUBLISHING.md)　[Security / 隐私](SECURITY.md)　[MIT](LICENSE)

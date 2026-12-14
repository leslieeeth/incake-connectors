# Contribute a format / 贡献账单格式

Open **[contribute.html](contribute.html)** from an extracted copy. The form supports one UTF-8 header, single-account deposits or credit cards, one currency, and one transaction per row. For other layouts, start with the [four-file guide](GUIDE.md).

在解压后的目录中打开 **[contribute.html](contribute.html)**。表单支持单行表头、UTF-8、单账户、单币种、每行一笔交易的存款或信用卡文件。其他格式可参考[四个文件的教程](GUIDE.md)。

## Check the direction / 核对方向

A purchase of 12.50 and a refund of 5.00 give −7.50. The card example adds a payment of 7.50 to bring the change to zero. If the export shows purchases as positive, choose **Expense +**. For separate columns, use **Debit** and **Credit**. Select **Own account** only for the holder’s identifier. Keep the currency column if one exists.

消费 12.50，退款 5.00，合计净变动 −7.50。信用卡示例另有一笔还款 7.50，净变动归零。原表消费列为正数时选「支出为正」。收支分列时分别选「支出列」和「收入列」。只有持有人本人的账号列才选「本方账号」。存在币种列时请明确选出。

## Check the four files / 核对四个文件

Extract the ZIP into a separate working copy. Review the changes as plain text. Keep only these files under one `connectors/<format-id>/` directory.

把 ZIP 解压到单独的工作副本中。用纯文本逐项检查，提案只涉及一个 `connectors/<格式编号>/` 目录下的四个文件。

| File | Review |
|---|---|
| `manifest.json` | Public names in Chinese and English / 公开的中英文名称 |
| `mapping.json` | Column order, date and amount conventions / 列序、日期、金额规则 |
| `fixtures/sample.csv` | Invented rows and DEMO- identifiers / 自编交易和 DEMO- 开头的标识 |
| `fixtures/expected.json` | Independently checked amounts and dates / 独立核对的金额和日期 |

Replace `maple-deposit` with the chosen ID. Run with Python 3.12+. The preview command below uses the fictional sample. For a private local check, point it to your own file outside the project and choose the account currency. Keep private files and results off GitHub.

将 `maple-deposit` 换成实际编号，用 Python 3.12 或更新版本执行。下面的试读使用虚构样本。本机核对时可以改用项目目录外的自有文件，并指定实际账户币种。私人文件及结果均不提交。

~~~sh
python3 -ISB check.py check connectors/maple-deposit
python3 -ISB check.py preview connectors/maple-deposit --file connectors/maple-deposit/fixtures/sample.csv --currency USD
python3 -ISB review.py proposal .
~~~

## Send a pull request / 提交提案

Fork the repository, put the reviewed files on a new branch and open a pull request against main. Describe the region, institution, export steps, supported product, a successful check and a rejected case. Keep all examples fictional. For a compatible update, increase the revision. Use a new ID for an incompatible variant. Maintainers handle the [review and signed release](PUBLISHING.md).

派生仓库，在新分支加入核对过的文件，向 main 发起拉取请求。说明地区、机构、产品、导出步骤、一个成功样例和一个拒绝样例，只使用虚构数据。兼容更新递增版本，不兼容的格式另起编号。维护者负责[审核、更新目录与签名](PUBLISHING.md)。

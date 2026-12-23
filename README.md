# incake connectors

[中文](#中文)　[Find your bank](#directory)　[Add a format](#contribute)　[Request a format](https://github.com/leslieeeth/incake-connectors/issues/new?template=format.yml)　[Download incake for Mac](https://github.com/leslieeeth/incake/releases/download/v0.1.0-beta.4.3/incake-0.1.0-beta.4.3-macos-arm64.zip)

The [incake desktop app](https://github.com/leslieeeth/incake/blob/main/docs/README.en.md#imports) reads **177 community CSV rules** offline. Find your bank in the app to import a statement. Use this toolkit to describe a new export and test it with fictional transactions.

### Import a bank statement

1. In **Accounts → Add account**, search for your bank. For example, search for `HSBC Singapore` and choose **HSBC Savings Account** for a four-column CSV or **HSBC Credit Card** for a three-column CSV. Use **View example** to compare the columns.
2. Click **Choose first statement** or drop the CSV into the window. Check the account name, month and amounts. Choose the currency if prompted. Click **Add account and import**.
3. Check the transactions in **Month-end close → Review and post**. Next month, drop the CSV on the same account’s row in **Month-end close → Statements and sources**.

**Can’t find your export?** See [PDFs, Wise statements and other sources](https://github.com/leslieeeth/incake/blob/main/docs/README.en.md#imports). To enter transactions using a template, go to **Cash activity → Add from CSV → Download template**. Each batch covers one account, one currency and one month, up to 100 transactions.

## 中文

[查找银行](#directory)　[贡献格式](#contribute)　[申请新格式](https://github.com/leslieeeth/incake-connectors/issues/new?template=format.yml)　[下载 Mac 版](https://github.com/leslieeeth/incake/releases/download/v0.1.0-beta.4.3/incake-0.1.0-beta.4.3-macos-arm64.zip)

[incake 桌面版](https://github.com/leslieeeth/incake#imports)内置 **177 条社区 CSV 规则**，可离线读取。导入账单时直接在应用里搜索银行。想增加一种格式，可以用这里的工具描述导出文件的列和金额规则，再用虚构交易验证。

### 导入银行账单

1. 打开**账户 → 添加账户**，搜索银行。例如，搜索 `新加坡 汇丰`，四列 CSV 选**储蓄账户**，三列 CSV 选**信用卡**。点**查看示例**比对列顺序。
2. 点**选择首份账单**或拖入 CSV，核对账户名称、月份、金额和收支方向。按提示补充币种后，点**添加账户并导入**。
3. 在**月结 → 核对与入账**中检查交易，确认后入账。下个月，在**月结 → 账单与取数**把文件拖到同一账户行。

**找不到匹配的格式？** 先查[银行 PDF、Wise 期间结单和其他来源](https://github.com/leslieeeth/incake#imports)。需要补记时，打开**收支 → 批量补记 → 下载标准表**。每份限一个账户、一个币种、一个月份，最多 100 笔。

<a id="directory"></a>

## CSV layouts by region　按地区查找 CSV 格式

Search by bank or region. Counts refer to import rules. Two Canadian TD rules share one entry, so there are 176 choices. Choose deposit or credit card when prompted. For Wise or TransferWise, use the built-in Wise importer. Existing links remain readable. Check your file against the example in the app, as different accounts and export settings can produce different columns.

按银行或地区查找，表中数字为可导入的规则数。加拿大 TD 的两条规则合并显示，共 176 个选项。请按实际账户选择存款或信用卡。Wise 和 TransferWise 使用内置的 Wise 渠道，原有关联仍可读取。同一家银行的不同账户和导出选项可能对应不同列，请在应用里对照示例选择。

<details>
<summary>File size, encoding and currencies　文件大小、编码与币种</summary>

Each bank CSV can contain one account and up to 4 MiB of data in UTF-8 or Windows-1252. If the file covers multiple months, select the month to import. When the file identifies multiple settlement currencies, incake shows separate totals for each. A foreign purchase price alone does not add a balance in that currency.

每份银行 CSV 限一个账户，最大 4 MiB，支持 UTF-8 和 Windows-1252。跨月账单需选择导入月份。能识别多个结算币种时，系统按币种分别汇总。外币消费的原价不会单独形成账户余额。

</details>

| Region 地区 | CSV | Banks and services 银行与服务 |
| --- | ---: | --- |
| Argentina 阿根廷 (AR) | 1 | Banco Nación |
| Australia 澳大利亚 (AU) | 6 | ANZ, Commonwealth Bank, ING, Macquarie, National Australia Bank |
| Austria 奥地利 (AT) | 8 | easybank, Erste Bank, Raiffeisen |
| Belgium 比利时 (BE) | 9 | Argenta, BNP Paribas Fortis, Crelan, Fintro, ING, KBC, Keytrade Bank |
| Brazil 巴西 (BR) | 5 | Banco do Brasil, Banco Inter, Bradesco, Itaú |
| Canada 加拿大 (CA) | 12 | American Express, Capital One, CIBC, Desjardins, Questrade, Scotiabank, Simplii Financial, Tangerine, TD, Wealthsimple |
| Czechia 捷克 (CZ) | 4 | Air Bank, Poštovní spořitelna, Raiffeisen, Česká spořitelna |
| Denmark 丹麦 (DK) | 4 | Bankernes EDB Central, Danske Bank, Nordea, Portalbank |
| France 法国 (FR) | 2 | Boursorama, Fortuneo |
| Germany 德国 (DE) | 25 | Amazon Visa (LBB), Barclays, Commerzbank, Consorsbank, Deutsche Bank, DKB, flatex, ING, N26, Ostseesparkasse Rostock, Raiffeisenbank Bonn-Rhein-Sieg, Sparkasse Neubrandenburg-Demmin, Sparkasse Rhein-Neckar-Nord, Sparkasse Südholstein, Tomorrow, Volksbank Stuttgart, Volksbank Wildeshauser Geest |
| Greece 希腊 (GR) | 1 | Alpha Bank |
| Hungary 匈牙利 (HU) | 4 | Erste Bank, K&H, OTP |
| India 印度 (IN) | 1 | ICICI Bank |
| Ireland 爱尔兰 (IE) | 8 | AIB, Bank of Ireland, N26, Revolut, Ulster Bank |
| Italy 意大利 (IT) | 3 | BPER, Fineco, RomagnaBanca |
| Mexico 墨西哥 (MX) | 1 | HSBC |
| Netherlands 荷兰 (NL) | 12 | ABN AMRO, American Express, ASN Bank, bunq, bunqDesktop, NIBC, Rabobank, RegioBank, SNS |
| New Zealand 新西兰 (NZ) | 3 | ANZ, Kiwibank, Westpac |
| Norway 挪威 (NO) | 3 | DNB, SpareBank 1 |
| Poland 波兰 (PL) | 6 | Alior Bank, Bank Millennium, Bank Pekao, mBank, PKO BP, Santander |
| Romania 罗马尼亚 (RO) | 1 | BCR |
| Singapore 新加坡 (SG) | 3 | HSBC, POSB |
| Slovakia 斯洛伐克 (SK) | 1 | VÚB |
| South Africa 南非 (ZA) | 2 | FNB, Investec |
| Spain 西班牙 (ES) | 2 | Cajasur, N26 |
| Sweden 瑞典 (SE) | 8 | Länsförsäkringar, Morrow Bank, Nordea, SEB, Sparbanken Tanum, Swedbank |
| Switzerland 瑞士 (CH) | 11 | Credit Suisse, neon, Raiffeisen, Swisscard, UBS, ZKB, ZugerKB |
| United Kingdom 英国 (GB / UK) | 12 | Barclaycard, Barclays, Halifax, John Lewis Partnership Card, Lloyds, Monzo, Revolut, Starling |
| United States 美国 (US) | 14 | Bank of America, Chase, Citi, Fidelity CMA, NC SECU, Payoneer, Schwab Bank, TB Bank, USAA, Wells Fargo |
| No region specified 未标地区 | 5 | Crypto.com, Hibiscus, NETELLER, Personal Capital, Revolut |

<details>
<summary>Export names by region　按地区查看具体导出格式</summary>

**Argentina 阿根廷**

- AR BancoNacionArgentina default

**Australia 澳大利亚**

- AU ANZ
- AU National Australia Bank
- AU anz default
- AU commonwealth-bank default
- AU ing default
- AU macquarie default

**Austria 奥地利**

- AT Raiffeisen Bank 2018
- AT Raiffeisen Bank 2019 checking
- AT Raiffeisen Bank 2021 checking
- AT easybank credit card
- AT easybank default
- AT erstebank default
- AT raiffeisenbank default
- AT raiffeisenbank parsed

**Belgium 比利时**

- BE BNP Paribas Fortis Export
- BE BNP Paribas Fortis old
- BE KBC credit
- BE Keytrade Bank
- BE argenta default
- BE bnp-paribas-fortis default
- BE crelan default
- BE fintro default
- BE ing default

**Brazil 巴西**

- BR Banco do Brasil, checking
- BR banco-do-brasil default
- BR bradesco default
- BR inter default
- BR itau default

**Canada 加拿大**

- CA TD Canada Trust, checking+Visa
- CA american-express default
- CA capital-one default
- CA cibc default
- CA desjardins account
- CA questrade default
- CA scotiabank checking account
- CA scotiabank credit card
- CA simplii default
- CA tangerine default
- CA td default
- CA wealthsimple default

**Czechia 捷克**

- CZ Ceska Sporitelna
- CZ Raiffeisen bank
- CZ airbank default
- CZ postovnisporitelna default

**Denmark 丹麦**

- DK Bankernes EDB Central
- DK Danske Bank
- DK Nordea
- DK Portalbank

**France 法国**

- FR boursorama default
- FR fortuneo default

**Germany 德国**

- DE Amazon VISA LBB
- DE Commerzbank checking
- DE Consorsbank checking
- DE Deutsche Bank
- DE Deutsche Bank Credit Card
- DE Deutsche Kreditbank checking
- DE Deutsche Kreditbank checking new
- DE Deutsche Kreditbank credit card
- DE ING-DiBa
- DE N26
- DE Ostseesparkasse Rostock checking
- DE Ostseesparkasse Rostock credit card
- DE Sparkasse Rhein-Neckar-Nord
- DE Sparkasse Südholstein
- DE barclays barclays
- DE dkb csv-credit-legacy
- DE dkb csv-giro
- DE dkb csv-giro-legacy
- DE flatex import
- DE ing csv-giro
- DE raiffeisenbank bonn-rhein-sieg csv-giro
- DE sparkasse neubrandenburg-demmin csv-mt940
- DE tomorrow csv-import
- DE volksbank stuttgart import
- DE volksbank wildeshauser-geest import

**Greece 希腊**

- GR alpha cards

**Hungary 匈牙利**

- HU Erste Bank checking
- HU K&H
- HU OTP
- HU otp default

**India 印度**

- IN icici default

**Ireland 爱尔兰**

- IE AIB Ireland
- IE Bank of Ireland
- IE N26
- IE Ulster Bank, savings
- IE aib aib
- IE aib credit card
- IE boi boi
- IE revolut default

**Italy 意大利**

- IT RomagnaBanca Inbank
- IT bper default
- IT fineco default

**Mexico 墨西哥**

- MX hsbc default

**Netherlands 荷兰**

- NL American Express (AMEX)
- NL Bunq checking
- NL Rabobank Credit Card
- NL Rabobank-2018
- NL RegioBank
- NL bunqDesktop software
- NL bunqDesktop software 2
- NL abnamro default
- NL asnbank default
- NL bunq default
- NL nibc default
- NL sns default

**New Zealand 新西兰**

- NZ Kiwibank default
- NZ anz default
- NZ westpac default

**Norway 挪威**

- NO DNB
- NO Sparebank 1 VISA
- NO dnb default

**Poland 波兰**

- PL Alior Bank
- PL Bank Pekao
- PL PKO BP
- PL mbank default
- PL millenium default
- PL santander default

**Romania 罗马尼亚**

- RO bcr bcr

**Singapore 新加坡**

- SG HSBC Credit Card
- SG HSBC Savings Account
- SG POSB savings

**Slovakia 斯洛伐克**

- SK VUB

**South Africa 南非**

- ZA fnb default
- ZA investec default

**Spain 西班牙**

- ES cajasur default
- ES n26 default

**Sweden 瑞典**

- SE Länsförsäkringar checking
- SE Morrow Bank
- SE Nordea - internetbanken.privat.nordea.se
- SE Nordea - netbank.nordea.se
- SE SEB Skandinaviska Enskilda Banken
- SE Sparbanken Tanum
- SE Swedbank 2019
- SE Swedbank 2020

**Switzerland 瑞士**

- CH Neon Monthly Account Statement
- CH Neon Yearly Account Statement
- CH SwissCard
- CH UBS Checking account
- CH UBS Credit card
- CH ZKB Erweiterte Suche
- CH ZKB Finanzassistent-Chronik
- CH ZKB Konto CSV-Export (Mit Details)
- CH ZugerKB Kontoauszug
- CH creditsuisse default
- CH raiffeisen default

**United Kingdom 英国**

- GB barclaycard default
- GB barclays default
- GB halifax default
- GB lloyds default
- GB monzo default
- GB revolut default
- GB starling default
- UK Barclaycard Business Credit Card
- UK Barclaycard credit card
- UK John Lewis Partnership Card (NewDay Format)
- UK John Lewis Partnership Card (Pre-2022 Format)
- UK Monzo checking

**United States 美国**

- US Bank of America
- US Bank of America Credit Card
- US Chase Credit Card 2017
- US Chase Credit Card 2019
- US Fidelity CMA
- US Schwab Checking
- US Schwab Savings
- US TB Bank
- US USAA
- US chase default
- US citi default
- US nc-secu default
- US payoneer default
- US wellsfargo default

**No region specified 未标地区**

- Crypto.com
- Hibiscus banking software
- NETELLER
- Personal Capital
- Revolut

</details>

<details>
<summary>Layout sources and licenses　格式来源与许可</summary>

[Firefly III](https://github.com/firefly-iii/import-configurations) (85)　[bank2ynab](https://github.com/bank2ynab/bank2ynab) (93)　[Source records and licenses / 原始记录与许可](https://github.com/leslieeeth/incake/blob/main/core/adapters/csv_trials.json)

The directory lists layouts available for import. The source records also include two exports whose account columns are ambiguous. The supported Commerzbank checking and SpareBank 1 Visa layouts are listed above.

本目录只列可导入的格式。原始记录另含两种无法确定账号归属的导出格式。可导入的 Commerzbank 往来账户和 SpareBank 1 Visa 格式见上表。

</details>

<a id="contribute"></a>

## Add a format　贡献格式

[Request a format](https://github.com/leslieeeth/incake-connectors/issues/new?template=format.yml) with the public product name, export version and fictional examples. **Keep statements, account details, screenshots and logs off GitHub.**

[申请新格式](https://github.com/leslieeeth/incake-connectors/issues/new?template=format.yml)时请写明公开产品名、导出版本，并使用虚构示例。**请勿在 GitHub 提交真实账单、账户资料、截图或日志。**

### Offline editor　离线编辑器

The editor supports UTF-8 deposit and credit card CSVs with one header row, one account, one currency and one transaction per row. For other layouts, see the [mapping guide](GUIDE.md).

编辑器适用于存款账户和信用卡 CSV，要求 UTF-8 编码、单行表头、单账户、单币种、每行一笔交易。其他版式请参考[映射教程](GUIDE.md)。

1. [Download the toolkit](https://github.com/leslieeeth/incake-connectors/archive/refs/heads/main.zip), unzip it and open `contribute.html` in your browser. The editor works offline.<br>
   [下载工具包](https://github.com/leslieeeth/incake-connectors/archive/refs/heads/main.zip)，解压后用浏览器打开 `contribute.html`，可离线操作。
2. Enter the format ID and names. Match the account type, date format and column order to the export. Check the signs of the sample purchase and refund.<br>
   填写格式编号和中英文名称。按原表选择账户类型、日期格式和列顺序，核对示例消费和退款的正负号。
3. Click **Download four files (.zip)**. Review the mapping and fictional samples, then follow the [submission guide](CONTRIBUTING.md).<br>
   点**下载四个文件 (.zip)**，检查列映射和虚构样本，按[贡献指南](CONTRIBUTING.md)提交审核。

<details>
<summary>Test a fictional credit card statement　用虚构信用卡账单测试</summary>

Python 3.12 or later, standard library only. Run from the extracted toolkit directory.<br>
在解压后的工具包目录运行以下命令，仅需 Python 3.12 或更新版本的标准库。

~~~sh
python3 -ISB check.py check connectors/harbor-card
python3 -ISB check.py preview connectors/harbor-card --file connectors/harbor-card/fixtures/sample.csv --currency USD
~~~

The sample has no currency column. With USD supplied, the preview reports three transactions. The six [demo formats](connectors/) are fictional test cases.<br>
样本没有币种列。指定 USD 后，试读结果显示 3 笔交易。这里的六个[示例格式](connectors/)用于开发测试。

</details>

[Mapping guide / 映射教程](GUIDE.md)　[Convert a configuration / 配置转换](GUIDE.md#convert)　[Review / 审核与发布](PUBLISHING.md)　[Security / 隐私](SECURITY.md)　[MIT](LICENSE)

# incake connectors

[中文](#中文)　[Find your bank](#directory)　[Add a format](#contribute)　[Request a format](https://github.com/leslieeeth/incake-connectors/issues/new?template=format.yml)　[Get incake for Mac](https://github.com/leslieeeth/incake/releases/tag/v0.1.0-beta.4.1)

**Which statements can I import?**

| What you have | What you can do in Beta 4.1 |
| --- | --- |
| Bank of China debit card PDF, HSBC Hong Kong One PDF, ZA Bank monthly PDF or N26 Italian-language EUR monthly PDF | **Import** under **Month-end close → Statements and sources**. Review before posting. [See supported exports](https://github.com/leslieeeth/incake/blob/main/docs/README.en.md#imports) |
| Wise English statement CSV or original multi-currency ZIP | **Import** through Wise in the app. Keep the original filename. A transaction history CSV alone cannot replace a statement |
| 178 community CSV layouts, including HSBC Singapore, Chase and N26 Germany | **Import CSV** at month-end. Confirm the destination account and totals, then review and post |
| Firefly III Commerzbank CSV Giro (DE) and SpareBank 1 default (NO) | **Preview only** due to ambiguous account columns |
| Another bank export | **Enter in a batch.** Copy transactions into the [incake template](https://github.com/leslieeeth/incake/blob/main/docs/statements.md#english) under **Cash activity → Add from CSV** and review before saving |

### Import a CSV on your Mac

In **Accounts → Statement formats**, open **Community CSV formats** and search for `SG HSBC`. Choose **Savings Account** for four columns or **Credit Card** for three.

Choose the account, month and CSV file. Select **Preview**, check the entries and totals, then select **Confirm import**.

<details>
<summary>See an HSBC Singapore savings statement before import</summary>

<img src="https://raw.githubusercontent.com/leslieeeth/incake/main/docs/screenshots/import-en.png" width="576" alt="Two SGD entries in the Travel account, a 7.00 coffee purchase and a 3.25 refund">

</details>

## 中文

[查找银行](#directory)　[建议新格式](https://github.com/leslieeeth/incake-connectors/issues/new?template=format.yml)　[下载 Mac 版](https://github.com/leslieeeth/incake/releases/tag/v0.1.0-beta.4.1)　[贡献格式](#contribute)

**哪些账单可以导入？**

| 手里的文件 | Beta 4.1 能做什么 |
| --- | --- |
| 中国银行借记卡流水、汇丰香港 One 月结单、众安银行月结单、N26 意大利语欧元月结单的指定 PDF | **可以导入**。在“月结 → 账单与取数”按账户上传，核对后入账。[查看具体版式](https://github.com/leslieeeth/incake#imports) |
| Wise 英文期间结单 CSV 或原始多币种 ZIP | **可以导入**。从月结里的 Wise 入口上传，保留原文件名。交易明细 CSV 只能补充出资信息 |
| 178 种社区 CSV，包括汇丰新加坡、Chase、德国 N26 | **可以导入**。在月结中点“导入 CSV”，确认账户与金额后导入，再核对入账 |
| Firefly III 德国 Commerzbank CSV Giro、挪威 SpareBank 1 default | 账号列有歧义，**仅预览** |
| 其他银行导出文件 | **可以整理后补记**。从“收支 → 批量补记”下载[标准模板](https://github.com/leslieeeth/incake/blob/main/docs/statements.md)，填入日期、摘要和金额，核对后保存 |

### 在 Mac 上导入 CSV

在“账户 → 账单格式 → 社区 CSV 格式”搜索 `SG HSBC`。四列储蓄账单选 **Savings Account**，三列信用卡账单选 **Credit Card**。

选择账户、月份和 CSV 文件，点“预览”。核对当月明细和合计后，点“确认导入”。

<details>
<summary>查看汇丰新加坡储蓄账单的导入预览</summary>

<img src="https://raw.githubusercontent.com/leslieeeth/incake/main/docs/screenshots/import-zh.png" width="576" alt="旅行储蓄账户的两笔新加坡元交易，咖啡支出 7.00，退款 3.25">

</details>

<a id="directory"></a>

## CSV layouts by region　按地区查找 CSV 格式

**180 layouts across 29 countries and regions, covering 99 bank brands and other services.** The CSV column counts layouts. The list includes historical exports. All were tested with synthetic data. Actual files can differ.

**180 种格式，涉及 29 个国家和地区、99 个银行品牌及其他金融服务。** 表中数字代表格式数量，包含历史版本。全部格式均以合成样本测试，真实导出可能有差异。

<details>
<summary>File requirements and import status　文件要求与导入状态</summary>

One account and one currency per CSV. Up to 4 MB, UTF-8 or Windows-1252.

每份 CSV 限一个账户、一种币种，最大 4 MB，编码为 UTF-8 或 Windows-1252。

The built-in layouts work offline. The [signed catalog](https://github.com/leslieeeth/incake-connectors/tree/catalog/v1) distributes separately reviewed updates.

内置格式可以离线使用。另行审核的更新通过[签名目录](https://github.com/leslieeeth/incake-connectors/tree/catalog/v1)分发。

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
| Germany 德国 (DE) | 26 | Amazon Visa (LBB), Barclays, Commerzbank, Consorsbank, Deutsche Bank, DKB, flatex, ING, N26, Ostseesparkasse Rostock, Raiffeisenbank Bonn-Rhein-Sieg, Sparkasse Neubrandenburg-Demmin, Sparkasse Rhein-Neckar-Nord, Sparkasse Südholstein, Tomorrow, Volksbank Stuttgart, Volksbank Wildeshauser Geest |
| Greece 希腊 (GR) | 1 | Alpha Bank |
| Hungary 匈牙利 (HU) | 4 | Erste Bank, K&H, OTP |
| India 印度 (IN) | 1 | ICICI Bank |
| Ireland 爱尔兰 (IE) | 8 | AIB, Bank of Ireland, N26, Revolut, Ulster Bank |
| Italy 意大利 (IT) | 3 | BPER, Fineco, RomagnaBanca |
| Mexico 墨西哥 (MX) | 1 | HSBC |
| Netherlands 荷兰 (NL) | 12 | ABN AMRO, American Express, ASN Bank, bunq, bunqDesktop, NIBC, Rabobank, RegioBank, SNS |
| New Zealand 新西兰 (NZ) | 3 | ANZ, Kiwibank, Westpac |
| Norway 挪威 (NO) | 4 | DNB, SpareBank 1 |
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
| No region specified 未标地区 | 6 | Crypto.com, Hibiscus, NETELLER, Personal Capital, Revolut, Wise |

<details>
<summary>All 180 names as shown in the app　查看应用中的全部 180 个格式名称</summary>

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
- DE commerzbank csv-giro **(Preview only / 仅预览)**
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
- NO sparebank1 default **(Preview only / 仅预览)**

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
- Wise

</details>

<details>
<summary>Sources and counting method　来源与统计方法</summary>

[Firefly III](https://github.com/firefly-iii/import-configurations) (87)　[bank2ynab](https://github.com/bank2ynab/bank2ynab) (93)　[Beta 4.1 source list and licenses / 原始清单与许可](https://github.com/leslieeeth/incake/blob/v0.1.0-beta.4.1/core/adapters/csv_trials.json)

154 layouts map to 99 bank brands, including historical names. Multiple markets, years and products count once per brand. For example, DKB and Deutsche Kreditbank count once. The remaining 26 layouts include credit unions, card products, other services and unclear labels. Six layouts have no region tag. GB and UK are counted together.

154 种格式按银行品牌归为 99 个，保留历史品牌，跨地区、年份和产品去重。例如 DKB 与 Deutsche Kreditbank 合并计算。其余 26 种包括信用合作机构、卡产品、其他服务和名称待确认的格式。全表有 6 种未标地区。GB 和 UK 合并统计。

</details>

<a id="contribute"></a>

## Add a format　贡献格式

[Request a format](https://github.com/leslieeeth/incake-connectors/issues/new?template=format.yml) with the public product name and a fictional example.

用公开产品名和虚构示例[建议新格式](https://github.com/leslieeeth/incake-connectors/issues/new?template=format.yml)。

**Never submit statements, screenshots, account numbers or logs.**<br>
**请勿提交真实账单、截图、账号或日志。**

1. [Download the toolkit](https://github.com/leslieeeth/incake-connectors/archive/refs/heads/main.zip), unzip it and open `contribute.html` offline.<br>
   [下载工具包](https://github.com/leslieeeth/incake-connectors/archive/refs/heads/main.zip)，解压后离线打开 `contribute.html`。
2. Choose deposit or credit card. Enter public column names in order, mark unused columns **Ignore**, then check the sample purchase and refund.<br>
   选择存款或信用卡，按导出顺序填写公开列名。无关列选“忽略”，核对模拟消费与退款的方向。
3. Download the generated ZIP, review the four files and [submit the format](CONTRIBUTING.md).<br>
   下载生成的 ZIP，逐一检查四个文件，再[提交格式](CONTRIBUTING.md)。

<details>
<summary>Test a fictional credit card statement　用虚构信用卡账单测试</summary>

Python 3.12 or later, standard library only. Run from the extracted toolkit directory.<br>
在解压后的工具包目录运行以下命令，仅需 Python 3.12 或更新版本的标准库。

~~~sh
python3 -ISB check.py check connectors/harbor-card
python3 -ISB check.py preview connectors/harbor-card --file connectors/harbor-card/fixtures/sample.csv --currency USD
~~~

The example has no currency column. Supply USD to check the purchase, refund and payment. The six [demo formats](connectors/) are development fixtures.<br>
示例没有币种列，指定美元后即可核对消费、退款和还款。六个[虚构格式](connectors/)仅供开发测试。

</details>

[Mapping guide / 映射教程](GUIDE.md)　[Convert a configuration / 配置转换](GUIDE.md#convert)　[Review / 审核与发布](PUBLISHING.md)　[Security / 隐私](SECURITY.md)　[MIT](LICENSE)

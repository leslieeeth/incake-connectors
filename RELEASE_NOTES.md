# incake-connectors 1.0.0-rc.1

**Release candidate · 候选版**

Statement facts / 账单事实协议 / 1.0-draft.1

Catalog / 目录结构 / 1

## What to try · 试用重点

Start with the [quick checks](README.md) on Python 3.12 or newer. The two fictional exports exercise signed amounts, separate debit and credit fields, observed dates, a gap and a period with no activity. The [guide](GUIDE.md) takes you through building a third format and catching a balance mismatch offline.

用 Python 3.12 或更新版本完成[快速验证](README.md)。两个虚构样本覆盖有符号金额、收支分列、观察日期、账期缺口和零流水。可按[接入指南](GUIDE.md)离线创建第三种格式并验证余额不平的处理。

Only single-account, single-currency, booked deposit activity is supported. No official bank coverage is claimed. This package contains no desktop installer. Desktop terms are separate from the [MIT license](LICENSE) for this project.

只支持单账户、单币种的存款已记账流水。示例不代表银行官方支持。此包不含桌面安装程序。桌面程序单独授权，本项目采用 [MIT 许可](LICENSE)。

## Verify the archive · 核对发行包

Compare the SHA-256 of the ZIP with the independently supplied release digest before running anything. Unpack into a fresh directory. Inside the directory containing VERSION, run the following commands.

运行前先核对 ZIP 的 SHA-256 与独立获得的发行摘要。解压到新目录，在 VERSION 所在目录执行下列命令。

~~~sh
python3 -ISB review.py release
python3 -ISB verify.py
python3 -ISB test_review.py
~~~

The first check expects only the distributed files. It compares the catalog, protocol version and all payload digests with RELEASE.json. A local manifest alone cannot establish who supplied a package. Use an earlier verified archive to roll back and compare previews before adopting changes.

第一项检查要求目录只含发行文件，并核对目录清单、协议版本和各文件摘要。仅靠包内 RELEASE.json 无法确认发布者身份。需要回退时，请使用已验证的旧包，先比较前后预览再决定是否采用。

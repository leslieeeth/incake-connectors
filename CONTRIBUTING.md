# Contributing a format · 贡献格式

Start with the [four-file example](GUIDE.md). The app is optional. Use a trusted copy of these tools in a separate working directory.

从[四个文件的示例](GUIDE.md)开始。只需可信的本地工具副本，开发格式时不用安装主程序。

## Prepare · 准备

1. Identify the export version, headings, encoding, dates and sign convention locally. Build a **new** CSV from scratch using invented identifiers, merchants, dates, references and balances. Never edit a real export into a fixture.

   在本地确认导出版本、列名、编码、日期和金额方向。重新编写一份虚构 CSV，账户标识、商户、日期、流水号和余额均须自编。不要把真实导出文件改成测试样本。

2. Propose one directory with `manifest.json`, `mapping.json`, `fixtures/sample.csv` and `fixtures/expected.json`. The manifest contains only `name` and `name_en`, each 1–80 printable characters. Use ordinary files, no scripts, external links, bank artwork or source credentials.

   每个格式提交一个目录，仅放以上四个普通文件。清单只含 `name` 和 `name_en`，每项 1–80 个可打印字符。不得附脚本、外链、银行图形或凭据。

3. Derive the expected result by hand. Include checks for both directions, equal-looking payments and available period evidence. Try one invalid input separately. Provide a short description of the variant, how you verified it, limitations, provenance and permission to share the proposed files. Format changes must be reviewable independently of reader code.

   手算预期结果，检查收支方向、同额不同笔和可用账期证据。另试一次错误输入。随提案说明格式差异、验证方法、局限、文件来源和可共享依据。解析程序与格式定义分开审查。

## Review · 审查

- Run `python3 -ISB check.py check connectors/harbor-demo` with your directory name, then `python3 -ISB verify.py`. Review the data and the [privacy checklist](SECURITY.md) before sharing. A passing check only verifies the examples supplied.

  用实际目录名运行上面的命令。分享前逐项核查样本和[隐私清单](SECURITY.md)。校验通过仅说明所给样本符合预期。

- Keep the ID stable for a compatible correction. Increase `revision` for any mapping change. Give incompatible exports distinct IDs if both must remain readable. Preserve prior definitions for comparison and rollback.

  兼容修订保持编号不变，映射修改须递增版本。需要并存的不兼容格式分别编号。保留旧定义以便对照和回退。

- Maintainers run `python3 -ISB build_catalog.py` in a clean review copy. It rebuilds `catalog.json` from every format directory, so include only intended definitions. Compare the generated diff and the exact mapping SHA-256 with the reviewed input. Do not edit the digest by hand.

  维护者在干净副本中运行目录生成命令。程序会扫描每个格式目录，只放拟收录的定义。核对生成差异和映射原始字节的 SHA-256，不要手工填写摘要。

- Before bundling, verify account conflicts, incomplete coverage, re-upload, version changes and separation between synthetic ledgers. Record approval against the exact revision and digest. A generated catalog alone grants no approval. Use a pull request for a reviewed synthetic format.

  纳入主程序前，用合成账本验证错户、缺证、重传、版本变化及跨账本隔离。按具体版本与摘要记录审核结论。生成目录不等于获准发布。合成样本及格式自查后可提交拉取请求。

## Data-only review · 只验证格式数据

Use an invented account token such as DEMO-H. Use the DEMO- prefix followed by 1–32 uppercase ASCII letters, digits or hyphens. Keep sample.csv at most 64 KiB and expected.json at most 256 KiB. These are review limits on public examples. The private reader accepts larger statements as documented in the guide.

测试账户标识请用 DEMO-H 这样的虚构值。DEMO- 后接 1–32 个大写英文字母、数字或连字符。公开示例的 sample.csv 不超过 64 KiB，expected.json 不超过 256 KiB。自己电脑上的原件读取上限见接入指南。

From a trusted checkout, check a separate proposed tree containing the complete connectors directory. The tool loads its own reader, checks catalog compatibility, and treats the other tree as data. It never runs code from the proposed copy. Only use fictional inputs. Check every row manually before submitting.

在可信版本的根目录下，指定含完整 connectors 目录的提案副本。工具使用自身读取器检查兼容性，不运行提案中的程序。仅使用虚构数据，提交前逐行人工核对。

~~~sh
python3 -ISB review.py proposal ../candidate
~~~

Maintainers should review code and workflow changes separately. After checking a format, regenerate the catalog and run the checks in the [README](README.md). Before a release, generate a fresh manifest with the following command from a clean copy without Git history. Review the diff before replacing RELEASE.json. Keep the temporary output outside that folder.

维护者请单独审核代码和工作流变更。核对格式后重建目录，执行[首页校验](README.md)。发行前在不含 Git 历史的干净副本运行以下命令，输出保存到副本外，核对差异后再替换 RELEASE.json。

~~~sh
python3 -ISB review.py manifest > ../candidate-manifest.json
~~~

## Permission · 贡献授权

You retain copyright in your work. Submit only files you have the right to share under the [MIT License](LICENSE), including commercial reuse. The project does not require real bank exports to validate a contribution.

贡献者保留著作权。仅提交有权按 [MIT 许可](LICENSE)共享的内容，包括允许商业复用。无需提交真实银行导出文件。

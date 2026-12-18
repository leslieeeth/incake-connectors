# Review and distribution / 审核与分发

## Review a proposal / 审核提案

Use a trusted copy at the target commit. In an isolated directory, inspect the submitted diff as plain text. Run the proposal check from the trusted copy against the complete proposed `connectors/` tree. The pull request check reads only this data with base-branch tools and limits changes within that tree to a single format. Check the rest of the diff separately. It has read-only repository permissions and no signing step.

从目标提交取可信工具，在隔离目录按纯文本查看变更。使用可信副本检查提案中完整的 `connectors/` 目录。拉取请求使用目标分支的工具读取数据，格式目录内只接受单个格式，目录外变更须另行核对。自动检查只有仓库读取权限，不接触签名。

~~~sh
python3 -ISB review.py proposal ../proposal
~~~

Record the region, institution, account product, export steps and version. Check privacy and provenance for every field. Reconcile purchases, refunds and payments by hand. Check missing columns, mixed accounts, wrong currencies, unsupported periods and balances. A file without period declarations only establishes observed activity.

记录地区、机构、产品、导出路径与版本。逐字段核对隐私、来源和分享权限，手算消费、退款与还款。核对缺列、混户、币种冲突、账期与余额。未声明完整账期时只能确认观察到的交易。

## Prepare a release / 准备版本

Integrate the reviewed data on a maintainer branch. Run `python3 -ISB build_catalog.py`. For every export, mirror the version and digest from `catalog.json` in `institutions.json`. Use a stable institution ID, actual two-letter region, bilingual institution and export names, aliases and a product of `deposit` or `credit_card`. Set the status to `candidate` while checks are pending. Only mark a revision `active` after all three reviews are recorded.

在维护分支集成审核过的文件。执行 `python3 -ISB build_catalog.py`，把版本与摘要从 `catalog.json` 同步到 `institutions.json`。记录稳定机构编号、实际地区双字母代码、机构和导出格式的中英文名、别名及产品。待审版本使用 `candidate`，完成以下三项后方可改为 `active`。

| Field | Evidence |
|---|---|
| `holder_verified` | Holder verified the export locally. No private evidence is submitted. / 持有人已在本地核对导出，不提交私人凭证 |
| `posting_verified` | Synthetic records agreed with the app through reconciliation. / 已在主程序用虚构样本核对入账及余额 |
| `distribution_reviewed` | Permission, provenance and privacy reviewed. / 已核对分发权限、来源与隐私 |

For each active format, add a `publication.json` entry keyed by format ID under `formats`. Include only `guide` (export steps, up to 2,048 characters) and `changes` (up to 512 characters). Published revision metadata and mapping bytes are immutable. Increment the revision even for a guide correction. To withdraw, append the original `format_id`, `revision` and `mapping_sha256` as one object in `withdraw`. If retiring the current version, change its status to `withdrawn` and remove its notes from `formats`.

每个生效格式在 `publication.json` 的 `formats` 中按编号登记，内容仅含 `guide` 导出步骤和 `changes` 更新内容。已发布版本的映射和元数据固定，修订说明也要递增版本。撤回时将原编号、版本和摘要组成的对象加入 `withdraw`。停用当前版时，状态改为 `withdrawn`，同时从 `formats` 移除对应说明。

Update the release notes and version, regenerate checksums and run the checks from [CI](.github/workflows/verify.yml). The form tests also use Node.js 22 or newer.

更新版本号与发行说明，重建摘要，执行[自动检查](.github/workflows/verify.yml)中的所有检查。表单测试另需 Node.js 22 或更新版本。

~~~sh
python3 -ISB review.py manifest > ../manifest.json
mv ../manifest.json RELEASE.json
python3 -ISB review.py release
~~~

## Sign format changes offline / 人工签发格式变更

Use a clean checkout of the [public signer](https://github.com/leslieeeth/incake/tree/84fc6369f1953d4218256684d44317a94ec7550f) and a separate Python 3.12 environment with cryptography 51.0.1. The signer uses the app’s protocol, signature verification and revision checks. Start from the latest published `catalog` branch in a separate directory. Keep the signing seed outside both repositories and the output directory, readable only by its owner.

使用[公开签名工具](https://github.com/leslieeeth/incake/tree/84fc6369f1953d4218256684d44317a94ec7550f)的干净副本，以及装有 cryptography 51.0.1 的独立 Python 3.12 环境。工具复用主程序的签名校验和版本检查。另取最新 `catalog` 分支作为上一版本。签名种子单独保存，仅持有人可读，不进入源码、产物或提案检查。

~~~sh
python3 -IB publish.py --app ../incake --key-file "$SEED" --previous ../catalog/v1 --output ../next-v1
~~~

Use `--initial` instead of `--previous` only for the first catalog. To rotate, use the new seed with `--key-file` and the previous one with `--previous-key-file`. Keep earlier revisions and withdrawals. Never publish rehearsal data.

只有首版使用 `--initial` 代替 `--previous`。轮换时用 `--key-file` 指定新种子，`--previous-key-file` 指定旧种子。保留历史版本和撤回记录。演练数据不得发布。

Publish the completed directory as `v1/` on the `catalog` branch. It contains a signed `catalog.json`, an `offline.json` bundle and versioned mappings under `formats/`. Verify online refresh and offline import with isolated accounts before announcing the update. Only reviewed mappings are distributed. No statements, fixtures or scripts belong on that branch.

将完整产物放在 `catalog` 分支的 `v1/` 下，包含签名目录、离线包及按版本和摘要定位的映射。用隔离账户复核在线刷新和离线导入后再公告。该分支只分发已审核格式，不包含账单、样本或脚本。

## Automatic renewal / 自动续签

[Renew signed catalog](.github/workflows/renew.yml) runs daily at 02:17 UTC and supports manual dispatch on main. It verifies the published catalog and offline bundle on the catalog branch. With ten days or less remaining, the signer increments the sequence and renews for 30 days. Only the initial manual dispatch against the original sequence 1 commit can renew early. A concurrent publication stops the push.

每天北京时间 10:17 检查已发布目录。有 10 天或更短有效期时，续签为 30 天。首次迁移仅对原始首版提交允许手动提前续签一次。两份文件同时发布，遇到并发更新时停止推送。检查失败时可在 Actions 页面查看记录并从 main 手动重跑。

The catalog-renewal environment is restricted to the main branch. It supplies CATALOG_SIGNING_SEED only to the signing step. Treat workflow changes and changes to the pinned signer as security-sensitive. Review them before merging. A key rotation requires a manual update to the signer and environment. Monitor the scheduled workflow for inactivity or disabled runs.

续签只保留现有已签名内容。新增格式、修订、撤回和密钥轮换仍由维护者审核并单独签发。提案检查不使用签名环境。工作流及签名工具的改动须经人工审查。轮换时同步更新签名工具、校验摘要及受限环境密钥。定期检查任务是否因仓库不活跃而停用。

## Reader compatibility / 读取器兼容性

The app carries the parser. The checker in this repository verifies proposals offline.
Use the protocol implied by the date rule. The app rejects declarations that disagree
with the mapping. Publish `offline.json` for the original layouts. When generated,
also publish `offline-full.json` for readers that support both protocols. Renew both
against the same signed catalog. Never use the synthetic fixtures as evidence of a
bank's actual columns, account ownership, or currency.

解析器随应用更新。本仓的读取器用于离线验证。日期规则决定协议版本，原有格式的离线包保留为
`offline.json`。有新版格式时，同时发布包含两代映射的 `offline-full.json`，两份离线包共用同一份签名目录。
应用内的试读配置不能用作持有人核验或入账审核证据。

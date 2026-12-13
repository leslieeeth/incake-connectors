# Add a CSV format · 新增 CSV 格式

Use a disposable copy of the complete folder containing `check.py`. Steps 1–3 work offline without the app. The fictional Harbor example below is a tutorial only.

先把`check.py` 所在的整个目录复制到临时位置。第 1–3 步可独立离线验证。下文的 Harbor 仅作教学示例，不在现有两个格式中。

## 1. Create four files · 创建四个文件

From the copy, create `connectors/harbor-demo/fixtures/`. Save each block at the path shown, using UTF-8. For another export, substitute your own format ID, headings and invented values.

在副本中建立 `connectors/harbor-demo/fixtures/`。按下面路径把四段内容分别保存为 UTF-8 文件。适配其他格式时，换成对应的编号、列名和自编数据。

### `connectors/harbor-demo/manifest.json`

```json
{"name":"港湾示例（CSV）","name_en":"Harbor Demo (CSV)"}
```

### `connectors/harbor-demo/mapping.json`

```json
{
  "id": "harbor-demo", "revision": 1,
  "encoding": "utf-8", "delimiter": ",", "decimal": ".", "date": "YMD",
  "columns": {
    "identity": "Account", "currency": "Unit",
    "start": "From", "end": "Through",
    "booking_date": "Posted", "description": "Details", "delta": "Change",
    "opening": "StartBalance", "closing": "EndBalance"
  }
}
```

### `connectors/harbor-demo/fixtures/sample.csv`

```csv
Account,Unit,From,Through,Posted,Details,Change,StartBalance,EndBalance
DEMO-H,EUR,2026-01-01,2026-01-31,,,,100.00,92.50
DEMO-H,EUR,,,2026-01-11,Pens,-12.50,,
DEMO-H,EUR,,,2026-01-12,Return,5.00,,
```

### `connectors/harbor-demo/fixtures/expected.json`

Check the arithmetic by hand. The opening balance of 100.00 falls by 12.50 and rises by 5.00 to 92.50. There are three data records and two transactions. Record 2 explicitly covers January. Rows 3–4 alone would establish only two booking dates.

先手算预期值。期初 100.00，支出 12.50，入账 5.00，期末 92.50。三条记录中有两笔交易。只有第 2 行明确声明覆盖整月，第 3–4 行只能说明交易日期。

```json
{
  "schema_version": "1.0-draft.1", "source_ref": "source-1",
  "identity_evidence": "DEMO-H", "currency": "EUR",
  "coverage": {
    "declared": [
      {"row": 2, "start": "2026-01-01", "end": "2026-01-31", "opening": "100.00", "closing": "92.50"}
    ],
    "observed": {"start": "2026-01-11", "end": "2026-01-12"}
  },
  "transactions": [
    {"row": 3, "booking_date": "2026-01-11", "native_id": null, "description": "Pens", "account_delta": "-12.50"},
    {"row": 4, "booking_date": "2026-01-12", "native_id": null, "description": "Return", "account_delta": "5.00"}
  ],
  "record_count": 3
}
```

## 2. Check the result · 验证结果

```sh
python3 -ISB check.py check connectors/harbor-demo
python3 -ISB check.py preview connectors/harbor-demo --file connectors/harbor-demo/fixtures/sample.csv
python3 -ISB verify.py
```

Expect `records=3`, `periods=1`, `transactions=2` in the JSON summaries. In the disposable sample, change 92.50 to 92.51 and run `check` again. Expect `balance (row 2)`. Restore 92.50 before continuing. Never copy a parser's output into the expectation without independently verifying every field.

核对两次摘要中的记录数 3、账期数 1 和交易数 2。把副本样本的 92.50 改为 92.51，再运行 `check`，应报 `balance (row 2)`。还原后继续。预期值须逐字段独立核对，避免让解析器验证自身错误。

### Mapping rules · 映射规则

| Field · 字段 | Rule · 规则 |
|---|---|
| `id`, `revision` | Match the directory name. Start with a lowercase ASCII letter, then use lowercase letters, digits or hyphens, up to 64 characters. Avoid Windows device names. 编号与文件夹同名，避开系统保留名。版本从 1 起，最大 2147483647。 |
| `encoding`, `delimiter`, `decimal`, `date` | `utf-8`, `utf-8-sig` or `cp1252`. Comma, semicolon or tab (`\t`). Decimal point or comma. 日期支持 `YMD`（2026-01-31）和 `DMY`（31/01/2026）。 |
| `columns` | Map every heading exactly once, in any order. 列名须精确匹配，不得重复或忽略。每笔需有币种、记账日期、摘要列和金额。 |
| `identity`, `currency` | Repeat the same full identifier and three uppercase currency letters on each row. The CLI can parse without an identity column, but app enrollment requires it. 主程序要求每行都有同一个完整标识和币种。没有标识列时，独立工具无法证明账户归属。 |
| `delta` or `debit` + `credit` | Use a signed change or two unsigned columns with exactly one filled per transaction. 金额正增负减，正数不写加号。收支分列时只填一列。无千位分隔符，最多 24 位整数和 12 位小数。 |
| `native_id`, `description` | Literal source fields. No automatic deduplication. 原流水号可缺失，摘要按原意保留。同号或同额不代表同一笔。 |
| `start`, `end`, `opening`, `closing` | Inclusive dates come in pairs on a separate period row. Balances are optional. 账期行不填交易字段。区间不可重叠，有声明时流水须位于区间内。相邻期间有对应余额时必须衔接。 |
| `row`, `record_count` | Count logical records. A quoted multiline value remains one record. 表头算第 1 行，记录总数不含表头。空白行、坏行、账户或币种混用导致整份拒绝。 |

Limits · 上限：CSV 4 MiB、50,000 条记录、512 段期间，映射文件 16 KiB，清单 2 KiB。The app also rejects amounts beyond its 28-digit precision. 主程序还会核对账本精度上限。

## 3. Review the catalog · 审阅目录

Follow [CONTRIBUTING.md](CONTRIBUTING.md). In a trusted, disposable review copy containing only approved definitions and the candidate under review, run the following commands.

按[贡献审查流程](CONTRIBUTING.md)，在可信的临时审查副本中只保留已批准的格式和本次候选，然后执行以下命令。

```sh
python3 -ISB verify.py
python3 -ISB build_catalog.py
python3 -ISB review.py catalog
```

Inspect the generated `catalog.json`. Only Harbor should be new. Check both names, revision and the digest of the exact mapping bytes. This updates the local copy only. A maintainer must review and bundle the change before the app can offer it.

检查生成的 `catalog.json`，应只增加 Harbor。核对双语名称、版本和映射原始字节的摘要。生成目录只影响本地副本。主程序需要纳入经审核的格式并重新构建，才会出现新选项。

## 4. Use a bundled format · 在主程序试用

Use a synthetic ledger in a build that includes the format. To try the existing South sample, use EUR, January 2026 and `DEMO-S`. Its intentional gap provides a useful check.

在含该格式的构建中使用合成账本。现有 South 样本可直接选择 EUR、2026 年 1 月、标识 `DEMO-S`，用来检查缺口提示。

1. **Link an account.** Open Accounts, expand an active manual bank account with one currency, and select **Link statement source**. Choose the format, first statement month and exact identifier. One account can have one source. Use a different identifier for each account of the same format.
   **关联账户。** 在「账户」展开已有的在用单币种手工银行账户，点「关联账单来源」。选择对应格式、首期月份，填写 CSV 中的完整账户标识。一个账户只能关联一个来源，同格式的不同账户需有不同标识。
2. **Preview.** Choose **Upload the first statement**, select that account's monthly CSV and check the account, currency, period, gaps, count and balances. Cancel to leave the original unchanged. Confirm to save it. If the file or binding changed, preview again.
   **预览。** 点「上传首期账单」，在对应账户选择当月 CSV，核对账户、币种、账期、缺口、笔数和余额。取消会保留原状，确认上传或确认替换后才保存。原件或绑定变化时重新预览。
3. **Process and review.** Select the source, process it and check the resulting transactions and balances. Uploading alone does not post entries. Observed dates or gaps leave full-month coverage unverified. A valid partial file may be saved, but cannot prove a complete wallet funding history. A zero-activity period needs an explicit declaration.
   **识别与核对。** 点「选择识别」和「开始识别」，核对流水及结余。上传不会直接记账。只有交易日期或声明期间有缺口时，整月覆盖仍未核实。合法的部分账单可以保存，但不能作为钱包资金来源齐全的证据。零流水期间必须明确声明。

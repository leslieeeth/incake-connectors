"""Offline reference reader for the draft deposit contract. Python 3.12+, stdlib only."""
import argparse
from bisect import bisect_right
import csv
from datetime import date
from decimal import Decimal, localcontext
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import sys


class Invalid(ValueError):
    """Only safe, fixed codes and logical record numbers may reach the console."""


def require(ok, code, row=None):
    if not ok:
        raise Invalid(f"{code} (row {row})" if row else code)


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate_key")
    return dict(pairs)


def mapping(raw):
    require(len(raw) <= 16384, "mapping_size")
    try:
        m = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    except (UnicodeError, ValueError, RecursionError):
        raise Invalid("invalid_mapping_json") from None
    require(type(m) is dict and set(m) == {
        "id", "revision", "encoding", "delimiter", "date", "decimal", "columns"
    }, "mapping_keys")
    require(isinstance(m["id"], str) and re.fullmatch("[a-z][a-z0-9-]{0,63}", m["id"]), "format_id")
    require(type(m["revision"]) is int and m["revision"] > 0, "revision")
    require(m["encoding"] in ("utf-8", "utf-8-sig", "cp1252") and
            m["delimiter"] in (",", ";", "\t") and m["decimal"] in (".", ",") and
            m["date"] in ("YMD", "DMY"), "format_options")
    cols = m["columns"]
    require(isinstance(cols, dict) and all(isinstance(v, str) and v.strip() and len(v) <= 128
                                         for v in cols.values()), "column_names")
    keys = set(cols)
    amounts = keys & {"delta", "debit", "credit"}
    required = {"currency", "booking_date", "description"}
    require(required <= keys <= required | amounts | {
        "identity", "native_id", "start", "end", "opening", "closing"
    } and amounts in ({"delta"}, {"debit", "credit"}) and
            ("start" in keys) == ("end" in keys) and
            (not {"opening", "closing"} & keys or "start" in keys) and
            len(set(cols.values())) == len(cols), "column_mapping")
    return m


def parse_day(value, style, row):
    pattern = "[0-9]{4}-[0-9]{2}-[0-9]{2}" if style == "YMD" else "[0-9]{2}/[0-9]{2}/[0-9]{4}"
    require(re.fullmatch(pattern, value), "date", row)
    try:
        return date.fromisoformat(value if style == "YMD" else "-".join(reversed(value.split("/")))).isoformat()
    except ValueError:
        raise Invalid(f"date (row {row})") from None


def money(value, sep, row):
    require(re.fullmatch(r"-?(0|[1-9][0-9]{0,23})([" + sep + r"][0-9]{1,12})?", value),
            "amount", row)
    return value.replace(sep, ".")


def reconcile(periods, entries):
    ordered = sorted(periods, key=lambda p: p["start"])
    starts = [p["start"] for p in ordered]
    for a, b in zip(ordered, ordered[1:]):
        require(a["end"] < b["start"], "period_overlap", b["row"])
        if (date.fromisoformat(b["start"])-date.fromisoformat(a["end"])).days == 1:
            if a["closing"] is not None and b["opening"] is not None:
                require(Decimal(a["closing"]) == Decimal(b["opening"]), "balance_chain", b["row"])
    if ordered:
        # 24 integer + 12 fractional digits and at most 50,000 summed amounts.
        with localcontext() as ctx:
            ctx.prec = 48
            totals = [Decimal(0)] * len(ordered)
            for entry in entries:
                day = entry["booking_date"]
                i = bisect_right(starts, day) - 1
                require(i >= 0 and day <= ordered[i]["end"], "outside_period", entry["row"])
                totals[i] += Decimal(entry["account_delta"])
            for p, total in zip(ordered, totals):
                if p["opening"] is not None and p["closing"] is not None:
                    require(Decimal(p["opening"]) + total == Decimal(p["closing"]), "balance", p["row"])


def parse(raw_mapping, data):
    m = mapping(raw_mapping)
    require(len(data) <= 4 * 1024 * 1024, "input_size")
    try:
        source = data.decode(m["encoding"])
    except UnicodeError:
        raise Invalid("encoding") from None
    require("\x00" not in source, "nul")
    reader = csv.reader(io.StringIO(source, newline=""), delimiter=m["delimiter"], strict=True)
    fields = m["columns"]
    periods, entries = [], []
    identity = currency = None
    count = 0
    try:
        header = next(reader, None)
        require(header and len(header) == len(fields) and set(header) == set(fields.values()), "header")
        indices = {k: header.index(v) for k, v in fields.items()}
        for row, cells in enumerate(reader, 2):
            require(row <= 50001, "record_limit", row)
            require(len(cells) == len(header), "column_count", row)
            r = {k: cells[i] for k, i in indices.items()}
            count += 1
            account = r.get("identity")
            if account is not None:
                require(account and account.strip() == account and len(account) <= 256, "identity", row)
            require(re.fullmatch("[A-Z]{3}", r["currency"]), "currency", row)
            if row == 2:
                identity, currency = account, r["currency"]
            require((account, r["currency"]) == (identity, currency), "mixed_scope", row)
            if r.get("start") or r.get("end"):
                require(len(periods) < 512, "period_limit", row)
                require(not any(r.get(k) for k in ("booking_date", "description", "native_id",
                                                    "delta", "debit", "credit")), "mixed_row", row)
                start = parse_day(r["start"], m["date"], row)
                end = parse_day(r["end"], m["date"], row)
                require(start <= end, "period_order", row)
                periods.append({"row": row, "start": start, "end": end, **{
                    k: money(r[k], m["decimal"], row) if r.get(k) else None
                    for k in ("opening", "closing")}})
                continue
            require(not (r.get("opening") or r.get("closing")), "misplaced_balance", row)
            day = parse_day(r["booking_date"], m["date"], row)
            if "delta" in r:
                delta = money(r["delta"], m["decimal"], row)
            else:
                require(bool(r["debit"]) != bool(r["credit"]), "direction", row)
                value = money(r["debit"] or r["credit"], m["decimal"], row)
                require(not value.startswith("-"), "direction", row)
                delta = ("-" if r["debit"] else "") + value
            require(len(r.get("native_id", "")) <= 256 and len(r["description"]) <= 4096, "text_limit", row)
            entries.append({"row": row, "booking_date": day, "native_id": r.get("native_id") or None,
                            "description": r["description"], "account_delta": delta})
    except csv.Error:
        raise Invalid(f"malformed_csv (row {count+2})") from None
    require(count and count == len(periods) + len(entries), "empty_or_unaccounted")
    reconcile(periods, entries)
    days = [e["booking_date"] for e in entries]
    observed = {"start": min(days), "end": max(days)} if days else None
    return {"schema_version": "1.0-draft.1", "source_ref": "source-1",
            "identity_evidence": identity, "currency": currency,
            "coverage": {"declared": periods, "observed": observed},
            "transactions": entries, "record_count": count}


def read(path, limit):
    require(not path.is_symlink() and path.is_file(), "regular_file_required")
    with path.open("rb") as f:
        data = f.read(limit + 1)
    require(len(data) <= limit, "size_limit")
    return data


def main():
    parser = argparse.ArgumentParser()
    actions = parser.add_subparsers(required=True, dest="command")
    actions.add_parser("check").add_argument("directory", type=Path)
    preview = actions.add_parser("preview")
    preview.add_argument("directory", type=Path)
    preview.add_argument("--file", type=Path, required=True)
    preview.add_argument("--show-facts", action="store_true", help="Print private statement facts to stdout")
    args = parser.parse_args()
    folder = args.directory
    require(not folder.is_symlink(), "directory")
    raw = read(folder / "mapping.json", 16384)
    m = mapping(raw)
    if args.command == "check":
        fixtures = folder / "fixtures"
        require(not fixtures.is_symlink(), "directory")
        data = read(fixtures / "sample.csv", 4 * 1024 * 1024)
        facts = parse(raw, data)
        expected = json.loads(read(fixtures / "expected.json", 16 * 1024 * 1024), object_pairs_hook=unique)
        require(json.dumps(facts, sort_keys=True) == json.dumps(expected, sort_keys=True), "fixture_mismatch")
    else:
        facts = parse(raw, read(args.file, 4 * 1024 * 1024))
        if args.show_facts:
            print(json.dumps(facts, indent=2))
            return
    print(json.dumps({"format": m["id"], "revision": m["revision"],
                      "mapping_sha256": sha256(raw).hexdigest(), "records": facts["record_count"],
                      "periods": len(facts["coverage"]["declared"]), "transactions": len(facts["transactions"])}))


if __name__ == "__main__":
    try:
        main()
    except Invalid as exc:
        sys.exit(str(exc))
    except (OSError, ValueError, RecursionError):
        sys.exit("invalid_file")

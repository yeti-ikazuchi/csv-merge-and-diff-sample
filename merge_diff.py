#!/usr/bin/env python3
"""Merge two CSVs on a key and diff two snapshots of the same table.

Usage:
    python3 merge_diff.py merge left.csv right.csv --key sku --out merged.csv
    python3 merge_diff.py diff  before.csv after.csv --key sku --out diff_report.csv
"""
import argparse, csv, sys
from pathlib import Path

def read(path):
    with Path(path).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def index(rows, key, label):
    out, dupes = {}, []
    for r in rows:
        if r[key] in out: dupes.append(r[key])
        out[r[key]] = r
    if dupes:
        print(f"warning: duplicate keys in {label}: {sorted(set(dupes))} (last row kept)", file=sys.stderr)
    return out

def merge(left, right, key):
    ridx = index(right, key, "right")
    extra = [c for c in (right[0] if right else {}) if c != key]
    fields = list(left[0]) + [c for c in extra if c not in left[0]]
    rows = []
    for row in left:
        merged = dict(row)
        for c in extra:
            merged.setdefault(c, ridx.get(row[key], {}).get(c, ""))
        rows.append(merged)
    return fields, rows

def diff(before, after, key):
    b, a = index(before, key, "before"), index(after, key, "after")
    rows = []
    for k in sorted(a.keys() - b.keys()):
        rows.append({key: k, "change": "added", "field": "", "before": "", "after": ""})
    for k in sorted(b.keys() - a.keys()):
        rows.append({key: k, "change": "removed", "field": "", "before": "", "after": ""})
    for k in sorted(a.keys() & b.keys()):
        for field in a[k]:
            if field != key and a[k][field] != b[k].get(field, ""):
                rows.append({key: k, "change": "changed", "field": field,
                             "before": b[k].get(field, ""), "after": a[k][field]})
    return [key, "change", "field", "before", "after"], rows

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["merge", "diff"])
    p.add_argument("first"); p.add_argument("second")
    p.add_argument("--key", required=True); p.add_argument("--out", required=True)
    args = p.parse_args()
    first, second = read(args.first), read(args.second)
    if not first or args.key not in first[0]:
        print(f"error: key column '{args.key}' not found", file=sys.stderr); return 1
    fields, rows = (merge if args.mode == "merge" else diff)(first, second, args.key)
    with Path(args.out).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
    print(f"{args.mode}: wrote {len(rows)} rows to {args.out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

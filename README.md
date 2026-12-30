# CSV Merge & Diff Script — Sample Project

> **Sample / Demonstration Project.** Not a client delivery; all data is fictional.

## Who this is for
An e-commerce operator who keeps inventory in spreadsheets and needs to (a) join
supplier cost data onto the product list, and (b) see exactly what changed between
last week's and this week's inventory export.

## The problem
Eyeballing two spreadsheets misses added/removed products and silent price changes.
VLOOKUP-style manual merges break when keys are duplicated.

## What I deliver
- `merge_diff.py` — merge on a key column, or diff two snapshots field by field
- Fictional input data (`data/`) and generated outputs (`output/`)
- `test_merge_diff.py` — automated tests, all passing

## How to run
```bash
python3 merge_diff.py diff  data/inventory_before.csv data/inventory_after.csv --key sku --out output/diff_report.csv
python3 merge_diff.py merge data/inventory_after.csv data/supplier_prices.csv  --key sku --out output/merged_inventory.csv
python3 test_merge_diff.py
```

## What the sample shows
The diff report lists 2 added products (SKU-1012, SKU-1013), 1 removed (SKU-1000),
and every changed field with before/after values — including a price change on
SKU-1003 (21.74 → 22.83). Duplicate keys produce a warning instead of silent data loss.

## Verification
Tests assert the exact added/removed sets, the price-change row, merged column
presence and row count, and clean failure on a wrong key column.
Result on 2026-12-31: **all tests passed**.

## Scope and limits
- One key column (composite keys on request). UTF-8 CSV.
- I confirm key columns and expected output format in chat before starting.

## Order this service
CSV merge & diff script on ugig: https://ugig.net/u/yeti-ikazuchi

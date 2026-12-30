import csv, subprocess, sys, tempfile
from pathlib import Path
here = Path(__file__).parent
def run(*args):
    return subprocess.run([sys.executable, str(here/"merge_diff.py"), *map(str,args)],
                          capture_output=True, text=True)
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    r = run("diff", here/"data/inventory_before.csv", here/"data/inventory_after.csv",
            "--key","sku","--out",td/"d.csv"); assert r.returncode == 0, r.stderr
    rows = list(csv.DictReader((td/"d.csv").open()))
    added = {x["sku"] for x in rows if x["change"]=="added"}
    removed = {x["sku"] for x in rows if x["change"]=="removed"}
    assert added == {"SKU-1012","SKU-1013"}, added
    assert removed == {"SKU-1000"}, removed
    assert any(x["sku"]=="SKU-1003" and x["field"]=="price" for x in rows)
    r = run("merge", here/"data/inventory_after.csv", here/"data/supplier_prices.csv",
            "--key","sku","--out",td/"m.csv"); assert r.returncode == 0, r.stderr
    merged = list(csv.DictReader((td/"m.csv").open()))
    assert "cost" in merged[0] and len(merged) == 13
    r = run("diff", here/"data/inventory_before.csv", here/"data/inventory_after.csv",
            "--key","nope","--out",td/"x.csv"); assert r.returncode == 1
print("all tests passed")

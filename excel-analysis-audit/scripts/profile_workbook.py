#!/usr/bin/env python3
"""Profile an .xlsx/.xlsm/.csv file before any analysis.

Usage: python profile_workbook.py <file> [--header-row N] [--out profile.json]

Prints, per sheet: dimensions, headers, inferred column types, blank counts,
numeric stats (count, sum, min, max), duplicate row count, and warnings
(formulas without cached values, merged cells, mixed types).
Requires: openpyxl (pip install openpyxl) for Excel files.
"""
import argparse, csv, json, sys
from collections import Counter

def load_rows(path, header_row):
    """Yield (sheet_name, headers, rows, warnings)."""
    if path.lower().endswith(".csv"):
        with open(path, newline="", encoding="utf-8-sig") as f:
            data = list(csv.reader(f))
        yield "csv", data[header_row - 1] if data else [], [ [_num(c) for c in r] for r in data[header_row:] ], []
        return
    import openpyxl
    wb_v = openpyxl.load_workbook(path, data_only=True, read_only=False)
    wb_f = openpyxl.load_workbook(path, data_only=False, read_only=False)
    for ws in wb_v.worksheets:
        wf = wb_f[ws.title]
        warnings = []
        if ws.merged_cells.ranges:
            warnings.append(f"{len(ws.merged_cells.ranges)} merged ranges - check headers")
        no_cache = 0
        for row_v, row_f in zip(ws.iter_rows(), wf.iter_rows()):
            for cv, cf in zip(row_v, row_f):
                if isinstance(cf.value, str) and cf.value.startswith("=") and cv.value is None:
                    no_cache += 1
        if no_cache:
            warnings.append(f"{no_cache} formula cells have no cached value - open and save in Excel, or values will read as blank")
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
        headers = [str(h) if h is not None else f"col_{i+1}" for i, h in enumerate(rows[header_row - 1])] if len(rows) >= header_row else []
        yield ws.title, headers, rows[header_row:], warnings

def _num(v):
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        try:
            return float(s) if s else None
        except ValueError:
            return v
    return v

def kind(v):
    if v is None or (isinstance(v, str) and not v.strip()):
        return "blank"
    if isinstance(v, bool):
        return "bool"
    if isinstance(v, (int, float)):
        return "number"
    if hasattr(v, "year"):
        return "date"
    return "text"

def profile(path, header_row):
    out = {"file": path, "header_row": header_row, "sheets": []}
    for name, headers, rows, warnings in load_rows(path, header_row):
        rows = [r for r in rows if any(kind(c) != "blank" for c in r)]
        cols = []
        for i, h in enumerate(headers):
            vals = [r[i] if i < len(r) else None for r in rows]
            kinds = Counter(kind(v) for v in vals)
            nums = [float(v) for v in vals if kind(v) == "number"]
            col = {"header": h, "letter": _letter(i + 1), "types": dict(kinds), "blank": kinds.get("blank", 0)}
            if nums:
                col.update(count=len(nums), sum=round(sum(nums), 6), min=min(nums), max=max(nums))
            non_blank = {k for k in kinds if k != "blank"}
            if len(non_blank) > 1:
                warnings.append(f"Column '{h}' has mixed types {dict(kinds)}")
            cols.append(col)
        dupes = sum(c - 1 for c in Counter(tuple(r) for r in rows).values() if c > 1)
        out["sheets"].append({"sheet": name, "data_rows": len(rows), "columns": cols,
                              "duplicate_rows": dupes, "warnings": warnings})
    return out

def _letter(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--header-row", type=int, default=1)
    ap.add_argument("--out")
    a = ap.parse_args()
    p = profile(a.file, a.header_row)
    text = json.dumps(p, indent=2, default=str)
    if a.out:
        open(a.out, "w").write(text)
    print(text)

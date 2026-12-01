#!/usr/bin/env python3
"""Independently recompute every numeric claim from the source file and
find numbers in the report that are not backed by a claim.

Usage:
  python audit_claims.py <data_file> <claims.json> [--report report.md] [--header-row N] [--tol 0.005]

Exit code 0 = all PASS and no untraced numbers; 1 = at least one FAIL/UNTRACED.
See ../references/claims-format.md for the claims.json schema.
Requires: openpyxl for Excel files.
"""
import argparse, csv, json, math, re, sys

OPS = {
    "sum": lambda v: sum(v),
    "mean": lambda v: sum(v) / len(v) if v else float("nan"),
    "min": lambda v: min(v) if v else float("nan"),
    "max": lambda v: max(v) if v else float("nan"),
    "count": lambda v: len(v),
    "median": lambda v: _median(v),
}

def _median(v):
    s = sorted(v); n = len(s)
    if not n: return float("nan")
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2

def _num(v):
    if isinstance(v, bool): return None
    if isinstance(v, (int, float)): return float(v)
    if isinstance(v, str):
        s = v.strip().replace(",", "").replace("%", "")
        try: return float(s)
        except ValueError: return None
    return None

class Book:
    def __init__(self, path, header_row):
        self.header_row = header_row
        self.sheets = {}
        if path.lower().endswith(".csv"):
            with open(path, newline="", encoding="utf-8-sig") as f:
                self.sheets["csv"] = [list(r) for r in csv.reader(f)]
        else:
            import openpyxl
            wb = openpyxl.load_workbook(path, data_only=True)
            for ws in wb.worksheets:
                self.sheets[ws.title] = [list(r) for r in ws.iter_rows(values_only=True)]

    def grid(self, sheet):
        if sheet not in self.sheets:
            raise KeyError(f"sheet '{sheet}' not found; have {list(self.sheets)}")
        return self.sheets[sheet]

    def range_values(self, sheet, rng):
        from openpyxl.utils.cell import range_boundaries
        g = self.grid(sheet)
        c1, r1, c2, r2 = range_boundaries(rng if ":" in rng else f"{rng}:{rng}")
        out = []
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                v = g[r - 1][c - 1] if r - 1 < len(g) and c - 1 < len(g[r - 1]) else None
                out.append(v)
        return out

    def column_values(self, sheet, column, where):
        g = self.grid(sheet)
        headers = [str(h).strip() if h is not None else "" for h in g[self.header_row - 1]]
        def idx(name):
            if name not in headers:
                raise KeyError(f"column '{name}' not in headers {headers}")
            return headers.index(name)
        ci = idx(column)
        conds = [(idx(w["column"]), w.get("op", "=="), w["value"]) for w in (where or [])]
        out = []
        for row in g[self.header_row:]:
            if all(_match(row[i] if i < len(row) else None, op, val) for i, op, val in conds):
                out.append(row[ci] if ci < len(row) else None)
        return out

def _match(cell, op, val):
    a, b = _num(cell), _num(val)
    if a is not None and b is not None:
        x, y = a, b
    else:
        x, y = ("" if cell is None else str(cell).strip()), str(val).strip()
    if op == "==": return x == y
    if op == "!=": return x != y
    if op == "in": return x in [str(v).strip() for v in val]
    try:
        return {">": x > y, ">=": x >= y, "<": x < y, "<=": x <= y}[op]
    except (TypeError, KeyError):
        return False

def compute(book, c, done):
    src = c.get("source", {})
    op = src.get("op", "value")
    if op == "formula":
        env = {k: done[k] for k in src.get("refs", [])}
        missing = [k for k in src.get("refs", []) if k not in done]
        if missing: raise KeyError(f"refs not computed yet: {missing}")
        return float(eval(src["expr"], {"__builtins__": {}, "abs": abs, "round": round}, env))
    if "range" in src:
        raw = book.range_values(src["sheet"], src["range"])
    else:
        raw = book.column_values(src["sheet"], src["column"], src.get("where"))
    if op == "count_rows":
        return float(len(raw))
    if op == "count_nonblank":
        return float(sum(1 for v in raw if v not in (None, "")))
    nums = [n for n in (_num(v) for v in raw) if n is not None]
    if op == "value":
        if len(raw) != 1: raise ValueError("op 'value' needs a single cell")
        if nums: return nums[0]
        raise ValueError(f"cell is not numeric: {raw[0]!r}")
    if op not in OPS: raise ValueError(f"unknown op '{op}'")
    return float(OPS[op](nums))

def close(a, b, tol):
    if math.isnan(a) or math.isnan(b): return False
    return abs(a - b) <= max(tol * abs(b), 1e-9)

NUM_RE = re.compile(r"(?<![\w.])[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?\s?(?:%|[kKmMbB]n?\b)?")

def report_numbers(text):
    text = re.sub(r"`[^`]*`", " ", text)                         # ignore code spans (source refs)
    text = re.sub(r"\b[A-Z]{1,3}\d+(?::[A-Z]{1,3}\d+)?\b", " ", text)  # ignore cell refs like C4:C20
    text = re.sub(r"\b(Q[1-4]|H[12]|FY\d{2,4}|v\d+(\.\d+)*)\b", " ", text)
    text = re.sub(r"^\s*(#+|\d+\.|[-*])\s", " ", text, flags=re.M)  # headings / list markers
    text = re.sub(r"\b\d{4}-\d{2}-\d{2}\b", " ", text)            # ISO dates
    found = []
    for m in NUM_RE.finditer(text):
        tok = m.group(0).strip()
        base = tok.rstrip("%kKmMbBn ").replace(",", "")
        try: val = float(base)
        except ValueError: continue
        if re.fullmatch(r"(19|20)\d{2}", base): continue           # years
        mult = 1
        suf = tok[len(tok.rstrip("kKmMbBn")):].lower()
        if suf.startswith("k"): mult = 1e3
        elif suf.startswith("m"): mult = 1e6
        elif suf.startswith("b"): mult = 1e9
        found.append((tok, val * mult, tok.endswith("%")))
    return found

def traced(val, is_pct, claim_vals):
    for cv in claim_vals:
        for cand in ([cv, cv * 100] if is_pct else [cv]):
            if cand == 0 and val == 0: return True
            if cand and abs(val - cand) <= max(0.0051 * abs(cand), 0.051):  # allows display rounding
                return True
    return False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data_file"); ap.add_argument("claims")
    ap.add_argument("--report"); ap.add_argument("--header-row", type=int, default=1)
    ap.add_argument("--tol", type=float, default=0.005, help="relative tolerance, default 0.5%%")
    a = ap.parse_args()
    book = Book(a.data_file, a.header_row)
    claims = json.load(open(a.claims))
    done, rows, failed = {}, [], 0
    for c in claims:
        cid = c["id"]
        try:
            got = compute(book, c, done); done[cid] = got
            ok = close(float(c["value"]), got, a.tol)
            status = "PASS" if ok else "FAIL"
        except Exception as e:
            got, status = None, f"ERROR: {e}"
        failed += status != "PASS"
        rows.append((cid, c.get("claim", ""), c["value"], got, status))
    print("## Claim audit\n\n| ID | Claim | Stated | Recomputed | Status |\n|---|---|---|---|---|")
    for cid, cl, st, got, status in rows:
        g = "-" if got is None else f"{got:,.4f}".rstrip("0").rstrip(".")
        print(f"| {cid} | {cl} | {st} | {g} | {status} |")
    untraced = []
    if a.report:
        vals = [float(c["value"]) for c in claims] + list(done.values())
        for tok, val, pct in report_numbers(open(a.report, encoding="utf-8").read()):
            if not traced(val, pct, vals):
                untraced.append(tok)
        print("\n## Numbers in report without a claim\n")
        print("\n".join(f"- UNTRACED: `{t}`" for t in untraced) if untraced else "None - every number is traced.")
    total_bad = failed + len(untraced)
    print(f"\n**Result:** {'PASS' if total_bad == 0 else 'FAIL'} - {len(claims)} claims, {failed} failed, {len(untraced)} untraced numbers")
    sys.exit(1 if total_bad else 0)

if __name__ == "__main__":
    main()

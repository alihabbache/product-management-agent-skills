# claims.json format

Every number that appears in the report must have one entry. `audit_claims.py` recomputes each entry from the source file, independently of the analysis code.

```json
[
  {"id": "c1", "claim": "Total revenue", "value": 1250000,
   "source": {"sheet": "Data", "column": "Revenue", "op": "sum"}},

  {"id": "c2", "claim": "EMEA revenue", "value": 410000,
   "source": {"sheet": "Data", "column": "Revenue", "op": "sum",
              "where": [{"column": "Region", "op": "==", "value": "EMEA"}]}},

  {"id": "c3", "claim": "EMEA share of revenue", "value": 0.328,
   "source": {"op": "formula", "expr": "c2 / c1", "refs": ["c1", "c2"]}},

  {"id": "c4", "claim": "Q3 target", "value": 300000,
   "source": {"sheet": "Targets", "range": "B7", "op": "value"}},

  {"id": "c5", "claim": "Open deals", "value": 42,
   "source": {"sheet": "Pipeline", "column": "Deal ID", "op": "count_nonblank",
              "where": [{"column": "Stage", "op": "!=", "value": "Closed"}]}}
]
```

## Source fields
- `sheet`: sheet name exactly as in the workbook (`csv` for CSV files).
- Either `column` (header text in the header row) with optional `where`, or `range` (A1 notation, e.g. `C2:C200` or `B7`).
- `op`: `value` (single cell), `sum`, `mean`, `median`, `min`, `max`, `count` (numeric cells), `count_nonblank`, `count_rows`, or `formula`.
- `where` ops: `==`, `!=`, `>`, `>=`, `<`, `<=`, `in` (value is a list). Multiple conditions are ANDed.
- `formula`: `expr` is arithmetic over earlier claim IDs listed in `refs`. List the referenced claims first.

## Value conventions
- Store full-precision raw values (e.g. `0.328`, not `"32.8%"`). The audit tolerates display rounding and matches percentages written as `32.8%` against `0.328`.
- The report may show `1.25M` or `1,250,000`; both trace to `1250000`.
- Numbers in backticks, cell references, years, quarters (`Q3`), dates and list or heading markers are ignored by the untraced-number scan.

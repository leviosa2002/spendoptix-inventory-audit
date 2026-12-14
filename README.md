# SpendOptix Take-Home — Inventory Intelligence

Junior Product Manager take-home. Making the "Discover Inventory" export
trustworthy for a media planner.

## Structure
```
data/
  raw/       discover_inventory_raw.csv, audience_tv9hindi.csv
  cleaned/   discover_inventory_cleaned.csv   (generated)
code/
  clean_inventory.py                          (normalize + dedupe + flags)
docs/
  data_audit.md       full issue list, top-5 ranking, assumptions
  row_verification.md evidence for the 3 verified rows
  pm_thinking.md      planner-query answer (half page)
  report.md           2-page master write-up
  ai-usage.md         AI usage disclosure
```

## Reproduce the cleaned file
```
python code/clean_inventory.py
```
Writes `data/cleaned/discover_inventory_cleaned.csv` and prints the audience
split totals per dimension (household income = 101% → flagged).

## What the cleaning script does
- Canonicalizes brand names so duplicate publishers are recognized
  (NDTV / ndtv.com / ndtv.in, Dainik Bhaskar / bhaskar.com, Way2News, ...).
- Splits/standardizes `platform` + `environment`; flags combined values
  (`Web|mWeb`, `App|OTT`, `Mobile OTT`) instead of guessing.
- Normalizes language to primary + extra tokens.
- Flags walled-garden domains, default-looking ₹60 floors, language/brand
  mismatches, and content-quality risks.
- Validates the audience split percentages per dimension.

## Deliverables status
- [x] Data audit + cleaned file + assumptions + top-5 ranking
- [x] Verify 3 rows against public sources
- [x] PM thinking (half page)
- [x] Bonus script (normalize + dedupe + flags: `code/clean_inventory.py`)
- [x] 2-page report + submission package

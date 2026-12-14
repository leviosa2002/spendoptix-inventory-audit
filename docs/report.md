# SpendOptix — Inventory Intelligence (Take-Home)

**By:** Ankit Prasad

**Premise:** the same OTT/CTV/web inventory is described differently across
platforms, so a planner cannot trust the "Discover Inventory" view. I treated
every row as guilty until verified, cleaned it without inventing values, and
checked three rows against public sources.

**Files:** cleaned data → `data/cleaned/discover_inventory_cleaned.csv` (generated
by `code/clean_inventory.py`); full audit → `docs/data_audit.md`; row checks →
`docs/row_verification.md`; query design → `docs/pm_thinking.md`; AI use →
`docs/ai-usage.md`.

---

## 1. Problems found (full list in `data_audit.md`)

Grouped: **identity/duplicates** (NDTV ×3, Dainik Bhaskar ×2, Way2News ×2,
JioHotstar ×2, Meta ×2), **sellability** (walled gardens sold as open display),
**taxonomy** (Web/mWeb, App,OTT, "Mobile OTT"), **language** (order, "Multilingual",
"+ Hindi", Zee News = "Punjabi"), **numbers** (mixed reach precision; ₹60
default floor on 8/16 rows), **audience split** (income = 101%; panel is for
tv9hindi.com, not in inventory; marginals only; no source/date), **missing fields**
(geo, device, per-row demographics, seller, content category, canonical IDs).

### Top 5 by impact on planner trust / campaign
1. **Walled gardens (facebook.com, whatsapp.com) presented as open display** —
   planner thinks they can buy Meta in DV360; wasted budget, invalid comparison.
2. **Duplicate/aliased publishers with no canonical ID** — double-counted reach
   (e.g. NDTV 45M + 18M is not 63M), duplicate buys, misallocated budget.
3. **Environment taxonomy too coarse/wrong** — "Web/mWeb", "App, OTT" mean a
   "mobile" filter cannot be honored → wrong-device targeting.
4. **Missing data for the planner's real query** (geo/state, device, cross-tab
   demographics, seller) — the console structurally can't answer "UP, women 25–34".
5. **Audience-split integrity** — income sums to 101%, the panel is for a domain
   not in the inventory, and there's no source/method → decisions on shaky data.

---

## 2. Verification of three rows (evidence in `row_verification.md`)

Fetched 2026-12-14.
- **ndtv.com (row 9):** ads.txt present, `OWNERDOMAIN=ndtv.com`. Genuinely
  programmatic — Google Ad Manager + PubMatic (165691), Rubicon (25472),
  Xandr/AppNexus (11901), OpenX, TripleLift, Amazon (all DIRECT) + resellers.
  Row hides the seller path and over-coarse environment.
- **ndtv.in (row 10):** ads.txt is **identical to ndtv.com** (same owner/IDs) →
  same property → the 18M row **double-counts** NDTV reach. Clearest duplicate.
- **bhaskar.com (row 6):** ads.txt present, programmatic (Google + AppNexus 8209,
  Rubicon 9144, Teads, Index, PubMatic 69363, OpenX, Yahoo — DIRECT). But
  **language "Marathi" is wrong**: the flagship is Hindi (Marathi = Divya Marathi,
  separate domain).
- Contrast — **facebook.com (row 3):** no ads.txt (HTTP 400) because it's a
  **walled garden**; not buyable as open display in DV360 (and `whatsapp.com` has
  no web display inventory at all).

---

## 3. PM thinking — "Hindi news, mobile, UP, women 25–34, floor < ₹100"

**Show exact matches first**, ranked by *usable* UP · mobile · women 25–34 reach,
then lowest floor, then seller confidence. **Then near-matches**, each labelled
with the constraint that fails ("no UP split", "mobile-agnostic"), so the planner
trades requirements consciously. **Walled gardens / unverified sellers last**,
greyed with the reason.

Each card shows a **✓/✗ constraint checklist**, **relevant reach only** (not the
national headline), **app vs mweb**, floor CPM (verified vs default), **seller +
ads.txt badge**, and **audience provenance**.

**Console must add:** geo/state, device split, cross-tabbed (gender×age×geo)
audience, content category, seller/exchange + verification status, canonical
property IDs, and normalized language codes. (Full version in `pm_thinking.md`.)

---

## 4. Assumptions (see `data_audit.md` for all)
- Same brand, different surface = distinct rows, linked by `dedupe_group=brand`
  so brand-level reporting never double-counts.
- `ndtv.in`/`ndtv.com` = same brand, flagged likely duplicate; `Mobile OTT` and
  `Web/mWeb` split but flagged **ambiguous** rather than guessed.
- Language split into primary+extra; missing values not invented; `Multilingual`
  kept with a flag.
- ₹60 floors flagged likely default, not corrected. Walled gardens marked
  non-open but **kept and flagged**, not silently dropped. Reach not imputed.
- Audience income total (101%) flagged, not silently rescaled.

## 5. AI usage
Product thinking is mine; AI executed and drafted under my direction — see
`docs/ai-usage.md`.

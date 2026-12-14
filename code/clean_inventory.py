"""
clean_inventory.py
-------------------
Normalizes the SpendOptix "Discover Inventory" export for planner use.

What it does:
  * Splits/standardizes the messy `platform` + `environment` taxonomy.
  * Canonicalizes brand names so the same publisher is recognized
    (NDTV / ndtv.com / ndtv.in, Dainik Bhaskar / bhaskar.com, Way2News, ...).
  * Normalizes language into primary + extra tokens.
  * Flags known trust problems (walled-garden domains, ambiguous
    environment, default-looking ₹60 floors, language mismatches).
  * Validates the audience split percentages per dimension.

It does NOT invent values: ambiguous cells are split + flagged, not guessed.

Usage:  python code/clean_inventory.py
Output: data/cleaned/discover_inventory_cleaned.csv
"""

import csv
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "data", "raw", "discover_inventory_raw.csv")
AUD = os.path.join(BASE, "data", "raw", "audience_tv9hindi.csv")
OUT = os.path.join(BASE, "data", "cleaned", "discover_inventory_cleaned.csv")

# --- canonicalization maps ------------------------------------------------
BRAND = {
    "JioHotstar": "JioHotstar",
    "facebook.com": "Meta",
    "whatsapp.com": "Meta",
    "Netflix": "Netflix",
    "bhaskar.com": "Dainik Bhaskar",
    "Dainik Bhaskar": "Dainik Bhaskar",
    "Zee News": "Zee News",
    "ndtv.com": "NDTV",
    "ndtv.in": "NDTV",
    "NDTV": "NDTV",
    "Way2News": "Way2News",
    "Way2News - Short News App": "Way2News",
    "dailyhunt.in": "Dailyhunt",
    "Roblox": "Roblox",
    "sarkariresult.com": "SarkariResult",
}

PROPERTY = {
    "JioHotstar": "JioHotstar",
    "facebook.com": "facebook.com",
    "whatsapp.com": "whatsapp.com",
    "Netflix": "Netflix",
    "bhaskar.com": "bhaskar.com",
    "Dainik Bhaskar": "Dainik Bhaskar (app)",
    "Zee News": "Zee News (app)",
    "ndtv.com": "ndtv.com",
    "ndtv.in": "ndtv.in",
    "NDTV": "NDTV (app)",
    "Way2News": "Way2News",
    "Way2News - Short News App": "Way2News (app)",
    "dailyhunt.in": "dailyhunt.in",
    "Roblox": "Roblox (app)",
    "sarkariresult.com": "sarkariresult.com",
}

# Domain-style walled gardens: not buyable as open programmatic display.
WALLED_GARDEN = {"facebook.com", "whatsapp.com"}

# Environment cells that combine two surfaces cannot be split with certainty.
AMBIGUOUS_ENV = {"App, OTT", "Web/mWeb"}


def norm_language(raw):
    """Return (primary, extra, flag)."""
    s = (raw or "").strip()
    flags = []
    if s.lower() == "multilingual":
        return "Multilingual", "", "non_actionable_language"
    if "+" in s:
        s_clean = s.replace("+", ",")
        flags.append("plus_sign_format")
    else:
        s_clean = s
    parts = [p.strip() for p in s_clean.split(",") if p.strip()]
    if not parts:
        return "", "", "missing_language"
    primary = parts[0]
    extra = "; ".join(parts[1:])
    return primary, extra, "; ".join(flags)


def split_env(raw):
    """Return (environment_clean, ambiguous_bool)."""
    s = (raw or "").strip()
    if s in AMBIGUOUS_ENV:
        return s.replace(", ", "|").replace("/", "|"), True
    return s, False


def floor_flag(cpm):
    try:
        v = float(cpm)
    except ValueError:
        return "non_numeric_floor"
    return "round_default_floor_60" if v == 60 else ""


def main():
    rows = []
    with open(RAW, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    # duplicate brand counts (for de-dupe visibility)
    brand_counts = {}
    for r in rows:
        b = BRAND.get(r["site_or_app"], r["site_or_app"])
        brand_counts[b] = brand_counts.get(b, 0) + 1

    out_rows = []
    for r in rows:
        site = r["site_or_app"]
        brand = BRAND.get(site, site)
        prop = PROPERTY.get(site, site)
        env_clean, env_ambig = split_env(r["environment"])
        lang_primary, lang_extra, lang_flag = norm_language(r["language"])
        walled = site in WALLED_GARDEN
        prog_open = "N" if walled else "Unknown"

        flags = []
        if walled:
            flags.append("walled_garden_not_open_programmatic")
        if env_ambig:
            flags.append("environment_ambiguous_combined")
        if brand_counts.get(brand, 0) > 1:
            flags.append("brand_has_multiple_rows")
        if lang_flag:
            flags.append(lang_flag)
        if site == "Zee News":
            flags.append("language_brand_mismatch")
        ff = floor_flag(r["floor_cpm_inr"])
        if ff:
            flags.append(ff)
        if site in ("Roblox", "sarkariresult.com"):
            flags.append("content_quality_review")

        out_rows.append({
            "row": r["row"],
            "site_or_app_raw": site,
            "platform_raw": r["platform"],
            "environment_raw": r["environment"],
            "media_type": r["media_type"],
            "religion_placeholder": "",  # keep schema stable; unused
        })

        out_rows[-1].update({
            "brand": brand,
            "property": prop,
            "platform_clean": {"Mobile OTT": "Mobile OTT (ambiguous)"}.get(
                r["platform"], r["platform"]),
            "environment_clean": env_clean,
            "environment_ambiguous": "Y" if env_ambig else "N",
            "reach_m": r["reach_m"],
            "floor_cpm_inr": r["floor_cpm_inr"],
            "language_primary": lang_primary,
            "language_extra": lang_extra,
            "is_walled_garden": "Y" if walled else "N",
            "programmatic_open": prog_open,
            "dedupe_group": brand,
            "quality_flags": "; ".join(flags),
        })
        # drop placeholder
        del out_rows[-1]["religion_placeholder"]

    # infer brain: preserve original column order intent
    field_order = [
        "row", "brand", "property", "site_or_app_raw", "platform_raw",
        "platform_clean", "environment_raw", "environment_clean",
        "environment_ambiguous", "media_type", "reach_m", "floor_cpm_inr",
        "language_primary", "language_extra", "is_walled_garden",
        "programmatic_open", "dedupe_group", "quality_flags",
    ]

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=field_order)
        w.writeheader()
        for row in out_rows:
            w.writerow({k: row.get(k, "") for k in field_order})

    print(f"Wrote {OUT} ({len(out_rows)} rows)")

    # --- audience validation ---------------------------------------------
    if os.path.exists(AUD):
        sums = {}
        with open(AUD, newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                d = row["dimension"]
                sums[d] = sums.get(d, 0) + float(row["share_pct"])
        print("\nAudience split totals (should each be 100):")
        for d, total in sums.items():
            status = "OK" if abs(total - 100) < 0.01 else "PROBLEM"
            print(f"  {d:18s} = {total:g}%  [{status}]")


if __name__ == "__main__":
    main()

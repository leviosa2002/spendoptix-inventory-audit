# PM Thinking — "Hindi news, mobile, Uttar Pradesh, women 25–34, floor under ₹100"

**Read the query as 6 constraints:** language = Hindi · content = News ·
device = Mobile (in-app + mobile web) · geography = Uttar Pradesh · audience =
Women 25–34 · price = floor CPM < ₹100.

### What the planner should see (in this order)
1. **Exact matches first** — rows that satisfy all six constraints, ranked by:
   (a) usable **UP reach within women 25–34** (not national reach), then
   (b) **lowest floor CPM**, then (c) seller confidence.
2. **Near matches next**, each visibly labelled with *which* constraint fails
   ("Hindi news · mobile · **no UP split**", "UP ✓ but **mobile-agnostic**"),
   so the planner can consciously trade a requirement instead of silently
   getting the wrong audience.
3. **Excluded / risky last** — walled gardens, unverified sellers, or
   non-programmatic rows, greyed with the reason ("not open programmatic").

### What each result card must show
- **Constraint checklist** — ✓/✗ per requirement, so trust is legible.
- **Relevant reach only** — estimated UP · mobile · women 25–34, not the 45M headline.
- **Environment as app vs mweb**, not "Web/mWeb".
- **Floor CPM** + whether it's a verified rate or a default.
- **Seller + verification badge** (ads.txt/sellers.json checked → which SSP/exchange).
- **Audience data provenance** — source, method, date, and confidence.

### What data the console needs (and lacks today)
| Need | Why | Current gap |
|------|-----|-------------|
| **Geo/state dimension** | "Uttar Pradesh" filter | No geo field at all |
| **Device split (app vs mweb)** | "mobile" filter | only "Web/mWeb" / "App, OTT" |
| **Audience cross-tabs (gender×age×geo)** | "women 25–34" in UP | only marginals, unreachable to the row |
| **Content category** | "news" filter | none (gaming/results mixed in) |
| **Seller / exchange + ads.txt status** | buy-path trust | absent |
| **Canonical property IDs** | dedupe + correct reach | no IDs; aliases double-count |
| **Normalized language codes** | "Hindi" filter | "Multilingual", free text |

**One-line answer:** the console should return *exact-fit inventory ranked by the
audience the planner actually asked for*, with a transparent "what matched / what
didn't" card — and to do that it must first collect geo, device, cross-tabbed
audience, content category, and seller/verification data, none of which the
current export has.

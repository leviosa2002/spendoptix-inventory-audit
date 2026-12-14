# Row Verification vs Public Sources

Fetched 2026-12-14. Rows chosen to cover three cases: a genuine open-web
publisher, a "duplicate" domain, and a walled garden.

---

## Row 9 — `ndtv.com` (Web · Web/mWeb · Display · 45M · ₹80 · English)

**Source:** `https://www.ndtv.com/ads.txt` → HTTP 200, present.
`OWNERDOMAIN=ndtv.com`, `#Last Updated: Dec-2026`.

**Is it sold programmatically?** Yes — heavily.
- Direct sellers include: **Google Ad Manager** (many `pub-…` IDs, DIRECT),
  **PubMatic** `165691` DIRECT, **Rubicon/Magnite** `25472` DIRECT,
  **Xandr/AppNexus** `11901` DIRECT, **OpenX** `540225743` DIRECT,
  **TripleLift** `11817` DIRECT, **Amazon APS** `2e7e1587-…` DIRECT,
  **Taboola** (multiple DIRECT).
- Plus many RESELLER entries (PubMatic, Rubicon, Index Exchange, etc.).

**What the row gets right:** it really is programmatic display, via Google +
multiple SSPs (direct and reseller). The ₹80 / 45M are plausible for an
English news site.

**What the row gets wrong / hides:**
- `environment = Web/mWeb` is too coarse — it cannot separate desktop vs mobile,
  which a planner needs (see PM task).
- The seller path is hidden — a planner can't see *which* SSP/DV360 deal this is.
- Not wrong in the row itself, but: NDTV appears **3×** (see Row 10).

---

## Row 10 — `ndtv.in` (Web · Web/mWeb · Display · 18M · ₹60 · English)

**Source:** `https://www.ndtv.in/ads.txt` → HTTP 200.

**Finding:** the ads.txt is **essentially identical to ndtv.com** — same
`OWNERDOMAIN=ndtv.com`, same `pub-…` Google IDs, same PubMatic/Rubicon/OpenX
direct lines, same "Last Updated: Dec-2026".

**Conclusion:** `ndtv.in` serves the **same owner's** ads.txt as `ndtv.com` →
it is the **same property**, not separate inventory. Listing it as its own row
with **18M reach** **double-counts** NDTV's audience (45M + 18M is not a real
63M). This is the single clearest "duplicate" in the data.

---

## Row 6 — `bhaskar.com` (Web · Web/mWeb · Display · 31.5M · ₹60 · Marathi)

**Source:** `https://www.bhaskar.com/ads.txt` → HTTP 200, `#Ads.txt bhaskar.com`.

**Is it sold programmatically?** Yes.
- Direct: **Google Ad Manager** (multiple `pub-…`), **AppNexus** `8209` DIRECT,
  **Rubicon/Magnite** `9144` DIRECT, **Teads** `10948`/`23388` DIRECT,
  **Index Exchange** `187023` DIRECT, **PubMatic** `69363` DIRECT,
  **OpenX** `556580513` DIRECT, **Yahoo** `55131` DIRECT.
- Plus a large reseller tail.

**What the row gets wrong:**
- **`language = Marathi` is wrong/oversimplified.** `bhaskar.com` is the flagship
  of **Dainik Bhaskar**, whose main edition is **Hindi** (with separate Gujarati
  "Divya Bhaskar" and Marathi "Divya Marathi" editions on their own domains).
  Labelling the main Hindi property "Marathi" would route a Hindi campaign to the
  wrong/absent audience — a direct targeting error.

---

## Row 3 — `facebook.com` (Web · Web/mWeb · Display · 315M · ₹80 · English)

**Source:** `https://www.facebook.com/ads.txt` → **HTTP 400 (no ads.txt).**

**Finding:** there is no open `ads.txt` for facebook.com because it is a
**walled garden**. Meta inventory is bought through **Meta Ads Manager / the
Meta audience network**, not as open-exchange display inside DV360.

**Why the row is dangerous:** a planner reading "facebook.com · Web · Display ·
₹80" concludes they can buy Facebook's 315M web audience programmatically in
DV360. They cannot. (Note: you *will* see `facebook.com, …` lines inside other
publishers' ads.txt — that's Meta **Audience Network** acting as an ad system on
*those* sites, not proof that facebook.com's own inventory is open.)

**Same category:** `whatsapp.com` (row 4). WhatsApp has **no** web display ad
inventory at all, so the row is not just non-programmatic — it is fictional.

---

## Summary table

| Row | Property | Really programmatic? | Seller path (direct examples) | What the row gets wrong |
|-----|----------|----------------------|-------------------------------|--------------------------|
| 9 | ndtv.com | Yes | Google Ad Manager, PubMatic 165691, Rubicon 25472, Xandr 11901, OpenX, TripleLift, Amazon | Environment too coarse; no seller shown |
| 10 | ndtv.in | Yes, but **duplicate of ndtv.com** | identical ads.txt to ndtv.com | **Double-counts reach (18M)** |
| 6 | bhaskar.com | Yes | Google, AppNexus 8209, Rubicon 9144, Teads, Index, PubMatic 69363, OpenX, Yahoo | **Language "Marathi" wrong — flagship is Hindi** |
| 3 | facebook.com | **No (walled garden)** | n/a — no open ads.txt (HTTP 400) | Sold as open display; it isn't (and WhatsApp row is fictional) |

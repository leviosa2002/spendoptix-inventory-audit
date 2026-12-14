# AI Usage Disclosure

**Prepared by:** Ankit Prasad

The product thinking in this submission is mine. When I first read the
assignment I identified the issues in the rows and the audience split (walled
gardens, duplicate publisher aliases, weak environment taxonomy, the 101%
income total, the tv9hindi.com panel not being in the inventory, missing
geo/device/demographic fields, etc.). I also decided the top-5 ranking and its
rationale, chose which rows to verify and what "correct" should look like,
defined the planner-result ordering, and made all judgement calls on
assumptions and edge cases. I did not have time to act on all of this myself,
so I directed an AI assistant to execute it under my instructions.

**How AI was used (as an execution tool, under my direction):**

- **Drafting / formatting** — turning my analysis into the written audit,
  assumptions list, and report prose.
- **Code** — writing the cleaning/normalization script (`code/clean_inventory.py`)
  and the dedupe logic I specified.
- **Source lookup** — helping locate and parse public files (ads.txt,
  app-ads.txt, sellers.json, app stores, publisher sites) for the three
  rows I chose to verify.
- **Structure** — scaffolding the repo and the cleaned-file schema.

AI did **not** make the product decisions. It carried out work I specified,
and I reviewed and approved the output. Everything here I can explain and
defend in the walkthrough.

Tools used: DeepSeek V4.1 Flash.
Where used: cleaned-data formatting, doc drafting, the cleaning script, and
public-source lookup for row verification.

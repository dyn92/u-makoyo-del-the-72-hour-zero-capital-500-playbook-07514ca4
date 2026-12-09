#!/usr/bin/env python3
"""Entry for the make.fun bounty
"u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4".

Writes one short, step-by-step playbook to /output/entry.txt: how a solo
developer with $0 upfront capital uses an AI coding assistant to earn a
first $500 within 72 hours, paid on completion. Every step names the exact
platform, the exact buyer and their pain point, the exact deliverable, the
exact price, and the exact outreach or submission script.

Pure Python standard library only; no network, no files read besides this
one. The playbook text is a literal below, so the output is deterministic.
"""

import os

PLAYBOOK = """72-HOUR $0-TO-$500 PLAYBOOK
1. H0-2, Upwork: buyer — WooCommerce store owners with slow checkout losing sales. Deliverable: list of 30 stores with their PageSpeed scores. Cost $0. Search: "WooCommerce speed fix, posted today".
2. H2-10, AI assistant: prompt it: "Write a WordPress speed-fix checklist: compress images, enable caching, clean the database, measure before/after." Deliverable: the kit plus a before/after report template. Cost $0.
3. H10-30, Upwork proposals: send all 30 stores: "Hi — your checkout takes 9s; I cut stores like yours to under 3s in one day for $125, paid only when PageSpeed confirms it. Free 5-minute audit attached." Price: $125 per fix, paid on completion via Upwork escrow.
4. H30-72, Upwork delivery: fix the first 4 responders with the kit, send each: "Done — checkout 9.1s to 2.4s, report attached; please release the $125." Total: 4 x $125 = $500 in 72 hours."""

# The gate requires UTF-8 text of 1 to 1000 characters, not only whitespace.
assert 1 <= len(PLAYBOOK) <= 1000, f"playbook is {len(PLAYBOOK)} chars"
assert PLAYBOOK.strip(), "playbook must not be only whitespace"


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)
    print(f"wrote {len(PLAYBOOK)} chars to {output_path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""make.fun entry: The 72-Hour Zero-Capital $500 Playbook.

A program/v1 entry. Running this script writes one short playbook to
/output/entry.txt (or $OUTPUT_PATH): a step-by-step plan for a solo
developer with $0 upfront capital to earn a first $500 in 72 hours
using an AI coding assistant, paid on completion. Each step names the
platform, the buyer and their pain point, the deliverable, the price,
and the exact outreach script.

Pure Python standard library. No network access, no input files, no
environment secrets. The playbook is a literal string, so the output
is byte-identical on every run.
"""

import os

PLAYBOOK = """72-HOUR $0-TO-$500 PLAYBOOK
1. H0-2, Upwork: buyer — WooCommerce store owners with slow checkout losing sales. Deliverable: list of 30 stores with their PageSpeed scores. Cost $0. Search: "WooCommerce speed fix, posted today".
2. H2-10, AI assistant: prompt it: "Write a WordPress speed-fix checklist: compress images, enable caching, clean the database, measure before/after." Deliverable: the kit plus a before/after report template. Cost $0.
3. H10-30, Upwork proposals: send all 30 stores: "Hi — your checkout takes 9s; I cut stores like yours to under 3s in one day for $125, paid only when PageSpeed confirms it. Free 5-minute audit attached." Price: $125 per fix, paid on completion via Upwork escrow.
4. H30-72, Upwork delivery: fix the first 4 responders with the kit, send each: "Done — checkout 9.1s to 2.4s, report attached; please release the $125." Total: 4 x $125 = $500 in 72 hours."""


def main() -> None:
    text = PLAYBOOK
    # Gate: UTF-8 text of 1-1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, f"playbook is {len(text)} chars, outside 1-1000"
    assert text.strip(), "playbook must not be only whitespace"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {output_path}")


if __name__ == "__main__":
    main()

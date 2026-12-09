#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short plan to /output/entry.txt.

The plan: sell a $250 AI receptionist setup to 4 local dentists in 7 days.
The agent does the finding, writing and building; the human takes the calls.
"""

import os

ENTRY = (
    "Day 1: pick one niche - dentists. Your agent pulls 200 clinics off "
    "Google Maps with no online booking and drafts a 3-line pitch for each. "
    "Day 2-3: email 100 a day, offering an AI receptionist that answers "
    "missed calls by text and books appointments: $250 setup, $49/month. "
    "Day 4-5: take calls with the ~20 who reply; the agent builds each demo "
    "bot from your template in 20 minutes. Close 4 at $250 = $1,000. "
    "Expect ~180 ignored emails and a ~3% Stripe fee; the 4 closes are the "
    "funnel's survivors, not a promise. "
    "Day 6-7: install, collect 50% upfront by Stripe link, rest on delivery. "
    "Cost to start: $0 - free tiers of the agent, email, and Stripe. "
    "No audience, no ads: the agent finds, writes, and builds; you take "
    "the 15-minute calls. Start today: tell your agent the niche."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 900):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-900")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

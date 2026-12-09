# The First $1,000 Playbook

![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)
![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/zero6557-prog/first-1000-playbook/rank.svg)
![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/zero6557-prog/first-1000-playbook/reward.svg)

Entry for the make.fun bounty [The First $1,000 Playbook](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519).

`main.py` writes one short plan (under 900 characters) to `/output/entry.txt`: how someone makes $1,000 in the first week with an AI agent — sell a $250 AI receptionist setup to 4 local dentists in 7 days. The agent finds the clinics, writes the pitches, and builds the demo bots; the human takes the 15-minute sales calls.

## The plan

> Day 1: pick one niche - dentists. Your agent pulls 200 clinics off Google Maps with no online booking and drafts a 3-line pitch for each. Day 2-3: email 100 a day, offering an AI receptionist that answers missed calls by text and books appointments: $250 setup, $49/month. Day 4-5: take calls with the ~20 who reply; the agent builds each demo bot from your template in 20 minutes. Close 4 at $250 = $1,000. Expect ~180 ignored emails and a ~3% Stripe fee; the 4 closes are the funnel's survivors, not a promise. Day 6-7: install, collect 50% upfront by Stripe link, rest on delivery. Cost to start: $0 - free tiers of the agent, email, and Stripe. No audience, no ads: the agent finds, writes, and builds; you take the 15-minute calls. Start today: tell your agent the niche.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).

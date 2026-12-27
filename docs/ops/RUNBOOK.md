# with KORU operations runbook (from 2026-12-14)

The 12/13 strategy reset changed what the scheduled runs do. This file is the source of truth for every run.
Strategy doc: Claude Docs "with KORU 0ベース戦略見直し" (section "12/13 Yuと合意した形").

## What we make now
- **Track A (main, Claude alone):** guides that stop a traveler from losing out.
  1. "How eating out in Japan works" guides (house rules, ticket machines, otoshi, queues, booking and cancel fees, shoes off, kids, smoking, payment, last order, New Year...).
  2. Area guides for Akihabara, Kanda and Ueno ("where to eat without regret": famous shops + their rules + what to order + the catch).
  Facts: shop rules from the shop's official site opened in Chrome, with the check date. General rules from public bodies (JNTO, government, Tokyo Metropolitan Government).
  Tone: "this is how it works, here's how not to lose out". Never "mind your manners" or "use our app".
- **Track B (owner visits, 5 shops a month):** a "visited" article per shop: what it's like, what was ordered, price, wait, seats, the catch, the owner's words if asked.
  Start with the Tokyo shops already marked `yu_pick` in data/shops.json. New visits are added on top.
- **SNS = the doorway.** Every post is cut from a published article (carousel first, reel 1-2 a week). Max 1 post a day.
  No more daily stock-video reels (last one 12/17).
- **Not now:** sponsors, sales pitches, the owner's name or face.

## Daily editorial run (08:00 JST, send_later chain in the main session)
1. `git pull`; read this file, docs/needs_backlog.md, state/fact_checks.json, state/visits.json.
2. If the owner sent visit material (photos, memo, owner answers) → write the Track B article first (publish within 2 days).
3. Otherwise follow the weekly rhythm:
   | Day (JST) | Work |
   | --- | --- |
   | Mon, Thu | Publish one Track A article (site/guide/<id>/), add it to site/guide/ index, the `<!--guides-->` block on site/index.html (the Instagram profile link lands there; keep the 4 most useful now), sitemap, tips link if relevant. |
   | Tue, Fri | Cut one SNS post from the newest article (carousel; reel at most twice a week). |
   | Wed | Fact refresh: re-open the official sites of 3-5 shops cited in guides whose check is oldest (>30 days first); fix pages; update state/fact_checks.json. |
   | Sat | Needs research: read recent traveler questions (forums, comments seen in follow runs, DMs) about eating in Akihabara/Kanda/Ueno; add rows to docs/needs_backlog.md; pick the next 2 article topics. |
   | Sun | Light day: queue check only (the weekly review runs separately). |
4. Every article page gets read tracking: `<script src="../../config.js">` + the open/end/shop/src snippet with id `g_<slug>` (see site/guide/house-rules/).
5. Log a 2-3 line editor memo in docs/experiments/pdca.md. Tell the owner in short Japanese only when something was published or needs a decision.
6. Re-schedule tomorrow's 08:00 run with send_later (same text).

## Follow / reply runs (21:20 and 06:20 JST, send_later chain) — unchanged, plus one step
- If Instagram is logged in as another account, switch to koru.tokyo_guide with the account switcher (Yu 12/15 OK). Never type a password; if the switcher asks for one, stop and tell Yu. On the logged-out screen, clicking the saved koru.tokyo_guide profile is OK too (Yu 12/28); if that leads to a password or a code, stop there.
- Same rules as before (account must be koru.tokyo_guide; stop on warnings; follows 75/day 30/3h; comments 5/day; DM replies within a day for food questions; no cold DMs).
- **New:** every traveler question seen (DMs, comments on our posts, comments read while looking for candidates) is added as one line to docs/needs_backlog.md under "Questions seen" (date, area, question in short, source type; no handles).
- DM answers may link to the matching guide with `?via=dm`.

## Data we collect
| Data | Where | Who / when |
| --- | --- | --- |
| Instagram reach, saves, shares, followers | state/insights.json, docs/pdca/summary.md | insights workflow, daily (kicked at 00:03 JST) |
| Article reads: open / read to end / tap shop / tap source | Google Sheet "Koru planner DB" → sheet `events` (event `g_<slug>_open` etc., `_ig` = opened from Instagram, `_dm` = from a DM link) | page beacons; read weekly via Google Drive |
| Traveler questions | docs/needs_backlog.md "Questions seen" | follow runs + Saturday research |
| DM questions and answers | state/follows.json dm_log | follow runs |
| Fact freshness | state/fact_checks.json (shop, page, last official check) | Wednesday refresh |
| Owner visits | state/visits.json (shop, date, material received, article status) | when material arrives |

## Weekly numbers (Monday review)
1. Articles published this week / total.
2. Article opens, read-to-end rate, shop taps (from `events`).
3. Instagram: saves + shares per post, profile views, follower change.
4. Questions received (DM + comments) and how many we answered.
5. Visits done this month (target 5) and articles from them.
6. Facts older than 30 days.
Decide one change for next week. First Monday of the month: also send the owner 5 visit candidates (Akihabara / Kanda / Ueno) with why each, and a 1-month review.

## Owner (Yu) tasks
- Visit about 5 shops a month (candidates arrive on the 1st). Send in chat: photos/videos, and a short memo:
  what you ordered + price / how long you waited / seat type / what surprised you / anything to warn people about.
- If the shop isn't busy, ask up to 3 things (optional): first-timer order? since when / name or building story? what should overseas guests know? — and whether it's OK to quote.
- Keep Instagram on a browser logged in as koru.tokyo_guide (Mac Chrome, or switch Windows Chrome back) so the follow/reply runs work.
- Gates only: payments, logins, big scope changes.

## Name rule (12/13 agreement, applied 12/22)

The publisher's name and face never appear in public: not in articles, shop pages, captions, DMs or comments. No "— Yu" sign-off. Write "the editor" or "with KORU". Older documents that say otherwise (EDITORIAL.md, old specs) are superseded by this.

## Moving the site address (approved by Yu 12/28)

Create the free GitHub organization `withkoru` (fallback `withkoru-tokyo`) in Yu's Chrome, accepting GitHub's terms on his OK; passwords, codes and CAPTCHAs are his. Then move the public site there, run `tools/set_base.py <new address> --write`, rebuild, check videos still publish, and make the old address forward to the new one. Last step: send Yu the new link for the Instagram profile.

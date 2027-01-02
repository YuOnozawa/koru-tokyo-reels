# PDCA board — @koru.tokyo_guide (theme: challenge)

Rule: every 2–3 days one hypothesis gets a verdict. Kill fast, double down fast. Log every test here.
North-star: followers. Leading indicators (per reel, from insights): **completion = avg watch time ÷ length**, reach, shares (sends), saves, follows.
Decision rule (until we have more volume): a variant "wins" if completion is ≥30% higher than baseline on ≥3 reels, or it produces follows when baseline produces none.

## Baseline (11/2–11/4, v2 text-card reels, n≈20)
- Reach ~100 per reel, flat. Saves/shares ~0. Follows 0. Followers 4.
- Avg watch ~2–3.8 s on 25–40 s reels → completion ~8–12%.
- First real-photo reel (f_02 ginkgo, 15.7 s): avg watch 4.7 s → ~30%. Real-photo izakaya (f_03, 26.6 s): 3.3 s → ~12%.
- Read: Instagram gives every reel ~100 test views; nothing is earning a second push. Retention is the bottleneck, not posting volume.

## Running / queued tests
| # | Hypothesis | Variant vs control | Dates | Metric | Status |
|---|---|---|---|---|---|
| E1 | Content type drives follows | hacks vs shops vs roundups (v2) | 11/2–11/5 | follower Δ/day | ended early: all ~100 reach, 0 follows → no signal; format is the bottleneck |
| E2 | Fast real-footage format (v3) beats text cards | same scripts as v3 (stock footage, 1–2 s cuts, word captions) vs v2 rounds | 11/6–11/7 vs 11/3–11/4 | completion, reach | running |
| E3 | Shorter wins: ≤12 s single-hook loops beat 20–30 s | 7–12 s "one fact" loops vs 20 s v3 | from 11/8 | completion, reach, shares | queued |
| E4 | Real-life (Yu photos) beats stock | Yu-photo reels vs stock v3 | ongoing as photos arrive | completion | collecting |
| E5 | Comment-bait ending ("which one? 1–4") lifts comments → reach | CTA A/B | from 11/9 | comments, reach | queued |
| E6 | Search pages bring planner users | 31 /find/ pages live 11/4 | weekly | plan_print, *_ig vs web | waiting on Search Console |

## Log
- 2026-11-05: Yu: "PDCAと仮説検証をバンバン、チャレンジがテーマ". Ended E1 early, launched E2 by converting the 11/6–11/7 queue to v3 with stock footage.
- 2026-11-05 (Yu: change from today): 11/5 10:00/13:00/21:00 also switched to v3. 11/6-11/7: 12 reels v3 + caption factorial (H4 question line, H5 comment ask, H6 hashtag count). 11/8: 4 short loops (H3), guess-the-price quiz (H8/H9), silent text+music (H8), POV (H8), stock-footage local moves. Scoreboard auto-updates after the daily insights run.
- 2026-11-06 production run: queued 11/9 s_05_cash (H3 short loop, cash-only 68/299) and b_10_ginkgo_ueno (H11 A: decision-settling seasonal; first-line search sentence). Added H11. Held the 11/6 proposals A (comment→DM) and C (Yu footage) until Yu agrees.
- 2026-11-06: Yu approved all 11/6 proposals. A (comment→DM map) wired: ?via=dm tagging + area links, H12 on b_10 (11/9). PR #2 merge blocked for this session (needs Yu's click). Account Status: all green (no reach limits). Synthetic persona panel tried: no predictive signal beyond video length (see tools/panel/README.md); kept as QA reviewer, forecasts logged for prospective scoring.
- 2026-11-06: PR #2 merged by Yu. Live check: opened the planner with ?via=test → events sheet row 'planner_open_test 1' (test traffic is tagged _test, so no manual subtraction needed). Funnel events now live: planner_open, plan_print, shop_page_click, shop_map_click, route_map_click (+ _ig / _dm suffixes).
- 2026-11-08 production run — verdicts: H1 v3 beats v2 (completion 17% vs 11%, n=15/24, +57%) → v2 stopped; 22 v2 reels for 11/10-16 moved to queue_hold.json (to be remade as v3 only if the topic is still worth it). H4 question line, H6 hashtag count, H7 posting hour: no clear difference (keep testing passively, no more dedicated slots). H5: both arms 0 comments, so no verdict despite the scoreboard's "+inf%" (it is reading saves; fix the metric). Signal to double down: late-night topic (c_08: 4 shares, 2 saves, 3 likes on 140 reach) → 11/10 = three late-night reels (≤15 s where possible).
- 2026-11-08: queued 11/10 late-night series n_02 (07:00, H12 A comment AKIBA), n_03 (13:00, 7.5 s loop), n_04 (21:00, H12 B). New H13: open-at-this-hour topic → saves+shares.
- 2026-11-10 production run — read: c_08 late-night list kept growing (reach 322, saves 4, shares 4): the only reel so far to get a second push. H3 short loops: completion 48% vs 17% but fewer seconds watched (≈3 s) and the same reach (~124) → shorts don't earn more distribution; keep a few, not the priority. H4 "statement beats question" (+44% reach) is carried by c_08 alone; treat as not proven. H12: b_10 (Comment UENO) got 0 comments in 24 h. Link taps still 0. Panel forecasts: no predictive value (tools/panel/README.md).
- Decision: double down on "open after 10pm" lists by area (c_08 format, ~20 s, 4 spots): 11/11 Ueno (Comment UENO), Asakusa (link in bio), Kanda (Comment KANDA).

## 2026-11-12 format change (Yu: 「投稿の形式変えなきゃじゃね？」「勝ち筋ほんとに見えてんのか？」)
- Check: 50 reels, median reach 108, 86% in 90–145 regardless of topic; avg watch 3.6s of ~24s (17%); 50 reels → 18 saves, 7 shares, 0 comments; link taps 0/day. Topic A/B inside one template can't find a win: the template itself fails the first 3 seconds.
- Yu: theme need not be fixed; magazine branding is good; target = adult travelers staying in Tokyo, fairly affluent, don't want a bad meal or to waste money, want delicious over cheap & fun; cheap spots OK as 番外編 (Extra); "店よりも見せ方".
- Act: stopped AI-voice + stock-footage reels. New format: magazine carousels "KORU · Tokyo Field Notes" (tools/carousel). Issues: No.03 Domannaka (11/12 12:00, Yu photos), No.04 Five dinners worth booking (11/12 20:00), Extra 01 Tenkaippin (11/13 19:00). Held: midnight list (mixed with cheap/smoking spots).
- New tests: H14 carousel vs old reel (reach), H15 no-fail vs cheap&fun (saves/reach). Kill rule: if 6 carousels also sit near 100 reach, Instagram stops being the main channel → Search/Maps.

## 2026-11-12 fact fixes from Yu (Domannaka Akihabara Bettei)
- Uni hand roll has NO caviar. Potato-salad tower is topped with shaved CHEESE, not bonito. Fixed in data/shops.json, site/planner/shops.json, c_03 spec + caption.
- Already posted with the caviar error: f_03_domannaka reel (caption + on-screen "UNI + CAVIAR"). API can't edit captions; needs a manual caption edit or archive.
- Taste note from Yu: don't feature trivia like "fresh wasabi in a cup" as the selling point of a dish. Lead with what makes the dish worth ordering.
- Rule: describe only what is visible in Yu's photo or confirmed by Yu; never infer toppings.

## 2026-11-12 08:00 production run (編集長メモ)
- Numbers: no new-format issue has posted yet (first: c_03 Domannaka reel 11/12 12:00, carousel 20:00), so H14/H15/H16 have n=0. Account (11/11 15:05 UTC): 28-day reach 471, profile views 4, link taps 0, engaged 2 — still the old-template baseline. First read on 11/14; kill-rule check after the 6th new issue (11/17).
- Made: Extra 03 「サウナのあとで」 Spa Metsa Otaka (Yu's photos, jumps the queue per plan) → 11/18; No.07 「店で使う十のひとこと」 Ten lines → 11/19.
- Extra 03 facts re-checked on the official site (prices, hours) + FAQ. New house rules found that the old sp_02 reel didn't have: towels are NOT included (¥300 set), lounge wear only with the rock-bath ticket, tattoos only if two of their cover stickers hide them, no outside drinks. These are exactly the "don't fail" details for our reader.
- No.07 has no shops, so no map/review pages (they apply to shop issues). Romaji is set as the big second line of each card, not the small print.
- Fixes: cover masthead — "番外編 EXTRA 0x" touched the KORU logo; covers now show "EXTRA 0x" (番外編 is already in the cover headline). x_01/x_02 covers re-rendered. render.py rules: start / jp_size / en_size / per-item cap. reel.py: zoom_only (page files), pages shown whole are held 1.5 s more.
- Balance note: 3 Extras (x_01–x_03) among 8 issues. Next run should bring main 'no-fail' issues (No.08 東の鰻, No.09 夜10時からの晩ごはん) so H15 gets an A arm.

## 2026-11-12 cadence: 2 issues a day (Yu: 「試験だからもっと出してみない？」)
- Slots (JST): issue A reel 12:00 + carousel 20:00; issue B carousel 08:00 + reel 17:00. Today: c_03 (A) + c_05 (B, 17:00/22:00).
- Queue compressed: the 8 built issues now run 11/12–11/15 (was 11/12–11/19). Six new-format issues are out by 11/14, so the kill-rule read moves up to ~11/16.
- Production runs become daily (2 issues per run). Posting hour becomes a passive variable (08/12/17/20/22).

- 2026-11-12 (same day): made No.08 東の鰻 (A, 11/16) and No.09 夜10時からの晩ごはん (B, 11/16). Tabelog score/count, 20-latest-review themes and house rules saved in shops.json.
- Stale late-night facts found while re-checking (Tabelog, Nov 12): Hon-Tosaya now closes 23:00 (food LO 22:00), not 2:00; Coffee Lodge Akaishi now 9:00–20:00, not 3:00; Daitoryo 23:30, not 24:00. Already-posted reels with the old hours: c_08_late (Akaishi), n_04_midnight (Akaishi, Daitoryo), n_06_asakusa_late (Akaishi, Hon-Tosaya). Suggest Yu archives them with the other old reels. Rule: late-night hours are re-checked within 7 days of posting.
- Scheduling: a production reminder for 11/14 08:00 (old every-2-days chain) could not be cancelled from here; when it fires, do the normal daily run and do NOT schedule another 2-day reminder.

## 2026-11-12 app redesign (Yu: 「アプリ側のデザインも変えないとだね？」)
- The web app (GitHub Pages) now wears the magazine look: site/koru.css is loaded last on all 340 pages and re-maps each page's
  own tokens to paper/ink/red/yellow, square corners, flat ink borders, heavy Noto Sans JP headings, "with KORU" masthead on the nav.
  Fonts: Dela Gothic One / DotGothic16 → Noto Sans JP 900 / Archivo. Builders (build_shop_pages.py, sitenav.py, planner.js) patched so rebuilds keep it.
- Home rebranded: "with KORU — 日本を旅する人の、食の手帖。" + 最新号 strip (issues already out, JST). New page /issues/ with every page of every issue.
  tools/build_issues.py runs in the Pages workflow, which now also runs daily at 00:03 JST.
- Funnel to watch: home_open → issues/ visits, link taps from the bio.

## 2026-11-12 shop pages shaped like an AI answer card (Yu shared ChatGPT's restaurant card)
- ChatGPT answers "where to eat" with: rating + sources, what people say, notable menu, atmosphere, good-to-know (price, booking, English menu),
  and it flagged that hours differ between sources. Our edge for being the cited source: first-hand, dated facts and house rules.
- Shop pages now have the same sections, magazine-styled: 評判 WHAT PEOPLE SAY (Tabelog score/count + our dated 20-review summary, never quoted),
  注目のメニュー WHAT TO ORDER, 知っておきたいこと GOOD TO KNOW (facts + checked house rules + 'checked on' date). Titles now '| with KORU'.
- Next: fill review_summary / house_rules for more shops (13/306 now), Yu's picks first; watch Search Console + referrals from chatgpt.com.

## 2026-11-12 21:20 bug: reel skipped as a "duplicate" of its carousel
- r_f_00_about (19:00) was recorded as already posted (it matched f_00_about's caption start) and its video was archived; nothing posted.
  Same would have hit c_03 (20:00) and c_05 (22:00). Cause: already_posted() compared only the first 80 chars, and a reel and the carousel
  of one issue share the opening. Fix: compare start AND end (the tails differ). r_f_00_about re-queued, video re-pushed.

## 2026-11-13 08:00 production run (編集長メモ)
- First numbers for the new format (insights 11/12 23:01 UTC, 11–19 h after posting):
  - Magazine reels: r_c_03 reach 15 (avg watch 4.0 s), r_c_05 32 (3.2 s), r_f_00 16 (2.7 s).
  - Old AI-voice reels at a similar age: reach 100–150 (avg watch 3.5–6.5 s).
  - Carousels: reach 1–2 each (only ~11 followers see them; carousels get no non-follower push yet). Saves 0, shares 0.
  - Account: profile views 4 → 31/day (follow/like rounds are working), link taps still 0, followers 9 → 11.
- Read: the magazine reels are getting ~1/5 of the old reels' first push. Likely causes: a still, page-turning video looks like a slideshow
  (weak first second, no motion, no voice), and 7 posts in one day split what little push there is. Carousels need followers first.
- Kill rule check (6 new-format issues by 11/14): already below 100. Proposal to Yu (style decision, his call):
  (a) keep the magazine for carousels + the app (reference, saves, AI/search), (b) test one reel variant with a moving first 2 s
  (Yu's own photo, full-bleed push-in + one big question as the hook) and 15–20 s total, (c) put more weight on the shop pages for Google/ChatGPT.
- Made: No.10 神保町、カレーの名店 (A, 11/17) and No.11 Yuが通う、秋葉原の昼 (B, 11/17). Tabelog score/review themes/house rules for 11 shops into shops.json.
  Conflicting hours found and recorded (Onihei dinner, Ippekoppe Monday closure, Minogasa weekends) — Tabelog Nov 2026 used, noted in shops.json.

## 2026-11-14 08:00 production run (編集長メモ)
- Numbers (insights 11/13 23:01 UTC): followers 14 (+1). Account reach 83/day, profile views 21, link taps 0, engaged 2.
  - Reels, new format, ~8–19 h old: r_c_04 reach 10 (avg watch 1.0 s), r_x_01 7 (2.4 s), r_f_01 8 (1.0 s). Day-old: r_c_05 39 (2.8 s), r_f_00 20 (2.6 s), r_c_03 16 (3.8 s).
  - Carousels: reach 1–4. Saves 0, shares 0 on everything since 11/12.
  - Old AI-voice reels (11/10–11): 103–152 reach, avg watch 3.5–6.6 s.
- Read: no improvement; the magazine reels hold at ~10–40 reach and the watch time on list-type covers (c_04, f_01) is ~1 s, i.e. people
  swipe on the first frame. The Tenkaippin Extra (photo) holds 2.4 s and c_03 (Yu's food photos) 3.8 s: Yu's photos keep people longer than type covers.
  This supports proposal (b) (moving first 2 s on a real photo + a question), still waiting for Yu's go.
- Made: No.12 浅草の一日 (A, 11/18: reel 12:00, carousel 20:00) and No.13 上野、ゆっくり (B, 11/18: carousel 08:00, reel 17:00).
  10 shops updated in shops.json (Tabelog score/count, 20-review themes, house rules, checked 2026-11-14).
  Corrections: Imahan lunch can't be booked, no seating 14:30–16:00, last entry 19:00 (official site); Umezono now 10:00–17:00 weekdays
  (was 10–20), cash only; Miyako is Tue–Sat 12:00 start, closed Mon + 1st/3rd Sun (was 3rd Sun only); Mihashi weekends to 19:30.

## 2026-11-14 10:00 reels switched to hook reels (Yu: "go, from today")
- Why: page-flip reels reach 7-39 (avg watch 1.0-3.8 s) vs 100-150 for the old reels; type-only covers are swiped in ~1 s.
- New tools/carousel/hook.py: 0-2.4 s the question in big type over a moving Yu photo (red ground when no photo), one 2.3 s beat per
  dish/shop (Yu photo, or the issue's own list row as a clip), then the cover + "続きはカルーセルで" + SAVE. 14-17 s. Caption line 1 = the question.
- Rebuilt every queued reel from today: r_c_06 (12:00), r_x_02 (17:00), then 11/15-11/18. Carousels unchanged.
- Read after 2 days (11/16 08:00 run): reach and avg watch of r_c_06 / r_x_02 / r_c_07 / r_x_03 vs 7-39 and 1-3.8 s. Target: back to 100+.

## 2026-11-15 08:00 production run
- Hook reels, first numbers (insights 11/14 23:01 UTC): r_x_02 noodles reach 113 in 14 h (avg watch 3.1 s);
  r_c_06 Kanazawa 52 in 20 h (1.5 s). Page-flip reels were 8–39. Account reach 203/day (was 83–115). Followers 14.
  Read: the hook format brings reach back toward the old 100–150; watch time still short on Kanazawa (station-night
  first frame was replaced by crab, still 1.5 s). Keep hook reels; compare r_c_07 (type-only, no photo) tonight.
- Carousels still reach 1–4 (followers only). Saves/shares 0 everywhere.
- Made: No.14 東京の朝ごはん (11/19 A) and No.15 神田のそば (11/20 B). 9 shops checked on Tabelog (Shin-Tagoto opens 6:30, not 6:00).
- Kita-Senju Extra 04 moved to 11/16 B on Yu's word; No.09 late to 11/19 B.

## 2026-11-16 08:00 production run
- Insights 11/15 23:01 UTC. Hook reels so far: r_x_02 noodles 115 (3.2 s), r_c_06 Kanazawa 53 (1.9 s), r_x_03 sauna 10 (3.0 s),
  r_c_07 ten lines (type-only) 4 (2.1 s). Account reach/day 152–204. Followers 14. Saves/shares still 0.
- Read: big spread. The two with real food photos of famous bowls/crab did best; the sauna (photo) and the type-only reel did badly.
  Hypothesis: the first frame needs a dish people recognize (ramen, crab) — a lounge/wings or a red type card doesn't stop the scroll.
  Next test: for type-only issues, open on Yu's best food photo that fits the theme, if any; otherwise keep type and see 2 more.
- Made: No.16 上野の喫茶店 (11/20 A; smoking/non-smoking is the useful fact) and Extra 05 蔵前のおやつ (11/21 B). 8 shops checked.

## 2026-11-17 01:40 reel covers (Yu: 赤いトップ画のリールは再生が低い)
- Cause: hook reels without a photo started on a flat red frame with the text still sliding in, so the grid/feed thumbnail was a blank red tile.
  r_c_07 (red) 4 plays, r_c_08 eel (red) ~50; photo-led reels 115.
- Fix: hook.py now shows the question from frame 0, uses the issue's own cover (blurred, darkened) instead of flat red, adds the issue tag,
  and saves site/covers/r_<id>.jpg; ig.py sends it as cover_url. All 9 unposted reels rebuilt; dryrun with cover_url FINISHED.
- Covers for the two posted red reels sent to Yu to set by hand in the app.
- Still true: real food photos win. Ask Yu for photos; for type-only issues, test whether the new cover lifts plays.

## 2026-11-17 08:00 production run (no new issues today)
- Insights 11/16 23:01 UTC. Hook reels: Kita-Senju (Yu's croquette photo) reach 110, avg watch 3.1 s, 1 save (first save since the format change);
  eel (red type card first frame) 45 (1.8 s). Earlier: noodles 115, Kanazawa 53, sauna 12, ten lines 4. Followers 15 (+1). Account reach/day ~165.
- Read: Yu's food photos as the first frame = ~110 reach, every time. Type-only = 4–45. The new covers (text from frame 0, cover_url)
  start with r_c_10 today 12:00 — compare r_c_10/11/12 against 45.
- Not made today: Mac Chrome was not connected (only the Windows browser, which we never use), so Tabelog review counts could not be
  taken the usual way; WebFetch gives only rough counts. The queue is full through 11/21, so 11/22 is left for the next run.

## 2026-11-18 08:00 production run
- Insights 11/17 15:05 UTC. Hook reels: r_x_04 Kita-Senju 111 (3.1 s, 1 save), noodles 115 (3.2 s), eel 70 (1.5 s; was 45), sauna 12,
  ten lines 4. First type-only reels with the new cover (text from frame 0, cover_url): r_c_10 Jimbocho 13 in 11 h (1.4 s),
  r_c_11 Yu's regulars 6 in 7 h (3.6 s, 1 save). Account reach/day 151–167. Followers 15. Carousels reach 1–3.
- Read: the new cover did not lift type-only reels (13 vs eel 45→70 at a similar age). The lever is Yu's food photo, not the cover design.
  Yu's Okinawa issues (x_06–x_09, 11/18–11/24 B) all open on his photos: expect ~110 each. Type-only A issues stay a weak spot.
  Next test: once 11/19–11/21 numbers are in, compare B (Yu photos) vs A (type) on the same days.
- Made: No.17 浅草の天ぷら (中清・葵丸進, 11/22 A) and No.18 秋葉原で一杯 (赤津加・とら八, 11/23 A). Two shops each:
  Tabelog review lists for 大黒家/三定/尾張屋/殿 did not load without Mac Chrome; issues use only shops with 20-review counts.
  Useful facts found: 葵丸進 takes no bookings from overseas travelers; 赤津加 ¥450 cover vs とら八 none.

## 2026-11-19 08:00 Yu: 「ぜんっぜん数字伸びてなくね？」 — test: reel cover_url off
- Fact: every reel since cover_url started (11/17) is low: Jimbocho 18, regulars 9, Asakusa 4, Naha Kokabu (Yu's photo!) 4.
  Before: Yu-photo reels 110–115, eel 70, Kanazawa 53. Account reach/day fell from 150–200 to 29 (11/18). Followers 15 → 14. Likes 0 on every post.
- Two changes landed at the same time: (a) custom cover_url on reels from 11/17, (b) no follow/like runs since 11/15 (Mac Chrome offline).
- Test (reversible): cover_url removed from all 12 unposted reels (kept as cover_off). The first frame already shows the question over the photo,
  so the grid thumbnail is not a blank red tile any more. Read r_c_14 (11/19 12:00) and r_x_07 (17:00) after 6 h and 24 h vs 4.
  If reach stays under 20 with no cover, the cause is (b) or distribution; restart follow runs when Mac Chrome is back.

## 2026-11-19 08:00 production run — no new issues on purpose
- Numbers are in the memo above (reels 4–18 since 11/17, account reach 29/day, followers 14, likes 0 on all posts).
- Decision: do not add more type-only A issues until the cover_url test reads (r_c_14 12:00, r_x_07 17:00 today).
  The queue is full through 11/23 plus 11/24 B and 11/25 B (Yu's Okinawa extras); 11/24 A and 11/25 A stay open for tomorrow's run.
- Tomorrow: if reach comes back without cover_url → keep it off, resume normal production. If not → propose to Yu: fewer posts
  (1 issue/day), Yu-photo issues first, and restart follow runs (needs Mac Chrome).

## 2026-11-19 deeper read (Yu: 分析が浅い。フォローなしでも150あった。市場調査は？)
- Correction: account reach "29" on 11/18 was a partial-day value (period resets 08:00 UTC). Full days were 150–200 through 11/17.
- Correction: reels reach at 6 h is not final (noodles 14 → 113 at 14 h). r_x_06/r_c_12 must be read at 24 h+.
- The real break is 11/12, not 11/17. Before 11/12: 20 of 20 reels got 100–150 (one 325), with stock footage + voiceover, little on-screen text,
  even on days with no follow runs. From 11/12 (magazine relaunch: reels built from text-heavy pages, then hook reels with big type):
  only 3 of 16 reels got ~110 (noodles, Kita-Senju, eel 70), the rest 4–39. Carousels 0–5 (followers only).
- Instagram's own eligibility page lists, as not recommended: reels "where text covers most of the screen", visibly recycled content,
  unoriginal/aggregated content; Account Status shows whether an account/post may be recommended. Mosseri: hashtags don't add reach;
  cap of 5 hashtags since Dec 2025. Top signals: watch time, likes per reach, sends per reach.
- New hypothesis: our post-11/12 reels are text-led (question blocks, list-row clips, slide pages) → often skipped for non-follower recommendation.
- Done: hashtags trimmed to 5 on 10 queued captions. cover_url test stays.
- Asked Yu: check Account Status (Settings → Account → Account status → "content may not be recommended").
- Proposed test (needs Yu's go): reels led by moving pictures, text under ~15% of the screen, short subtitle line only; Yu sends 5–10 s clips.
- 11/19 test started: tools/carousel/clean.py (Yu's photo full screen, one small subtitle box, text <10% of the frame).
  Rebuilt r_x_07 (11/19 17:00), r_x_08, r_x_09, r_x_10 in this format. Control: hook reels with Yu photos (x_02 115, x_04 111, x_06 4?, x_03 12).
  Type-only reels stay as hook reels for now (Koru-card version looked weak). Read each at 24 h.

## 2026-11-20 08:00 production run (new loop: docs/pdca/)
- Retro numbers in docs/pdca/summary.md: v1 (10/21–11/11, stock video or photos + AI voice, no music) 70/75 hit, median 108;
  everything since 11/12 (music, stills, text-led) 2/16. Benchmarks (tokyocheapo, paolofromtokyo…): all top reels are real video.
- Made (reel only, A slots): r_v_01 late night near Ueno/Akihabara (11/24 12:00), r_v_02 Sunday closures 96/310 (11/25 12:00).
  Both = free stock video (Mixkit) + AI voice + one small subtitle (H5). Topics chosen for H3 (late night = our best ever, 321).
- Running: H2 r_x_07 (clean + music) reads 11/20 18:00; H1 r_x_08–10 (clean photo + AI voice) from 11/21; H5 r_v_01–02 from 11/24.

## 2026-11-21 08:00 production run
- summary.md: v1 (AI voice, no music) 91/98 hit, median 110; every music reel since 11/12 2/18; H2 (clean + music) 3. Carousels 18 of 18 under 5.
- Made (reel only, 11/26): r_v_03 cash only (77 of 310 places say cash only), r_v_04 breakfast before 8am — same topic as r_c_14 (hook + music = 3),
  so the only change is the format (H5: stock video + AI voice + one subtitle). Carousels paused for these slots (reach 0–3).
- Follow runs back on (Windows Chrome): ronakbhaiyajee followed back 8 h after our comment.

## 2026-11-22 08:00 production run
- Early reads: r_x_08 (Yu photo + AI voice, H1) 10 at 10 h; Ueno reel 5 at 15 h. H1 reads at 24 h (18:00 today).
- Made 11/27 (reel only): r_h4_01 seat charge (Akatsuka ¥450 vs Torahachi none), r_h4_02 closed Mondays (50/310) in the exact v1 format
  (tools/app_reel/compose_v3.py: stock video + AI voice + big text + chips, 7–11 s). If this format still gets ~100, the cause is our new
  formats; if it doesn't, the account/time changed (H4).

## 2026-11-23 08:00 production run
- summary.md (11/22 19:50 UTC): v1 91/98 batch, median 110; music arms median 3–32; H1 r_x_08 17. Followers 18. Early: r_c_17 Asakusa tempura 27 at 12 h (music arm control).
- Today the T2 arm starts: r_h4_01 seat charge 12:00, r_h4_03 Kuramae 17:00 (exact v1 format). First real read of "is it the format or the account?" = 11/24 evening.
- Made 11/28 (reel only, both inside running arms, one change each): r_v_05 Asakusa sweets (H5: stock video + AI voice; concrete dish + price,
  Kokonoe ¥160 / Umezono ¥703), r_h4_04 Kamiya Bar (H4a v1 format; Denki Bran ¥400, buy tickets first, cash only). H5 n=5, H4a n=5 (incl. r_h6_01).
- Stock: pulled the other 22 Mixkit clips from the stock-video release (autumn leaves, tea, sushi-making, ramen) — no beef/sukiyaki footage, so wagyu topics wait.

## 2026-11-24 08:00 production run
- First T2 read: r_h4_01 seat charge (exact v1 format) **112 reach at ~11 h** — first reel past the 80 test batch since 11/12. r_h4_03 Kuramae sweets, same format, 8 at 6 h.
  So the v1 format can still pass the batch (account isn't blocked); the topic seems to matter too: a surprising rule/charge beat a list of sweets shops. Final read at 24 h.
- Made 11/29 (reel only, v1 format, one change = topic type): r_h4_05 cover charges (Budouya ¥660 / Torisu ¥400+tax / Kurofunetei none) — repeats the winning topic family;
  r_h4_06 smoking inside kissaten (8 places on our list; Bonaru smoke-free) — another surprising rule.
- If both pass 80 and the list-type reels don't: next week = v1 format + "rules/costs travelers don't expect" as the main series.

## 2026-11-25 08:00 production run
- 24 h reads: r_h4_01 seat charge (v1 format) **112**; r_h4_03 Kuramae sweets (v1 format) 9. **r_v_01 late night (H5 stock video + AI voice) 136 at 19 h, avg watch 8.0 s, 2 saves, 1 share** — best since 11/12.
  r_x_09 Naha (Yu photos + voice) 27 at 14 h; carousels still 0. Followers 20 (+2 follow-backs from comments).
- Pattern so far: both winners open with a traveler's problem ("charged for a seat?", "hungry after 10pm?"); both losers were "here are some shops" lists. Format matters less than the opening problem.
- Made 11/30: r_v_06 "eating alone in Akihabara? sit at the counter" (H5, problem framing), r_h4_07 "travelling with kids? some places say no" (v1 format, rule topic).

## 2026-11-26 08:00 production run
- H5 (stock video + AI voice): r_v_01 late night 138 (24 h), r_v_02 Sunday 106 at 18 h — 2 of 2 past the batch; watch 7.9 s / 5.8 s vs v1's 3.7 s. Saves and shares appear only on these.
- Photo + voice: r_x_09 59, r_x_10 8 at 13 h. Carousels 0–1 (28 of 28 under 80). Followers 21.
- Made 12/1: r_v_07 vegetarian near Akihabara (H5, problem), r_h4_08 can tourists book? (v1, rule — Aoi Marushin takes no bookings from overseas travelers).

## 2026-11-27 08:00 production run
- H5 (stock video + AI voice, problem opening): r_v_01 138, r_v_02 106, r_v_03 cash only 114 at 18 h, r_v_04 breakfast 67 at 13 h. 3–4 of 4 past the batch; median watch 6.8 s.
  Photo + voice (v4) is 0/3 (median 17). Carousels 0/28. Followers 21.
- Decision until the 11/29 retro: H5 is the main reel format. Made 12/2 as two H5 reels: "hungry at 3pm?" (115 of ~300 places closed at 3pm) and "Asakusa lunch under ¥1,000".
- Still no 1,000+ hit. Next lever to test after the retro: hook strength (first 1 s) and posting more H5 per day vs carousels.

## 2026-11-28 08:00 production run
- Since 11/22, reels that open with a traveler's problem or a rule: r_v_01 138, r_v_02 107, r_v_03 115, r_v_04 75, r_h4_01 113, r_h6_01 98 at 17 h, r_h4_02 Monday 117 at 12 h. 6 of 7 past the batch.
  List-type openers: r_h4_03 9. Photo + voice 0/3. Followers 23 (+8 since 11/20).
- Made 12/3: r_v_10 "out of cash? 3 places that take cards" (H5), r_h4_09 "open until 11, last order 10" (v1, rule: 91 of 106 shops stop orders 30+ min early).
- Watch today: r_v_05 Asakusa sweets is a list opener in the H5 format — if it stays under 80, the opener matters more than the format.

## 2026-11-29 08:00 production run
- r_v_05 Asakusa sweets (H5 format, but a "here are shops" opener): 34 at 16 h. r_h4_04 Kamiya Bar (v1, "a bar since 1880"): 85 at 11 h. r_h4_02 Monday 123.
  Same format, weak opener, low reach: the opener (problem / rule) matters more than the format. H5 4 reels: 3 of 4 past the batch, median 110. Followers 25.
- 11/29 with Yu: buyer = adults dining at ¥4,000+ places (docs/sales/plan.md, by simulation on our shop data). Reels now also serve that reader.
- Made 12/4 (both H5, problem opener, upper-band rules checked on Tabelog 11/29): r_v_11 "read the small print before you book" (solo = phone only, counter 13+, courses only),
  r_v_12 "10% service charge?" (Isegen after 4pm, Kameya otoshi only with alcohol, Kurofunetei none).
- Watch: do upper-band rule reels reach as far as cheap-eats ones (late night 138, cash only 115)? If not, reach reels stay broad and the upper-band content lives on the sales page.

## 2026-11-30 08:00 production run
- summary.md (11/29 20:41 UTC): v1 replica 3/4 batch (median 108), H5 3/5 (median 106), carousels 0/28. Early: r_h4_05 cover 157 at 11 h, r_h4_06 smoking 121 at 6 h — both rule/charge openers in the v1 format, both past the batch. Followers 25+ (drodriguezpb_ followed back after a comment).
- Yu 11/30: check shop facts on the shop's official site (open it in Chrome) — did so for the 12/2–12/4 fixes (all confirmed; Akimitsu caption fixed to 1 min from TX exit A1).
- Made 12/5: r_v_13 "New Year: check the dates" (H5, T3 timely; Komagata Dozeu closed Dec 31 + 5 December days, HOMMAGE closed Dec 29–Jan 1, special menu Dec 16–Jan 6), r_h4_10 "phone-only bookings" (v1, Izuei: phone only, weekdays 15:00–16:30 eel only).
- Note: most shops' 2026–27 year-end notices are not up yet (Izuei and Kurofunetei pages still show last year). A second year-end reel waits until mid-December.

## 2026-12-01 08:00 production run
- summary.md (11/30 15:04 UTC): v1 replica (H4) 5/6 past the batch, median 118, best 167; H5 3/5, median 106; carousels 0/28. Pending r_v_06 solo ramen 111 at 5 h. No ≥1,000 yet.
- Made 12/6 (facts from official sites in Chrome): r_v_14 Christmas week menu (H5, T3 timely; Ueno Seiyoken Grill Dec 18–25 except 21, lunch ¥12,000 / dinner ¥25,000 + service) and r_h4_11 Edo no-windows rule (v1; Komagata Dozeu since 1801, set ¥4,980).
- Both aim at the buyer (adults dining at ¥4,000+). Footage swaps: removed a clip with Kobe street signs.

## 2026-12-02 08:00 production run
- summary.md (12/1 15:05 UTC): v1 replica 5/6 past the batch (median 118); H5 now 4/6 (median 110, best 139). r_h4_07 kids 111 at 17 h. Carousels 0/28. No ≥1,000 yet.
- Made 12/7 (buyer topics, official sites in Chrome): r_v_15 "eel bill changes at 4 p.m." (H5; Komagata Maekawa +10% service from 16:00, private room +10%/+15%), r_h4_12 "book by 4 p.m. the day before" (v1; Seiyoken Grill dinner reservation only, closed Mondays).
- Both are money/booking rules at ¥4,000+ places — the same kind of opener (cover charge 157, smoking 121) that passes the batch.

## 2026-12-03 08:00 production run (held)
- summary.md (12/2 15:05 UTC): v1 replica 6/7 past the batch (median 114, best 170); H5 4/7 (median 106). Saves 0–2 per reel; profile visits 1 and link taps 0 in the latest account snapshot. Followers 29.
- Yu 12/3: the purpose is to be relied on by people from overseas; selling is a goal, not the purpose. Strategy is being redone (doc "with KORU マーケティング再設計").
- No new posts made this run: the queue already holds 12/3–12/7 (10 reels). 12/8 waits for Yu's call on the new direction (e.g. a CTA that makes us easy to ask, fewer reels).

## 2026-12-03 marketing rebuild doc done
- Doc "with KORU マーケティング再設計" (Claude Docs) filled: 3C, 100 personas, survey, 12 interviews, AIDMA chart, STP, concept test, 4P, 4-week validation, decisions for Yu, sources.
- Recommendation: free "Ask Yu" window + catch pages first (reliance), paid "Night with Yu" later. Phone booking (C5) dropped.
- Tallies re-run (survey_tally.py, aidma_flow.py) and match the files. Synthetic data = hypotheses only.
- Waiting on Yu: ask window (DM rule), bio, forum answering, Yu on camera, hosting nights, payment later.

## 2026-12-04 production run (editor memo)
- Last 24 h-read reels: r_h4_08 booking 112, r_v_08 3 p.m. 107, r_v_07 vegetarian 38, r_v_09 Asakusa cheap 48; r_v_10 cards 37 at 4 h. Rule / problem topics keep passing the batch (~110); "list" topics (vegetarian, cheap lunch) stall at ~40. Still 0 hits.
- Made 12/8 12:00 r_v_16 late lunch in Ueno (H5; Izuei Honten weekday 15:00–16:30 unaju only + Umegawatei 15:00–17:00 closed; official site re-opened in Mac Chrome 12/4). First day of the one-reel-a-day plan. Dryrun FINISHED, md5 matches.
- Clip QA: 4451 (izakaya signboard) and 4405/4403 (Senso-ji, wrong area for Ueno) swapped out → 4454 / 33237 / 46122.

## 2026-12-05 production run (editor memo)
- 24 h reads: r_v_10 cards 108, r_h4_09 last order 105 (both pass the batch). r_v_12 service charge 85 at 7 h with watch 8.3 s (best watch of the H5 arm); r_v_11 booking small print 11 at 11 h (watch 7.4 s). Buyer topics hold attention; whether they pass the batch is mixed. Still 0 hits.
- Made 12/9 12:00 r_v_17 monkfish hot pot (Isegen, Kanda; official site opened in Mac Chrome 12/5): courses from ¥9,000, +10% from 16:00, chair table guarantee ¥2,000 per group, walk-in seats kept, closed Mondays. Same H5 format; topic = buyer + winter season.
- Dryrun FINISHED, md5 matches. Footage: rain walk / teapot / tea pouring / night city (no food, so no wrong dish).

## 2026-12-06 production run (editor memo)
- 24 h reads: r_v_12 service charge 102 (watch 7.5 s, passes the batch), r_v_11 booking small print 18 (watch 7.4 s). r_h4_10 phone booking 101 at 7 h; r_v_13 New Year 41 at 11 h. Buyer "hidden cost" topics keep high watch time; 2 of 3 passed the batch.
- Made 12/10 12:00 r_v_18 kaiseki cancellation rule (Inshotei, Ueno Park; official site opened in Windows Chrome 12/6 since Mac Chrome was offline): day-before cancel 80%, same day/no-show 100%, private room for two from ¥11,000 dinner / ¥7,800 lunch, no-booking lunch kaiseki LO 14:00. Same H5 format.
- Clip note: mixkit 25094 shows a corgi-like dog in a park; viewers could read it as Koru. Don't use it with Yu/Koru framing. Swapped to 35909.
- Dryrun FINISHED, md5 matches.
- Follow runs 12/5 21:20 and 12/6 06:20 stopped: only Windows Chrome online and logged in to another IG account.

## 2026-12-07 production run (editor memo)
- 24 h reads: r_v_13 New Year 67, r_h4_10 phone booking 103. Early: r_h4_11 no windows 128 @6h (strong start), r_v_14 Christmas 30 @11h (weak). Checked 12:00 vs 17:00 across 21 reels: no clear time effect (both slots range 18–167); topic matters more. Seasonal calendar topics (New Year, Christmas) start weak; concrete "rule at the door" topics pass ~100.
- Made 12/11 12:00 r_v_19 Asakusa Imahan lunch (official site opened in Windows Chrome 12/7; Mac Chrome offline): lunch 11:30–14:30, no bookings, ¥2,200 beef bowl limited to 20 a day, +10% service from ¥5,500 per person. Rule-at-the-door topic, same H5 format. Asakusa clips (Senso-ji) used because the shop is in Asakusa; no food shown.
- Dryrun FINISHED, md5 matches. Follow runs stopped 4 times in a row (other IG account in Windows Chrome).

## 2026-12-08 production run (editor memo)
- 24 h reads: r_h4_11 no windows 137 (1 save, the first save in a while), r_v_14 Christmas 43 (watch 4.3 s). Early: r_v_15 before four 106 @4h (watch 6.3 s). Door rules and "extra charge" topics keep passing; calendar topics (Christmas, New Year) stall.
- Made 12/12 12:00 r_v_20 shoes off (Komagata Dozeu: ground floor tatami floor seating, chairs in the basement, official site read 12/8; Komagata Maekawa: shoes off at the entrance, official 12/2). Door-rule topic, same H5 format, no food on screen.
- Isegen-style "rules" sources: tried Yonekyu (no official site) and Ueno Taishoen (official page has hours only); skipped both.
- Dryrun FINISHED, md5 matches. Follow runs stopped 6 times in a row (other IG account in Windows Chrome, Mac Chrome offline).

## 2026-12-09 production run (editor memo)
- 24 h reads: r_v_15 before four 109 (watch 6.2 s), r_h4_12 book by four 129. Early: r_v_16 late lunch in Ueno 15 @11h, watch 3.4 s (weak). Account reach for 24 h: 147, profile views 1, link taps 0, followers 33.
- Made 12/13 12:00 r_v_21 Kanda Yabu Soba seats (official site in Mac Chrome 12/9): 8 booked seats an hour on the ground floor (book by the day before), the rest first come; upstairs private rooms from ¥12,100, 2 days ahead; closed Wednesdays, LO 20:00. Door-rule topic, same H5 format, no food on screen.
- Data slip fixed: a name match ("Yabu") first wrote Kanda's facts onto Ueno Yabu Soba and Namiki Yabusoba too; restored those two from the previous commit. Match shop entries by exact name from now on.
- Dryrun FINISHED, md5 matches.

## 2026-12-10 production run (editor memo)
- 24 h reads: r_v_16 late lunch Ueno 69 (watch 3.3 s). Early: r_v_17 monkfish 28 @8h (watch 2.1 s). The last two H5 stock reels at 12:00 fell under the batch line. H4 replica reels: 10/11 passed (median 112); H5: 7/14 (median 88).
- Changed ONE thing for 12/14 12:00: format back to H4 v1 replica (big text, speed 1.25, IPA names) — topic held as a door rule: r_h4_13 "closed Mondays" (Seiyoken Grill, Izuei Umegawatei, Isegen closed; Izuei Honten open every day). 12/14 is a Monday. Facts reused from official checks 12/2–12/5.
- Ask window opened 12/9 (Yu OK): "DM me the place and your date" line added to queued captions. 0 question DMs so far. Dryrun FINISHED, md5 matches.

## 2026-12-11 production run (editor memo)
- 24 h reads: r_v_17 monkfish 36 (watch 3.7 s). r_v_18 cancel rule posted 12/10 12:04, insights not in yet. Account 12/10: reach 23, profile views 1, link taps 0, followers 33. The 12:00 H5 stock reels keep falling (69 → 36).
- Made 12/15 12:00 r_h4_14 kids rules (H4 replica, 2nd in a row): HOMMAGE children from elementary school age on the adult course; Asakusa Imahan upstairs rooms junior-high age and up, younger kids on the ground floor. Official facts (11/30, 12/7).
- r_h4_13 (12/14) is the first H4 in the 12:00 slot; decide H4 vs H5 on 12/15 with its 24 h number.
- Follow runs 12/10 21:20 and 12/11 06:20 skipped: no Chrome connected. Question DMs: 0 (and unchecked since 12/10 06:20).
- Dryrun FINISHED, md5 matches.

## 2026-12-12 production run (editor memo)
- 24 h reads: r_v_18 cancel rule 13 (watch 1.1 s, lowest yet). Early: r_v_19 Imahan lunch 56 @11h. Account 12/11: reach 65, profile views 0, link taps 0, followers 33. H5 stock reels at 12:00: 69 → 36 → 13.
- The sandbox had been reset (render/, tts/, fonts/, asr/, videos/ gone). Rebuilt from the repo: render_kit/tts.py + Kokoro model (GitHub release), Google Fonts, clips from the stock-video release. Added tools/setup_render.sh so the next run can rebuild in one step. ASR check not rebuilt this time (same TTS voice and pipeline; frames checked against r_h4_14).
- Made 12/16 12:00 r_h4_15 "Fully booked online? Don't give up" (H4, 3rd in a row): Isegen keeps walk-in seats; Kanda Yabu Soba seats most guests by arrival; Asakusa Imahan lunch takes no bookings. Official facts (12/5, 12/7, 12/9). Gain-framed booking rule.
- Follow runs 12/11 21:20 and 12/12 06:20 stopped: only Windows Chrome, logged in to another IG account. DMs unchecked since 12/10 06:20.
- Dryrun FINISHED, md5 matches.

## 2026-12-13 production run (editor memo)
- 24 h reads: r_v_19 Asakusa Imahan lunch 82, watch 25.1 s, 1 save (best watch time so far; a famous shop + a hard rule: "no lunch bookings, 20 a day"). Early: r_v_20 shoes off 85 @6h. Account 12/12: reach 124, profile views 3, followers 34 (+1). So H5 recovered when the topic was a famous shop with a concrete rule — topic may matter more than format.
- Made 12/17 12:00 r_h4_16 "Meeting friends for dinner? Arrive together" (H4, 4th): Isegen no saving seats when busy, whole group goes in together; Kanda Yabu Soba late = booking cancelled. Official facts (12/5, 12/9).
- Tried Daikokuya Tempura (Asakusa) as a new famous shop: official site would not load (http only); skipped.
- Follow runs stopped 4 times in a row (Windows Chrome logged in to another IG account). DMs unchecked since 12/10 06:20.
- Dryrun FINISHED, md5 matches.

## 12/13 strategy reset (Yu agreed)
- Yu: "stop and rethink from zero". New plan in the Claude Docs doc "with KORU 0ベース戦略見直し" (section "12/13 Yuと合意した形").
- Two tracks. A (main, Claude alone): "how eating out in Japan works" guides + area guides for Akihabara / Kanda / Ueno, facts from official sites only, framed as "this is how it works, here's how not to lose out" (never "mind your manners"). B (Yu, 5 shops/month): visited-shop articles; start with the 16 Tokyo shops Yu already visited (yu_pick).
- Owner questions (only if not busy): what should a first-timer order / since when, origin of name or building / what should overseas guests know. Ask if OK to quote. Articles work without it.
- Sponsors / sales: later (~3 months). Yu's name and face: not shown.
- Daily stock reels: stop after the 4 queued (to 12/17). Follows and DM replies continue.
- A#1 published: site/guide/house-rules/ "The house rules nobody tells you" (11 shops, official-site rules only + JNTO, gov-online tax display, Tokyo smoking ordinance, 2018 no-show report). Linked from tips + sitemap.

## 週次レビュー 2026-12-14
- 記事: 今週1本（house-rules, 12/13）/ 累計1本。読まれ方（events, 12/7–12/13）: g_ イベント 0件（計測は12/13から、まだ記録なし）。
- Instagram（12/7–12/13 のリール8本）: リーチ 14〜131、保存 計1（今半ランチ）、シェア 0。フォロワー 33→35（+2）。プロフィール表示は日次記録で 0〜3/日。
- 質問: Questions seen 0件、DM 0件（返事 0）。フォロー/返信の回は今週ずっと停止（別アカウントのChrome）。
- 訪問: 12月 0/5（5店 planned）。事実の古さ: 30日超 0/11店。
- 効いたこと: 「有名店＋入口のはっきりしたルール」（神田やぶ 101、今半ランチ 83・保存1・視聴25秒、4時までの予約 131）。季節・一般論（懐石キャンセル 14、あんこう 37）は弱い。リールは保存・プロフィール表示につながっていない。
- 来週変える1つ: 木曜(12/17)の記事を一般ルールではなく「神田エリアガイド」にし、有名店ごとに入口のルール1つを立てる形で書く（今週効いた型を記事に移す）。測るもの: g_ の open と最後まで読んだ率。
- 12/14 (Mon, editorial run): Track A #2 published: site/guide/ueno-old-houses/ (Izuei, Innsyoutei, Seiyoken Grill, Mihashi; history + order + getting in + catch + New Year hours, all official sites, Chrome 12/14). Innsyoutei's proprietress notes used as the "owner's words" (paraphrased). New Year hours added to shops.json. Follow runs still blocked (Windows Chrome on another IG account).
- 12/15 (Tue, editorial run): first SNS post cut from an article: c_19 Ueno old houses carousel (4 pages: cover / 4 shops / New Year hours / checklist), queued 12/18 12:00 (one post a day; 12/14–17 held by the last stock reels). Test S1: does an article-derived post get more saves/shares than the stock-reel median? Read on the next weekly review.
- 12/16 (Wed, fact refresh): re-checked Yakiton Genki, HOMMAGE, Komagata Maekawa, Isegen on their official sites. Fixes in house-rules: Genki allows smoking at all seats (added as the counter-example), Isegen "enter together when busy" + 5–8 chair fee, HOMMAGE booking window (1st of month, up to end of month after next) and Kids Days. Oldest check now Dec 7 (Imahan).
- 12/17 (Thu, editorial run): Track A #3 published: site/guide/kanda-sudacho/ (Isegen 1830, Botan 1897, Kanda Yabu Soba 1880). Botan's own history page is the strongest "owner's story" so far (button shop name, 1923 quake, 1929 rebuild, survived 1945 raids, charcoal not gas, 5th generation). Yabu history attributed to Chiyoda City tourism association (no history on its own site). Next Track A: Akihabara.
- 12/18 (Fri, editorial run): c_20 Kanda carousel cut from guide/kanda-sudacho, queued 12/19 12:00. Page 3 = Botan's story in its own words (name/1929/1945/charcoal) — first post that leads with history. Compare saves/shares with c_19 (12/18, no story page).
- 12/19 (Sat, needs research): strongest timely need = "what is open over New Year" (forum questions + several big-media articles every December). We already hold official New Year hours for Izuei, Umegawatei, Seiyoken Grill, Mihashi, Imahan, HOMMAGE, Kanda Yabu. Next Track A (Mon 12/21): "New Year in Ueno, Asakusa, Kanda: who's open" (re-check each site Mon). Then (Thu 12/24): "Booking in Tokyo when it's phone-only" (JNTO + shop examples). Akihabara area guide after that.

## 週次レビュー 2026-12-21
- 記事: 今週2本（ueno-old-houses 12/14, kanda-sudacho 12/17）/ 累計3本。読まれ方（events, 12/14–12/20）: g_ イベント 0件（Driveのeventsの最終行は12/05）。プロフィールのリンクタップも今週 0 なので、記事まで来た人がいない状態と一致。
- Instagram（12/14–12/20 の投稿6本）: リール4本 リーチ 23 / 105 / 114 / 116、記事から作ったカルーセル2本 リーチ 5 / 6。保存 0・シェア 0（全6本）。プロフィール表示 計60（日次の最大値の合計、12/16–17 が13・17で山）。フォロワー 35→39（+4）。
- 質問: DM 0件（返事 0）。Questions seen 3件（すべて公開フォーラム・検索で見つけた需要: 年末年始の営業 / 電話のみ予約 / 秋葉原の食事）。コメント返信 1件（12/15）。
- 訪問: 12月 0/5（5店 planned、記事化 0）。事実の古さ: 30日超 0/13店。
- 効いたこと: 有名店・入口ルールのリール（子ども・満席・待ち合わせ）は 105〜116 で安定し、プロフィール表示も増えた。記事を切ったカルーセルは 5〜6 で届いていない（カルーセルは過去30本の中央値も 1）。記事への導線はまだ 0。
- 来週変える1つ: 記事から切り出す投稿の形を、カルーセルから H4 リール（大きな文字・読み上げ）に変える。題材は記事（年末年始の営業など）のまま。測るもの: 24時間リーチ、プロフィールのリンクタップ、g_*_ig の open。
- 12/21 (Mon, editorial run): Track A #4 published: site/guide/new-year/ (11 shops, Dec 31–Jan 3 grid + planning tips). New from today's checks: Imahan open through Jan 1 but no lunch menu Dec 24–Jan 5; Komagata Dozeu closed Dec 31/Jan 1, open Jan 2–3; Botan calendar Jan 1/3 closed. Innsyoutei/Isegen/Yabu dates not posted → re-check Wed 12/23 and update the grid.
- 12/22 (Tue, editorial run): following the 12/21 weekly review (carousels 5–6 reach vs H4 reels 105–116), the post cut from guide/new-year is an H4 reel: r_h4_17_new_year (6 beats: Jan 1 hard / Imahan open / Seiyoken lunch only / Komagata Dozeu Jan 2–3 / Izuei back Jan 2 / book this week), 12/22 20:00. Measure 24h reach, link taps, g_newyear_*_ig.
- 12/22 evening follow run: stopped. The account switch worked, then the next page showed the Instagram login screen (all accounts in that Chrome signed out). 0 follows, 0 comments, inbox not checked. Owner told; no password typed.
- 12/23 morning follow run: still on the login screen. Nothing done.
- 12/23 (Wed, fact refresh): new-year grid updated from official pages. Kanda Yabu Soba is open Dec 31 9:30–22:30 (we had only "Takeaway": the seat notice was an unread PDF); Isegen closed Dec 31–Jan 6; Innsyoutei has no online tables Dec 31–Jan 3. Still "?": Yabu Soba Jan 1–3 (not stated). Lesson: open every linked notice/PDF and the booking calendar, not just the top page.
- 12/23: build_shop_pages.py was dropping the guides from the sitemap on each rebuild; fixed.
- 12/23 evening follow run: still on the login screen. Nothing done.
- 12/24 morning follow run: still on the login screen. Nothing done.
- 12/24 (Thu, editorial run): Track A #5 published: site/guide/phone-booking/ (skip the call / hotel calls for you / ask at the door, a fill-in Japanese card, how 7 shops book). New event: g_phonebooking_card = someone used the card. Home and guide index updated; new-year page now notes Umegawatei's Monday closure on Jan 4. Fri 12/25: cut an H4 reel from this article.
- 12/24 evening follow run: still on the login screen. Nothing done.
- 12/25 morning follow run: Chrome did not respond (page load timed out twice); login state not seen. Nothing done.
- 12/25 (Fri, editorial run): cut r_h4_18_phone_only from guide/phone-booking, queued for 20:00. Fixed the article first: Asakusa Imahan has no lunch menu Dec 24–Jan 5, so "walk in for lunch" does not work now.
- 12/25 evening follow run: no Chrome connected. Nothing done.
- 12/26 morning follow run: no Chrome connected. Nothing done.
- 12/26 (Sat, needs research): Japan Tourism Agency survey: talking with staff (15.4%) and cards (10.7%) are top troubles, both most common at restaurants. Next: Mon Akihabara area guide, Thu "What the staff will ask you". Reels r_h4_17 reach 97 / 1 share, r_h4_18 reach 101 / 0 (first hours). Followers 42.
- 12/26 evening follow run: no Chrome connected. Nothing done.
- 12/27 morning follow run: no Chrome connected. Nothing done.
- 12/27 (Sun, editorial run): queue check only. Next: Mon 12/28 guide.
- 12/27 evening follow run: no Chrome connected. Nothing done.
- 12/28 morning follow run: no Chrome connected. Nothing done.

## 週次レビュー 2026-12-28
- 記事: 今週2本（new-year 12/21, phone-booking 12/24）/ 累計5本。読まれ方（events, 12/21–12/27）: g_ イベント 0件（12/22 の g_newyear_open_test 1件はテスト）。home_open 1件。最後まで読んだ率・お店タップ: 不明（データ無し）。
- Instagram（12/21–12/27 の投稿2本、どちらも記事から作ったH4リール）: r_h4_17 年末年始 リーチ 100・保存 0・シェア 1、r_h4_18 電話予約 リーチ 103・保存 0・シェア 0。プロフィール表示 計18（日次最大値の合計、先週60）。リンクタップ 0。フォロワー 39→42（+3）。
- 質問: DM 0件（返事 0）・コメント返信 0。ただし受信箱は今週一度も確認できていない（フォロー/返信の回はChromeがログイン画面→未接続で全停止）。Questions seen 5件（すべて公開調査・検索で見つけた需要）。
- 訪問: 12月 0/5（5店 planned、記事化 0）。事実の古さ: 30日超 0/13店（最古 12/14）。
- 効いたこと: 記事の題材をカルーセルからH4リールに変えたら、リーチが 5〜6 → 100〜103 に戻った（変更は効いた）。でも記事への導線は 0 のまま。投稿が週6本→2本に減り、プロフィール表示も 60→18 に落ちた。
- 来週変える1つ: 記事から作るH4リールの「最後の1コマ」を、記事への案内にする（画面に「全リストはプロフィールのリンク → Guides › 記事名」と大きく出し、キャプション2行目にも同じ一文）。題材・形（H4）・本数はそのまま。測るもの: プロフィールのリンクタップ、g_*_ig の open。
- 12/28 (Mon, editorial run): Track A #6 published: site/guide/staff-questions/ (12 things staff ask, one word to catch, an answer to point at). Swapped with the Akihabara guide because no Chrome is connected for official shop pages. Event prefix: g_staffasks. Update the takeaway tax line (8% -> 1%) on April 1, 2027. Tue 12/29: cut an H4 reel from this article.
- 12/28 evening follow run: account switch from codenest_it_skill worked and stayed logged in (waited 20 s before the next page). 1 follow, 0 comments (few English-speaking travelers in the recent pages; no shop comments while New Year hours are unconfirmed), 0 questions. GitHub still signed out in that Chrome.
- 12/29 morning follow run: 2 follows, 0 comments, 0 questions. GitHub still signed out.
- 12/29 (Tue, editorial run): cut r_h4_19_staff_asks (19 s) from guide/staff-questions, queued for 20:00. First reel with the weekly-review change: last beat and caption line 2 point to the article. Watch: profile link taps, g_staffasks_open_ig.
- 12/29 evening follow run: 2 follows, 0 comments, 0 questions. r_h4_19 posted 21:05. GitHub still signed out.
- 12/30 morning follow run: 2 follows, 1 comment (New Year hours, Ueno), 0 questions. GitHub still signed out.
- 12/30 (Wed, fact refresh): re-opened Seiyoken, Mihashi, Izuei, HOMMAGE, Yakiton Genki, Maekawa. New-year page: added Ueno Seiyoken's casual restaurant (open Jan 1, no bookings taken = walk in), marked the Grill's bookings as closed (Dec 27), filled Mihashi's hours. "Book this week" advice replaced with what still works on Jan 1. Other shops' facts unchanged.
- 12/30 evening follow run: 2 follows, 1 comment (Seiyoken casual restaurant on Jan 1), 0 questions. Candidate captions showed the Akihabara station milk stand ended on Dec 30 (press: closed until further notice): removed from shop data and lists, kept in data/closed_shops.json. GitHub still signed out.
- 12/31 morning follow run: 1 follow, 2 comments, 0 questions. First reply to one of our comments: a family in Ueno thanked us for the New Year hours and said the area is quiet. Dated, checked "what is open" facts get answers; generic food tips did not.
- 12/31 (Thu, editorial run): Track A #7 published: site/guide/akihabara/ (event g_akihabara). Angle: the UDX restaurant floors reopened on Dec 10, so old Akihabara guides are wrong; 11 picks from official pages, plus Dec 31-Jan 3 hours. Linked from guide/new-year. Removed Ibukiya Seimen UDX from shop data (not on the official UDX list). Fri 1/1: cut an H4 reel from it, on what is open in Akihabara on Jan 1-3. After Jan 3 remove the New Year table and the Jan 1 lines. GitHub still signed out.
- 12/31 evening follow run: 2 follows, 3 comments (one is an answer), 1 question: first real traveler question to us, what is open in Shibuya on Jan 1, asked under our own New Year comment. Answered from official sites. All three people who got dated New Year facts replied. Shibuya is outside our areas; watch if it repeats. GitHub still signed out.
- 1/1 morning follow run: 2 follows, 1 comment (Ueno Park, New Year hours), 0 questions. Both people commented on last night (incl. the Shibuya question) liked the comment. GitHub still signed out.
- 1/1 (Fri, editorial run): cut r_h4_20_akiba_jan1 (22 s) from guide/akihabara, set for 10:00 instead of 20:00 because it is only useful during the day on Jan 1-3. Dropped the autumn-leaves and Sensoji clips (wrong season / wrong area); only Yamanote and station clips used. Need new winter clips before the next reel. Watch: profile link taps, g_akihabara_open_ig.
- 1/1 evening follow run: 2 follows, 1 comment (long-stay traveler in Ueno, budget meal), 0 questions. r_h4_20 went out at 10:04. GitHub still signed out.
- 1/2 morning follow run: 3 follows, 2 comments, 0 questions. GitHub still signed out.
- 1/2 (Sat, editorial run): needs research. Most repeated worry is still the surprise line on an izakaya bill; picked "Reading the bill" for Mon 1/4 and "Ueno, dinner without a plan" for Thu 1/7. r_h4_20 reached 118 in its first 19 h; profile views 16, link taps 0. Sun 1/3 is queue check only; take the New Year tables out on Mon 1/4.
- 1/2 evening follow run: 3 follows, 2 comments, 1 reply to this morning's Akihabara comment (will keep the tip for the next trip), 0 questions. GitHub still signed out.

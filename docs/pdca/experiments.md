# Experiments (PDCA)

Loop: find what hits → work out why → test one change at a time → keep the winner → repeat.
Numbers: docs/pdca/summary.md and dataset.csv (auto every 6 h). Reach is compared at 24 h.
Terms (Yu, 11/22): **batch** = reach24 ≥ 80 (passed the ~100 test batch, stage 1 only). **Hit** = reach ≥ 1,000 (2,000 is a clear hit). **Goal** = 10,000.
No reel has ever been a hit: all-time best is c_08_late 325 (120 reels read). v1's "91/98" is the batch rate, not a hit rate.
Decision rule: an arm needs n ≥ 3 reels; "recovers stage 1" = median reach24 ≥ 80 or ≥ 2× the control. "Works" (stage 2) = at least one reel in the arm ≥ 1,000.

## What we know (11/20 retro)
- Stage 1 — getting the test batch: 70 of 75 reels from 10/21–11/11 reached ~100 non-followers in 24 h (median 108).
  From 11/12, 2 of 16. The break is one day, not a slow fade.
- What changed on 11/12 (all at once): audio (AI voice narration → the same Mixkit music track on every reel, no voice);
  visuals (stock/AI photos with narration cards → text-led pages / big type); carousels started; app/about posts.
- Stage 2 — going past the batch: only c_08 late-night (321). The top 3 reels all had watch ≥ 6.5 s
  (late night ×2, otoshi hack). Most v1 reels sat at ~3.6 s and never left the batch.
- Account Status: no recommendation restriction (Yu checked 11/19).

## Benchmarks (11/20, other accounts' top reels, read in the app)
| account | followers | top reel | views | what it is |
|---|---|---|---|---|
| tokyocheapo | 298k | 10 illumination spots | 624k (5.8k sends) | real street footage, "2. Roppongi Hills" one-line label, dates list in caption, seasonal |
| tokyocheapo | 298k | Kagurazaka cat parade | 499k | real footage of the event, one small label, date/times in caption |
| paolofromtokyo | 167k | electric salt spoon | 736k | voiceover + subtitles, hand-held phone video, "Japan changed X" hook |
| japan_walker_ | 2.18M | snowy Sapporo alley | 397k | moody real footage, no text |
| thetokyochapter | 55k | Disney show tip for kids | 121k (3.5k sends) | lo-fi phone video with a text block, practical tip |
| "tokyo eats" search | – | top tiles | – | food in motion (pouring, cutting, eating), "5 spots to try 📍Shibuya" |
Patterns: (1) every top reel is real moving video, none are still photos; (2) the hook is the picture plus ≤6 words or a spoken line;
(3) the caption carries the list (places, dates, hours) → saves and sends; (4) timely/seasonal info drives sends (5.8k);
(5) music is fine for them, so audio alone may not be our block — stills may be.

- 11/20 18:00 read: H2 arm r_x_07 (Yu's photos full screen, text <10%, music) = 3 at 24 h. Hook reels with music since: Asakusa 6, Naha Kokabu 6, mornings 3.
  With the full history: v1 (AI voice, no music; stock video or photos) 91/98 hit, median 110. Every music reel since 11/12: 2/18.
  → The common factor of the drop is music + stills, not text. Next reads: H1 (voice on stills) 11/22, H5 (voice on video) 11/25.

- 11/22 18:00 read: H1 arm r_x_08 (Yu photos + AI voice, no music) = 17 at 24 h. Followers 15 → 18 (follow runs back since 11/20).
  Still pending: H5 (stock video + voice) 11/25–26, H4a (exact v1 format) 11/27–28.

## Weekly retro (11/22, week 11/16–11/22)
- Reels posted: 14 (12 read at 24 h; r_c_17 / r_c_09 pending). Carousels: 9 (all 0–2 reach).
- Reach24 median **10**, batch (≥80) **1/12**, hits (≥1,000) **0**. Followers 14 → **18** (+4; the rise is from 11/20, when the follow runs came back).
- Top 3: r_x_04_kitasenju 110 (Yu's own Saturday, his photos, one named neighborhood), r_c_08_eel 69 ("where to book eel", concrete & bookable), r_c_10_jimbocho 18.
- Bottom 3: r_c_14_mornings 3 (watch 7.2 s but no batch), r_x_07_naha_miso 3 (Okinawa, stills + music), r_c_12_asakusa 5 (generic "5 no-fail stops" in the most-covered area).
- Why (guess): both reels that got a batch are from 11/16 and are specific (one person's day / one dish you book); generic lists and Okinawa extras stall at <10.
  Watch time does not rescue a reel that never gets the batch (mornings 7.2 s → 3).
- Benchmarks: not refreshed this week (no Chrome on this run).

### Winning pattern (as of 11/22)
0. Nothing has hit yet (best ever 325). Below is only what gets past the test batch — the 1,000+ pattern is still unknown.
1. The only format that reliably passes the batch is v1: AI voice, no music, moving stock video, 6–11 s (91/98 batch, max 325). Every music + stills reel since 11/12: median ~8.
2. Within the music era, what still lifts: Yu's own day in one named neighborhood (110) and a concrete, bookable dish (69) — not "5 places in Asakusa".
3. Voice is helping but stills are not enough: stills + voice 17 vs stills + music 3.

### Next week (decide by 11/29) — only these two
Both only fix stage 1 (getting the batch back). Stage 2 (1,000 → 10,000) needs its own test once the batch is back: H3 watch time + benchmark patterns (real video, ≤6-word hook, list in caption, timely topic).
- **T1 = H5 (visual only):** stock video + AI voice (r_v_01–04, 11/24–26) vs stills + AI voice (H1: r_x_08/09/10). Same voice, change = video vs photo.
- **T2 = H4a (format reproduction):** exact v1 compose (r_h4_01/02, 11/27). If it passes the batch → the format, not account age, is the cause (closes H4).
- Frozen until T1/T2 read: H3, H6, H7. No new style changes on the music arm (r_c_* keep running as the control).

## Weekly retro (11/29, week 11/23–11/29)
- Reels posted: 13 (12 read at 24 h; r_h4_05 cover 54 at 4 h, r_h4_06 smoking posted today). Carousels: 4 (reach 0–1; 0/28 all-time).
- Reach24 median **101** (last week 10), batch (≥80) **7/12** (last week 1/12), hits (≥1,000) **0**. Best 138. Followers 18 → **25** (+7).
- Top 3: r_v_01 late night 138 (H5, watch 7.9 s, 2 saves), r_h4_02 closed Monday 123 (v1), r_v_03 cash only 115 (H5).
- Bottom 3: r_h4_03 Kuramae sweets 9 (v1), r_x_10 Naha breakfast 10 (photo + voice), r_v_05 Asakusa sweets 45 (H5).
- Why (guess): the format brings the batch back (video + AI voice, no music), but inside the same format the opening decides it:
  a traveler's problem or surprising rule ("hungry after 10pm?", "closed on Monday?", "bring cash") → 100–140;
  "here are some sweet shops" lists → 9–45 even in the winning format. Stills + voice stay low (17), Okinawa extras lowest.
- Still no reel past ~140: stage 1 is fixed, stage 2 (1,000+) is untouched. Shares are 0 on every reel this week; saves 0–2.
- Benchmarks: not refreshed this week (Claude in Chrome not available on this run).

### Winning pattern (as of 11/29)
1. Stock/real moving video + AI voice, no music, 6–11 s passes the batch again (H5 3/5, v1 replica 3/4; this week 7/12 vs 1/12).
2. Open with a traveler's problem or an unexpected rule/charge (late night, closed Monday, cash only, seat charge) — not a list of shops.
3. Nothing hits yet (best 138 this week, 325 ever). H5 holds watch best (5–8 s) and is the only arm with saves → main format.

### Next week (decide by 12/6) — only these two
- **T3 = H6 (topic only, stage 2):** timely reels in the H5 format with problem opening — year-end/New Year closures of our shops (Dec 29–Jan 3)
  and one illumination near Ueno/Akihabara/Asakusa. Control = the evergreen H5 problem reels already queued (r_v_06–12).
  Win = median ≥ 2× control or any reel ≥ 1,000; also track shares/reach (benchmarks get sends from dates).
- **T4 = visual only:** H5 (stock video + one subtitle) vs v1 replica (big text + chips), both with problem/rule topics (queue already alternates r_v_* / r_h4_*).
  Metric = reach24 and watch. Keep the winner as the single format from 12/7.
- Frozen: H3 (watch) is measured inside T4; H7 waits. Carousels stay paused for reel slots.

## Weekly retro (12/6, week 11/30–12/6)
- Reels posted: 13 (12 read at 24 h; r_v_14 christmas 15 at 4 h, pending). Carousels: 0 (paused).
- Reach24 median **104** (last week 101), batch (≥80) **8/12**, hits (≥1,000) **0**. Best 114 (week); 167 r_h4_05 cover (11/29, read late). Followers 25 → **33** (+8; flat at 33 since 12/4).
- Top 3: r_h4_07 kids 114 (watch 6.8 s, 1 share), r_v_06 solo ramen 113, r_h4_08 booking 112.
- Bottom 3: r_v_11 small print 18 (watch 7.4 s!), r_v_07 vegetarian 38, r_v_09 Asakusa lunch under ¥1,000 48.
- Why (guess): top = one yes/no rule every traveler hits (kids allowed? alone? can I book?). Bottom = narrow audience (vegetarian),
  one-area cheap list (Asakusa), or a vague hook ("read the small print") — watch time was high but it never got the batch.
  Every reel still stops at ~100–170: shares 0–1, saves 0–2. Stage 1 is stable; stage 2 still untouched.
- Benchmarks: not refreshed this week (Claude in Chrome not available on this cloud run).

### T3 / T4 reads
- **T4 (visual): v1 replica wins.** v1 replica 114/112/105/103 → median 108.5, 4/4 batch (10 all-time: median 112, 9/10, best 173)
  vs H5 stock + subtitle 113/38/107/48/108/18/102/67 → median 84.5, 4/8. Watch the same (~5 s). Not 2×, but more reliable → single format from 12/7.
  Inside H5, problem openings scored 102–113 again; the losers were topic, not visuals.
- **T3 (timely, H6): not winning so far.** r_v_13 New Year dates 67 (0 shares), r_h6_01 Ueno market 99, r_v_14 christmas 15@4h. Control (evergreen problem reels) ~105.
  Timely topic alone gives no sends. Final read when r_v_14 hits 24 h; unless it ≥ 210 → H6 rejected.
- H3 (watch): not supported as the gate. small print 7.4 s → 18, service charge 7.5 s → 102, kids 6.8 s → 114. Watch does not decide the batch or the ceiling.

### Winning pattern (as of 12/6)
1. Format: v1 replica (stock video + AI voice + big text + chips, no music, 6–11 s) — 9/10 batch. Stock+subtitle is second.
2. Topic: one yes/no rule every traveler hits (kids, alone, booking, cover charge, smoking, cash) → 100–170. Avoid narrow-audience, one-area lists and vague hooks.
3. Still nothing past 173 and shares ≈ 0: what gets 1,000+ is unknown. Benchmarks get it from sends (list/dates in caption, real footage).

### Next week (decide by 12/13) — only these two
- **T5 = caption only (stage 2, sends):** v1 replica + rule topic, caption = the full list/how-to in the caption + "Send this to who you're going to Tokyo with"
  vs current "Save this." caption. Alternate days. Win = median reach24 ≥ 2× control (~110) or any ≥ 1,000; also count shares (control ≈ 0).
- **T6 = footage only (stage 2):** same v1 replica + rule topic, but Yu's own phone clip of the real place (named shop / street) instead of stock video, n ≥ 3.
  Needs Yu's clips — if none arrive by 12/10, skip T6 and run only T5.
- Frozen: H5 stock+subtitle (format decided), H6 timely (waiting on r_v_14), H7. Carousels stay paused.

## Weekly retro (12/20, week 12/14–12/20) — incl. catch-up for 12/7–12/13
- Context: 12/13 strategy reset (Yu agreed, see docs/experiments/pdca.md): daily stock reels stopped after the 4 queued (to 12/17); posts now cut from Track A articles, one a day. Queue is empty after 12/19.
- Catch-up 12/7–12/13 (no retro was written here): 8 reels, reach24 median 84, batch 5/8. H5 stock 109/69/36/13/82/85/101 (median 82), v1 replica 129.
  Best watch ever: r_v_19 Imahan lunch 24.2 s, 1 save (famous shop + hard rule: no lunch booking, 20 a day). Seasonal/general (kaiseki cancel 13, monkfish 36) weakest.
- This week: reels **4**, carousels **2**. Reel reach24 median **108**, batch (≥80) **3/4** reels (3/6 all posts), hits (≥1,000) **0**. Saves 0, shares 0. Followers 35 → **39** (+4).
- Top 3: r_h4_15 walk-in 114, r_h4_16 arrive together 113, r_h4_14 kids 103 (all v1 replica, one "door rule" each).
- Bottom 3: c_19 Ueno old houses carousel 2, c_20 Kanda carousel 6, r_h4_13 Monday 21 (watch 8.0 s).
- Why (guess): the v1 replica + one door rule still clears the batch every time except a repeated topic (closed Monday already ran 11/29 = 123; posted at 16:04 JST instead of 13:04).
  Article-cut carousels get almost no distribution (carousels are 0/31 all-time), so the new Track A posts are not reaching anyone yet — format, not topic, is the likely block.
- Benchmarks: not refreshed (Claude in Chrome not available on this cloud run).

### Hypothesis reads (12/20)
- **H4a v1 replica: keep (stage 1 winner).** n=16, median 112, 14/16 batch; since 12/7: 129/21/103/114/113 (median 113). Still 0 hits, best 173.
- **H5 stock + subtitle: lose (closed).** 12/7–12/13 median 82 (n=7) vs v1 replica 112. Second format only.
- **H6 timely: rejected.** r_v_14 christmas final 43 (< 210), New Year dates 67, monkfish 36, Ueno market 99. Timely alone gives no sends or batch.
- **H8 send CTA (T5): not run** — the reset replaced the reel slots before it started. Carried.
- **H9 Yu's own footage (T6): not run** — no clips. Parked until clips exist.
- **S1 article-cut carousel: leaning no (n=2: 2 / 6, 0 saves, 0 shares)** vs reel median ~110 (≥18× lower). Final read at n=3.

### Winning pattern (as of 12/20)
1. Format: v1 replica (stock video + AI voice + big text + chips, no music, 6–11 s) — the only thing that reliably passes the ~100 batch (14/16). Carousels never do (0/31).
2. Topic: one door rule a traveler meets at the entrance (kids, walk-in, arrive together, book by 4 pm), best with a named famous shop (Imahan 24 s watch + save). Don't repeat a topic; avoid seasonal/general.
3. Stage 2 is still untouched: best 173, shares ≈ 0. Distribution, not content quality, is the wall for the new article posts.

### Next week (decide by 12/27) — only these two
- **T7 = post format only (Track A posts):** cut the Mon 12/21 article ("New Year in Ueno, Asakusa, Kanda: who's open") and the Thu 12/24 one (phone-only booking) into **v1 replica reels** instead of carousels — same article, same facts, same caption style.
  Control = c_19 / c_20 article carousels (2 / 6). Win = median reach24 ≥ 80 (and ≥ 2× control). Keeps one post a day; the change is carousel → reel only.
- **T5 = caption only (carried, H8):** inside T7 reels, alternate "Save this." vs the full list/hours in the caption + "Send this to who you're going to Tokyo with". Count shares (control 0). Needs n ≥ 3 per arm, so it may run into the next week.
- Frozen: H5, H6 (closed), H9 (no clips), H7. No new carousels until T7 reads.

## Weekly retro (12/27, week 12/21–12/27)
- Context: posting is now article-led (guide Mon/Thu → reel cut Tue/Fri), so only 2 posts this week. Both were T7 reels (article cut as v1 replica). Carousels: 0.
- Reels **2**, reach24 median **98** (95 / 101), batch (≥80) **2/2**, hits (≥1,000) **0**. Saves 0, shares **1** (r_h4_17). Watch 4.6 s / 4.4 s. Followers 39 → **42** (+3; flat at 42 since 12/25).
- Top/bottom (only 2): r_h4_18 phone-only booking 101 (4.4 s), r_h4_17 New Year 95 (4.6 s, 1 share — first share since 12/6).
- Why (guess): the same article facts that got 2–6 as carousels get ~100 as a v1 replica reel → the block was the carousel format, not the article topic.
  Both are useful-but-general ("Jan 1 is the hard day", "phone-only") rather than one door rule at one named shop; they sit at the batch and stop, like every reel so far (best ever 325).
  The one share came from the reel with dates in the caption (matches the benchmark pattern: dates/lists → sends), but n=1.
- Benchmarks: not refreshed (Claude in Chrome not connected on this cloud run; the follow runs had no Chrome all week either).

### Hypothesis reads (12/27)
- **T7 / S1 article post as reel vs carousel: leaning win (n=2), confirm at n=3.** 95 / 101 (median 98, 2/2 batch) vs carousels 2 / 6 (median 4) = ~24×. Meets "median ≥ 80 and ≥ 2×"; only n is short. S1 (article carousels) → effectively closed; no more article carousels.
- **H8 / T5 send CTA: not run cleanly.** Both reels used the same caption (full list + "Save this." + DM offer); no "Send this to …" arm. List-in-caption shares 1 / 0 vs old control ≈ 0. Carried.
- H4a v1 replica: keep (n=18, median 112, 16/18 batch). H9 parked (no clips). H5/H6 closed.

### Winning pattern (as of 12/27)
1. Format: v1 replica reel (stock video + AI voice + big text + chips, no music, 6–11 s) — clears the ~100 batch 16/18, and now also for article-cut posts (2/2). Carousels never do (0/30 in summary.md).
2. Topic: one door rule a traveler meets at the entrance, best with a named famous shop; general guides also clear the batch when cut as a reel.
3. Stage 2 still untouched (best 325, shares ≈ 0–1). Lists/dates in the caption are the only thing that has produced a share lately.

### Next week (decide by 1/3) — only these two
- **T7 confirm (no change):** the Tue 12/29 reel (cut from the Mon Akihabara guide) in the same v1 replica format + same caption style. If ≥ 80 → T7 win at n=3 and article-reel becomes the standard post.
- **T5 = caption CTA only (H8):** Fri 1/1 reel (cut from Thu "What the staff will ask you") keeps the same list caption but swaps the last line "DM me the place…" for "Send this to who you're going to Tokyo with 📩". Everything else identical to 12/29.
  Read shares and reach24 vs 12/22, 12/25, 12/29 (shares 1/0/?). n is small at 2 posts a week, so T5 needs 3 per arm (alternate through mid-January).
- Frozen: H5, H6 (closed), H9 (no clips), H7, S1 (no more carousels).

## Hypotheses (ranked)
| # | Hypothesis | Test | Status |
|---|---|---|---|
| H1 | Voice narration (original audio) instead of the shared music track brings back the test batch | Same clean photo reels, narration instead of music: r_x_08 (11/21), r_x_09, r_x_10. Control r_x_07 (music). | **closed 11/29 (n=3): 17 / 59 / 10, median 17.** Passes the 2× rule vs music (3–8) but never the batch → voice helps, stills cap it. Photo+voice dropped |
| H2 | Text-led visuals block recommendation | v4 clean (text <10%) + music: r_x_07 (11/19) | **not supported (11/20): reach24 = 3.** Less text alone does not bring the batch back |
| H3 | Expansion past ~100 needs watch ≥ 6 s; late-night and "money/etiquette hack" topics hold attention | Measured inside T4 (watch per reel) | **not supported 12/6:** 7.4 s → 18, 7.5 s → 102, 6.8 s → 114. Watch does not gate the batch or the ceiling (best 173) |
| H5 | Real moving video beats still photos (all benchmarks are video) | Free stock video clips (Mixkit/Pexels, no credit needed — Yu OK 11/20) + Yu's clips when he has them, same voice; vs H1 stills+voice | **win 11/29 (n=5)** vs stills+voice (6×). **Lost T4 to v1 replica**; 12/7–12/13 median 82 (n=7) → **closed 12/20: second format only (n=21, median 82)** |
| H6 | Timely, actionable topics get sends: illuminations near our areas, year-end/New Year hours of our shops (Dec 29–Jan 3) | r_h6_01 Ueno Christmas market (11/27) = 99, 0 shares. **T3 next week:** year-end closures + one illumination in H5 format | **rejected 12/20:** r_v_14 christmas 43, New Year 67, monkfish 36, Ueno market 99; 0 shares. Control ~105 |
| H4a | Exact v1 format (compose_v3: stock video + AI voice + big text + chips, 6–11 s) still works today | r_h4_01 seat charge, r_h4_03 Kuramae, r_h4_02 closed Mondays, r_h4_04 Kamiya | **win 11/29 (n=4): 112 / 9 / 123 / 103, median 108, 3/4 batch.** 12/6: n=10, median 112, 9/10, best 173 → **single format from 12/7.** The format still works → the 11/12 drop was our format change, not the account (H4 closed). Only loser = shop list |
| H8 | Sends drive stage 2: list/how-to in the caption + "send this to …" CTA (benchmarks: 3.5k–5.8k sends) | T5 vs "Save this." — not run 12/7–12/20 (strategy reset); carried inside T7 reels from 12/21 | testing (carried). 12/27: not run cleanly (both reels same caption; shares 1/0). Fri 1/1 reel = first "Send this to…" arm |
| H9 | Real footage of the actual place (Yu's clips) beats stock for stage 2 | T6 if Yu sends clips | parked 12/20 (no clips) |
| S1 | Posts cut from Track A articles (carousels) get more saves/shares than stock reels | c_19 Ueno (12/18), c_20 Kanda (12/19) vs reel median ~110 | **leaning no 12/20 (n=2): 2 / 6, 0 saves, 0 shares.** → T7: same article as a v1 replica reel: **95 / 101 (12/27, leaning win, n=2; confirm with 12/29 reel)**. No more article carousels |
| H7 | Volume/duplication: 4 posts a day, each issue posted twice (reel + carousel of the same pages), drags the account | If H4a/H5 hit while hook reels keep failing, cut to 1–2 reels a day and drop the paired carousel | idea |
| H4 | Time (new-account boost ended) — not format | – | **rejected 11/29:** v1 format gets ~110 again in week 7 |

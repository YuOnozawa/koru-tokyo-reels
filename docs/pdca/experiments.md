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

## Hypotheses (ranked)
| # | Hypothesis | Test | Status |
|---|---|---|---|
| H1 | Voice narration (original audio) instead of the shared music track brings back the test batch | Same clean photo reels, narration instead of music: r_x_08 (11/21), r_x_09, r_x_10. Control r_x_07 (music). | **closed 11/29 (n=3): 17 / 59 / 10, median 17.** Passes the 2× rule vs music (3–8) but never the batch → voice helps, stills cap it. Photo+voice dropped |
| H2 | Text-led visuals block recommendation | v4 clean (text <10%) + music: r_x_07 (11/19) | **not supported (11/20): reach24 = 3.** Less text alone does not bring the batch back |
| H3 | Expansion past ~100 needs watch ≥ 6 s; late-night and "money/etiquette hack" topics hold attention | Measured inside T4 (watch per reel) | partial: r_v_01 7.9 s → 138 (best), but no reel past 140 yet |
| H5 | Real moving video beats still photos (all benchmarks are video) | Free stock video clips (Mixkit/Pexels, no credit needed — Yu OK 11/20) + Yu's clips when he has them, same voice; vs H1 stills+voice | **win 11/29 (n=5): 138 / 106 / 115 / 75 / 45, median 106, 3/5 batch** (vs stills+voice 17 = 6×). Main reel format. Stage 2 still 0 |
| H6 | Timely, actionable topics get sends: illuminations near our areas, year-end/New Year hours of our shops (Dec 29–Jan 3) | r_h6_01 Ueno Christmas market (11/27) = 99, 0 shares. **T3 next week:** year-end closures + one illumination in H5 format | pending (n=1/3) |
| H4a | Exact v1 format (compose_v3: stock video + AI voice + big text + chips, 6–11 s) still works today | r_h4_01 seat charge, r_h4_03 Kuramae, r_h4_02 closed Mondays, r_h4_04 Kamiya | **win 11/29 (n=4): 112 / 9 / 123 / 103, median 108, 3/4 batch.** The format still works → the 11/12 drop was our format change, not the account (H4 closed). Only loser = shop list |
| H7 | Volume/duplication: 4 posts a day, each issue posted twice (reel + carousel of the same pages), drags the account | If H4a/H5 hit while hook reels keep failing, cut to 1–2 reels a day and drop the paired carousel | idea |
| H4 | Time (new-account boost ended) — not format | – | **rejected 11/29:** v1 format gets ~110 again in week 7 |

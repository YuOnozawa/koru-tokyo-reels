"""100 synthetic overseas visitors for the 12/2026 marketing rebuild (Yu 12/3).
Shares by market follow the Japan Tourism Agency 2025 annual survey where we have it (party, under-40, first visit,
nights, food spend); other markets use stated assumptions. Fictional people; for hypothesis work, not demand estimates.
  python3 tools/research/personas_v2.py  -> tools/research/out/personas_v2.json
"""
import json, random, os
random.seed(20261203)
# market: (n, party shares solo/couple/family/friends, share under 40, share first visit, nights, food yen per trip, language note)
M = {
 'USA':       (22, (.337,.244,.208,.181), .714, .632, 12.0, 69616, 'en'),
 'Australia': (10, (.188,.314,.327,.153), .576, .542, 13.5, 84325, 'en'),
 'UK':        (9,  (.386,.297,.210,.074), .626, .621, 14.4, 82108, 'en'),
 'Canada':    (6,  (.252,.322,.248,.157), .684, .622, 14.6, 71924, 'en'),
 'Singapore': (6,  (.235,.227,.376,.134), .559, .247, 9.1, 64899, 'en'),
 'Hong Kong': (6,  (.20,.25,.35,.20), .55, .15, 6.0, 40000, 'en/zh (assumed)'),
 'Taiwan':    (9,  (.161,.155,.447,.187), .575, .121, 6.5, 40169, 'zh, some en'),
 'Korea':     (9,  (.180,.188,.299,.267), .701, .163, 4.0, 28660, 'ko, some en'),
 'China':     (5,  (.20,.25,.35,.20), .70, .45, 7.0, 45000, 'zh, some en (assumed)'),
 'Germany':   (3,  (.30,.35,.15,.20), .60, .65, 14.0, 70000, 'de/en (assumed)'),
 'France':    (3,  (.30,.35,.15,.20), .60, .65, 14.0, 70000, 'fr/en (assumed)'),
 'Italy':     (2,  (.30,.35,.15,.20), .60, .70, 13.0, 70000, 'it/en (assumed)'),
 'Spain':     (2,  (.30,.35,.15,.20), .60, .70, 13.0, 65000, 'es/en (assumed)'),
 'Netherlands':(2, (.30,.35,.15,.20), .60, .65, 14.0, 70000, 'nl/en (assumed)'),
 'Philippines':(2, (.20,.20,.40,.20), .65, .50, 6.0, 35000, 'en'),
 'Thailand':  (2,  (.20,.25,.35,.20), .65, .35, 6.0, 40000, 'th, some en'),
 'Malaysia':  (2,  (.20,.25,.35,.20), .65, .40, 7.0, 45000, 'ms/en'),
}
FIRST = {'en':['Emily','Jake','Sarah','Michael','Olivia','Ryan','Megan','Chris','Hannah','Daniel','Grace','Tyler','Jess','Nathan','Chloe','Ben','Laura','Sam','Kate','Josh','Amy','Matt','Zoe','Liam','Ella','Noah','Mia','Lucas','Ava','Ethan'],
 'Hong Kong':['Karen','Ivan','Winnie','Kelvin','Cherry','Alvin'],'Taiwan':['Yi-Ting','Chia-Hao','Pei-Shan','Wei-Lun','Hsin-Yi','Po-Han','Yu-Chen','Chun-Wei','Ting-Yu'],
 'Korea':['Ji-woo','Min-jun','Seo-yeon','Do-hyun','Ha-eun','Ji-ho','Su-bin','Hyun-woo','Ye-jin'],'China':['Xinyi','Hao','Mengqi','Yifan','Ruoxi'],
 'Germany':['Lena','Felix','Jonas'],'France':['Camille','Hugo','Léa'],'Italy':['Giulia','Marco'],'Spain':['Lucía','Pablo'],'Netherlands':['Sanne','Daan'],
 'Philippines':['Bea','Paolo'],'Thailand':['Ploy','Nat'],'Malaysia':['Aisyah','Jun Wei']}
PARTY = ['solo','couple','family with kids','friends']
def pick(ws, items): return random.choices(items, weights=ws)[0]
P = []; n = 0
for mk, (cnt, party_w, u40, first, nights, food, lang) in M.items():
    names = FIRST.get(mk) or FIRST['en']; random.shuffle(names)
    for i in range(cnt):
        n += 1
        age = pick([u40*0.35, u40*0.65, (1-u40)*0.6, (1-u40)*0.4], ['18-24','25-39','40-54','55+'])
        party = pick(party_w, PARTY)
        if age == '18-24' and party == 'family with kids': party = 'friends'
        first_v = random.random() < first
        nts = max(3, round(random.gauss(nights, nights*0.3)))
        tokyo = max(2, min(nts, round(nts * random.uniform(0.3, 0.6))))
        per_night_food = food / max(nights, 1)
        band = pick([.35, .45, .20] if per_night_food < 5500 else [.25, .45, .30], ['budget (mostly under ¥1,500 a meal)', 'mid (¥1,500-4,000)', 'upper (some dinners ¥4,000+)'])
        if age in ('40-54','55+') and band.startswith('budget') and random.random() < .5: band = 'mid (¥1,500-4,000)'
        stage = pick([.15,.35,.25,.15,.10], ['dreaming, no dates yet','planning, dates set (1-3 months out)','booked, leaving in 2-4 weeks','in Tokyo now','back home (trip done)'])
        style = pick([.35,.30,.20,.15], ['spreadsheet planner','plans the big things, wings food','partner/friend plans, they follow','goes with the flow'])
        diet = pick([.72,.08,.06,.05,.05,.04], ['none','vegetarian','no pork / halal','shellfish or other allergy','pescatarian','picky / no raw fish'])
        if mk == 'Malaysia' and i == 0: diet = 'no pork / halal'
        west = ['Google Maps reviews','TikTok','Instagram','YouTube vlogs','Reddit (r/JapanTravel)','ChatGPT or other AI','travel blogs','friends who went','hotel concierge','Klook/KKday','Tabelog']
        pool = {'China':['Xiaohongshu (RED)','Dianping','Douyin','friends who went','Klook/KKday','Tabelog','Google Maps reviews'],
                'Taiwan':['Xiaohongshu (RED)','Instagram','YouTube vlogs','Tabelog','Google Maps reviews','PTT forum','Klook/KKday','friends who went'],
                'Hong Kong':['Xiaohongshu (RED)','Instagram','YouTube vlogs','Tabelog','Google Maps reviews','Klook/KKday','friends who went','OpenRice'],
                'Korea':['Naver blogs','Instagram','YouTube vlogs','Google Maps reviews','Tabelog','friends who went','Klook/KKday'],
                'Malaysia':['Xiaohongshu (RED)','Instagram','TikTok','YouTube vlogs','Google Maps reviews','Klook/KKday','friends who went'],
                'Singapore':['Instagram','TikTok','YouTube vlogs','Google Maps reviews','Tabelog','Klook/KKday','friends who went','Xiaohongshu (RED)','ChatGPT or other AI'],
                'Thailand':['Instagram','TikTok','YouTube vlogs','Google Maps reviews','Pantip forum','Klook/KKday','friends who went']}.get(mk, west)
        sources = random.sample(pool, 3)
        pr = ['famous dishes (sushi, ramen, wagyu)','where locals eat','value for money','atmosphere / old Tokyo','no queues, no stress','drinks and izakaya nights','sweets and cafes','a special-occasion dinner']
        prio = random.sample(pr, 2)
        if party == 'family with kids': prio[1] = 'food the kids will eat'
        worry = random.sample(['being turned away (full, closed, booking needed)','language with staff','not knowing the rules (ordering, tickets, cash)','tourist traps','long queues','cards not accepted','dietary needs not understood','wasting a dinner on a bad pick','being unwelcome as a foreigner'], 2)
        ai = random.random() < (.55 if age in ('18-24','25-39') else .30)
        P.append({'id': f'Q{n:03d}', 'name': names[i % len(names)], 'market': mk, 'language': lang, 'age': age, 'party': party,
                  'first_visit': first_v, 'nights_in_japan': nts, 'tokyo_days': tokyo, 'stage': stage, 'food_budget': band,
                  'planning_style': style, 'diet': diet, 'info_sources': sources, 'food_priorities': prio, 'worries': worry,
                  'uses_ai_for_travel': ai})
os.makedirs(os.path.join(os.path.dirname(__file__), 'out'), exist_ok=True)
json.dump(P, open(os.path.join(os.path.dirname(__file__), 'out', 'personas_v2.json'), 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(P)); [print(k, dict(Counter(p[k] for p in P))) for k in ('party','age','stage','food_budget','planning_style')]
print('first visit', sum(p['first_visit'] for p in P), 'ai', sum(p['uses_ai_for_travel'] for p in P))

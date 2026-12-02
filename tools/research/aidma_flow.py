"""AIDMA user-flow check on the 100 synthetic visitors: today's with KORU vs the redesign.
Rules are written out below so they can be argued with. python3 tools/research/aidma_flow.py > out/aidma_v1.md"""
import json, os, csv
H = os.path.dirname(os.path.abspath(__file__))
P = {p['id']: p for p in json.load(open(os.path.join(H, 'out', 'personas_v2.json')))}
S = {s['id']: s for s in map(json.loads, open(os.path.join(H, 'out', 'survey_v1.jsonl')))}
C = {r['id']: {k: int(v) for k, v in r.items() if k != 'id'} for r in csv.DictReader(open(os.path.join(H, 'out', 'concepts_v1.tsv')), delimiter='\t')}
EN = {'USA','Australia','UK','Canada','Singapore','Germany','France','Italy','Spain','Netherlands','Philippines','Malaysia'}
NOW_TOPICS = {'being turned away (full, closed, booking needed)','not knowing the rules (ordering, tickets, cash)','cards not accepted'}   # what the reels cover today
NEW_TOPICS = NOW_TOPICS | {'being unwelcome as a foreigner','dietary needs not understood','wasting a dinner on a bad pick','tourist traps','language with staff'}  # + what a person you can ask covers
def now(p, s):
    a = 'Instagram' in p['info_sources'] or p['stage'] == 'in Tokyo now'            # reels, or our comments on location posts
    i = a and (bool(NOW_TOPICS & set(p['worries'])) or 'tells you the catch' in s['trust'])
    d = i and bool({'checked recently', 'tells you the catch'} & set(s['trust']))       # what the reels show today
    m = d and s['M'] in ('IG/TikTok save', 'screenshots')                               # a saved or screenshotted reel
    act = False                                                                         # nothing to buy, no stated way to ask
    return [a, i, d, m, act]
def new(p, s, c):
    search = p['market'] in EN and bool({'Google Maps reviews','Tabelog','travel blogs','ChatGPT or other AI','Reddit (r/JapanTravel)'} & set(p['info_sources']))
    a = 'Instagram' in p['info_sources'] or p['stage'] == 'in Tokyo now' or search      # + catch pages found by search / AI, + answers on forums
    i = a and (bool(NEW_TOPICS & set(p['worries'])) or bool({'tells you the catch','a real local','checked recently'} & set(s['trust'])))
    d = i and max(c['C1'], c['C4']) >= 4                                                # wants to rely on Yu or the pages
    m = d and s['M'] != 'nothing'                                                       # page link / IG save / list keeps us
    act = m and (s['ask'] == 'yes' or (s['ask'] == 'maybe' and c['C1'] >= 4) or c['C4'] >= 4)
    return [a, i, d, m, act]
segs = {'All': lambda p: True, 'West+SG': lambda p: p['market'] in EN, 'East Asia': lambda p: p['market'] not in EN,
        'Upper budget': lambda p: p['food_budget'].startswith('upper'), 'Planning or booked': lambda p: p['stage'].startswith(('planning','booked'))}
print('| stage | ' + ' | '.join(f'{k} now | {k} new' for k in segs) + ' |'); print('|---' * (2*len(segs)+1) + '|')
for idx, name in enumerate(['Attention (comes across us)','Interest (topic is their worry)','Desire (wants to rely on it)','Memory (keeps us)','Action (asks / uses)']):
    row = []
    for k, f in segs.items():
        ids = [x for x in P if f(P[x])]
        row += [str(sum(now(P[x], S[x])[idx] for x in ids)) + f'/{len(ids)}', str(sum(new(P[x], S[x], C[x])[idx] for x in ids)) + f'/{len(ids)}']
    print(f'| {name} | ' + ' | '.join(row) + ' |')
print()
EN_ids=[x for x in P if P[x]['market'] in EN]
print('Concept top-2-box (score 4-5):')
for k in ('C1','C2','C3','C4','C5'):
    a = sum(C[x][k] >= 4 for x in P); w = sum(C[x][k] >= 4 for x in EN_ids); u = sum(C[x][k] >= 4 for x in P if P[x]['food_budget'].startswith('upper'))
    e = sum(C[x][k] >= 4 for x in P if P[x]['market'] not in EN)
    print(f'| {k} | {a}% | {round(100*w/len(EN_ids))}% | {round(100*e/(100-len(EN_ids)))}% | {round(100*u/32)}% |')
print('(columns: all, West+SG, East Asia, upper budget)')

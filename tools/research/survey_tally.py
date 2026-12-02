"""Tally out/survey_v1.jsonl by segment. python3 tools/research/survey_tally.py > out/survey_v1_tally.md"""
import json, os, statistics
from collections import Counter, defaultdict
H = os.path.dirname(os.path.abspath(__file__))
P = {p['id']: p for p in json.load(open(os.path.join(H, 'out', 'personas_v2.json')))}
S = [json.loads(l) for l in open(os.path.join(H, 'out', 'survey_v1.jsonl'))]
def rely_group(r):
    r = r.lower()
    for k, g in [('concierge','hotel concierge'),('chatgpt','AI chatbot'),('spreadsheet','own research'),('my research','own research'),("wife",'partner/friend plans'),('friends','friends'),('tabelog','Tabelog'),('google','Google Maps'),('naver','home-country platform'),('xiaohongshu','home-country platform'),('dianping','home-country platform'),('douyin','home-country platform'),('ptt','home-country platform'),('reddit','Reddit/forums'),('instagram','social video / creators'),('tiktok','social video / creators'),('youtube','social video / creators'),('klook','booking platform'),('happycow','other app/blog'),('blog','other app/blog')]:
        if k in r: return g
    return 'other'
for s_ in S: s_['rely_g'] = rely_group(s_['rely'])
assert len(S) == 100 and all(s['id'] in P for s in S)
EN = {'USA','Australia','UK','Canada','Singapore','Germany','France','Italy','Spain','Netherlands','Philippines','Malaysia'}
def seg(p):
    reg = 'West+SG' if p['market'] in EN else 'East Asia'
    b = 'upper' if p['food_budget'].startswith('upper') else ('mid' if p['food_budget'].startswith('mid') else 'budget')
    return reg, b
def pct(n, d): return f'{round(100*n/d)}%' if d else '-'
out = []
def table(title, key, rows):
    out.append(f'\n### {title}\n'); out.append('| | ' + ' | '.join(k for k, _ in rows) + ' |'); out.append('|---' * (len(rows)+1) + '|')
    vals = sorted({v for _, g in rows for s in g for v in (s[key] if isinstance(s[key], list) else [s[key]])})
    for v in vals:
        out.append(f'| {v} | ' + ' | '.join(pct(sum(1 for s in g if v in (s[key] if isinstance(s[key], list) else [s[key]])), len(g)) for _, g in rows) + ' |')
groups = defaultdict(list)
for s in S:
    r, b = seg(P[s['id']]); groups[(r, b)].append(s); groups[(r, 'all')].append(s); groups[('all', b)].append(s); groups[('all','all')].append(s)
cols = [('All (100)', groups[('all','all')]), (f"West+SG ({len(groups[('West+SG','all')])})", groups[('West+SG','all')]), (f"East Asia ({len(groups[('East Asia','all')])})", groups[('East Asia','all')]), (f"Upper budget ({len(groups[('all','upper')])})", groups[('all','upper')]), (f"West+SG upper ({len(groups[('West+SG','upper')])})", groups[('West+SG','upper')])]
for k, t in [('when','When they start choosing places'),('M','How they keep places (Memory)'),('act','How they get in (Action)'),('booked','Dinners booked ahead'),('rely_g','Who they rely on most (grouped)'),('trust','What makes a source trustworthy (2 picks)'),('ask','Would message a local food account')]:
    table(t, k, cols)
out.append('\n### Willingness to pay (USD): share > 0 / median of those > 0\n')
out.append('| | ' + ' | '.join(k for k, _ in cols) + ' |'); out.append('|---' * (len(cols)+1) + '|')
for k in ('list','chat','night','book'):
    cells = []
    for _, g in cols:
        v = [s['wtp'][k] for s in g if s['wtp'][k] > 0]
        cells.append(f"{pct(len(v), len(g))} / ${statistics.median(v):g}" if v else '0%')
    out.append(f'| {k} | ' + ' | '.join(cells) + ' |')
print('\n'.join(out))

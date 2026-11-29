"""Last-order gap on data/shops.json (figure used in r_h4_09_last_order).
  python3 tools/sim/last_order_stat.py
Tokyo shops (all kinds) whose hours parse and list a last order. Gap = closing minus last order; a shop with several
slots counts by its smallest gap. Prints: shops with a last order, median gap, shops with a gap of 30 min or more."""
import os, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'trip_sim.py')).read().split('shops = []')[0])     # parse(), S, TOKYO
gaps = []
for s in S:
    if s.get('area') not in TOKYO: continue
    sc = parse(s)
    if not sc: continue
    g = [c - lo for day in (sc.values() if isinstance(sc, dict) else sc) for (o, c, lo) in day if lo]
    if g: gaps.append(min(g))
print(f'{len(gaps)} shops list a last order; median {statistics.median(gaps):g} min before closing; {sum(1 for x in gaps if x >= 30)} of {len(gaps)} at 30 min or more')

#!/usr/bin/env python3
"""Argentina's street ("blue") and official dollar rate every day since 2011, from Bluelytics.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://api.bluelytics.com.ar/v2/evolution.csv'
RAW = ROOT / 'archive' / 'evolution.csv.gz'
GAP_FROM = '2019-01-01'   # prices are in whole pesos; before 2019 the dollar was so cheap that rounding swamps the gap
day = datetime.date.fromisoformat
live = '--offline' not in sys.argv
if live:
    req = urllib.request.Request(URL, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: raw = urllib.request.urlopen(req, timeout=120).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(10 * (i + 1))
    RAW.write_bytes(gzip.compress(raw, 9, mtime=0))
D = {}
for r in csv.DictReader(io.StringIO(gzip.decompress(RAW.read_bytes()).decode())):
    k = {'Blue': 'blue', 'Oficial': 'official'}[r['type']]; d = D.setdefault(r['day'], {})
    b, s = float(r['value_buy']), float(r['value_sell'])
    assert k not in d and 1 < b < 1e5 and 1 < s < 1e5, ('bad or repeated row', r); d[k] = (b, s)
days = sorted(D)
assert len(days) >= 4708 and days[0] == '2011-01-03', ('short file', len(days))
assert all(len(D[d]) == 2 for d in days if d != '2013-04-05'), 'a rate is missing'   # the source has no official rate that day
assert not live or (datetime.date.today() - day(days[-1])).days <= 7, ('source has stopped', days[-1])
assert all((day(b) - day(a)).days <= 7 for a, b in zip(days, days[1:]) if a != '2017-11-15'), 'days missing'   # 23 days missing in November 2017
n = lambda v: str(int(v)) if v == int(v) else f'{v:.2f}'
f = ROOT / 'data' / 'daily.csv'
pub = {r['date']: r for r in csv.DictReader(open(f))} if f.exists() else {}
rows = []
for d in days:
    b, o = D[d].get('blue'), D[d].get('official')
    rows.append(dict(date=d, blue_buy=n(b[0]), blue_sell=n(b[1]), official_buy=n(o[0]) if o else '', official_sell=n(o[1]) if o else '',
        gap_pct=f'{100 * (b[1] / o[1] - 1):.1f}' if o and d >= GAP_FROM else ''))
for a, r in zip(rows, rows[1:]):   # days that are new or changed must follow on from the day before
    if pub and pub.get(r['date']) != r:
        for k in ('blue', 'official'):
            x, y, z = float(a[k + '_sell']), float(r[k + '_sell']), float(r[k + '_buy'])
            assert .6 < y / x < 2.2, ('jump', r, a, 'if this is a real devaluation, raise the limit')
            assert z <= y <= 1.35 * z, ('buying and selling price', r)
assert not set(pub) - set(days) and sum(pub[r['date']] != r for r in rows if r['date'] in pub) <= 3, 'published days gone or rewritten'
with open(f, 'w', newline='') as h:
    w = csv.DictWriter(h, list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), days[0], rows[-1])

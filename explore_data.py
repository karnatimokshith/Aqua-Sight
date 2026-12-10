"""
Deep exploration of water_dataX.csv using Python standard library.
"""
import csv
import collections
import re

raw_path = r"c:\Users\chait\IDV Project\data\water_dataX.csv"

with open(raw_path, "r", encoding="latin-1") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print(f"Total rows: {len(rows)}")

# Years
years = collections.Counter(r['year'].strip() for r in rows)
print("\nYear distribution:")
for y, c in sorted(years.items()):
    print(f"  {y}: {c} records")

# States
states = collections.Counter(r['STATE'].strip() for r in rows)
print(f"\nUnique states ({len(states)}):")
for s, c in states.most_common(15):
    print(f"  {s}: {c}")

# River extraction analysis
print("\nSample locations:")
for r in rows[:15]:
    loc = r['LOCATIONS'].strip()
    print(f"  LOC: {loc}")

# Missing values / dirty values analysis
cols = ['Temp', 'D.O. (mg/l)', 'PH', 'CONDUCTIVITY (µmhos/cm)', 'B.O.D. (mg/l)', 
        'NITRATENAN N+ NITRITENANN (mg/l)', 'FECAL COLIFORM (MPN/100ml)', 'TOTAL COLIFORM (MPN/100ml)Mean']

print("\nNumeric column validity check:")
for c in cols:
    valid = 0
    nan_count = 0
    errs = set()
    for r in rows:
        val = r.get(c, '').strip()
        if not val or val.upper() in ['NAN', 'NA', 'NIL', '-', '?']:
            nan_count += 1
        else:
            try:
                float(val)
                valid += 1
            except ValueError:
                errs.add(val)
    print(f"  {c}: valid={valid}, missing={nan_count}, sample unparseable: {list(errs)[:5]}")

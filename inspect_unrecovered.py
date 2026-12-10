"""
Inspect remaining unrecovered states.
"""
import csv

raw_path = r"c:\Users\chait\IDV Project\data\water_dataX.csv"

with open(raw_path, "r", encoding="latin-1") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

station_to_state = {}
for r in rows:
    code = r['STATION CODE'].strip()
    state = r['STATE'].strip()
    if state and state.upper() != 'NAN':
        station_to_state[code] = state

unrecovered = []
for r in rows:
    code = r['STATION CODE'].strip()
    state = r['STATE'].strip()
    if (not state or state.upper() == 'NAN') and code not in station_to_state:
        unrecovered.append(r)

print(f"Remaining unrecovered: {len(unrecovered)}")
for r in unrecovered[:20]:
    print(f"Code: {r['STATION CODE']}, Loc: {r['LOCATIONS']}, Year: {r['year']}")

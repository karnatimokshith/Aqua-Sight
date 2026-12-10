"""
Check how STATION CODE and LOCATIONS relate to STATE, and test river extraction.
"""
import csv
import re

raw_path = r"c:\Users\chait\IDV Project\data\water_dataX.csv"

with open(raw_path, "r", encoding="latin-1") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# Let's inspect rows where STATE is NAN
nan_state_samples = [r for r in rows if r['STATE'].strip().upper() in ['NAN', '']][:10]
print("Sample rows where STATE is NAN:")
for r in nan_state_samples:
    print(f"Station: {r['STATION CODE']}, Loc: {r['LOCATIONS']}")

# Station code mapping to known state
station_to_state = {}
for r in rows:
    code = r['STATION CODE'].strip()
    state = r['STATE'].strip()
    if state and state.upper() != 'NAN':
        station_to_state[code] = state

print(f"\nTotal stations with known state: {len(station_to_state)}")

recovered = 0
for r in rows:
    code = r['STATION CODE'].strip()
    state = r['STATE'].strip()
    if state.upper() == 'NAN' and code in station_to_state:
        recovered += 1

print(f"NAN state rows recoverable from same station code in other years: {recovered} / 761")

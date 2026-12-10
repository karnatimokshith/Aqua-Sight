"""
Comprehensive statistical analysis of cleaned_water_quality.csv.
"""
import csv
import collections

cleaned_file = r"c:\Users\chait\IDV Project\data\cleaned_water_quality.csv"

with open(cleaned_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print(f"Total cleaned records: {len(rows)}")

# Year range
years = sorted(list(set(int(r['year']) for r in rows)))
print(f"Years covered: {min(years)} to {max(years)} ({len(years)} years)")

# Top Hotspot Rivers
river_hotspots = collections.defaultdict(lambda: {'total': 0, 'hotspots': 0, 'bods': [], 'dos': [], 'wqis': []})
for r in rows:
    riv = r['river']
    river_hotspots[riv]['total'] += 1
    if r['is_hotspot'] == '1':
        river_hotspots[riv]['hotspots'] += 1
    if r['bod']: river_hotspots[riv]['bods'].append(float(r['bod']))
    if r['dissolved_oxygen']: river_hotspots[riv]['dos'].append(float(r['dissolved_oxygen']))
    if r['wqi']: river_hotspots[riv]['wqis'].append(float(r['wqi']))

# Filter rivers with at least 10 records
major_rivers = [(riv, d) for riv, d in river_hotspots.items() if d['total'] >= 10]
major_rivers.sort(key=lambda x: (x[1]['hotspots'] / x[1]['total']), reverse=True)

print("\n--- TOP CONTAMINATED RIVERS (By Hotspot Rate, >= 10 samples) ---")
for riv, d in major_rivers[:15]:
    rate = (d['hotspots'] / d['total']) * 100
    avg_bod = sum(d['bods'])/len(d['bods']) if d['bods'] else 0
    avg_do = sum(d['dos'])/len(d['dos']) if d['dos'] else 0
    avg_wqi = sum(d['wqis'])/len(d['wqis']) if d['wqis'] else 0
    print(f"  {riv:18} | Samples: {d['total']:3} | Hotspot: {rate:5.1f}% | Avg BOD: {avg_bod:5.2f} mg/L | Avg DO: {avg_do:4.2f} mg/L | Avg WQI: {avg_wqi:6.1f}")

# Cleanest rivers
clean_rivers = [(riv, d) for riv, d in river_hotspots.items() if d['total'] >= 10]
clean_rivers.sort(key=lambda x: (x[1]['hotspots'] / x[1]['total']))

print("\n--- TOP CLEANEST / HEALTHIEST RIVERS (>= 10 samples) ---")
for riv, d in clean_rivers[:10]:
    rate = (d['hotspots'] / d['total']) * 100
    avg_bod = sum(d['bods'])/len(d['bods']) if d['bods'] else 0
    avg_do = sum(d['dos'])/len(d['dos']) if d['dos'] else 0
    avg_wqi = sum(d['wqis'])/len(d['wqis']) if d['wqis'] else 0
    print(f"  {riv:18} | Samples: {d['total']:3} | Hotspot: {rate:5.1f}% | Avg BOD: {avg_bod:5.2f} mg/L | Avg DO: {avg_do:4.2f} mg/L | Avg WQI: {avg_wqi:6.1f}")

# Temporal trends
year_stats = collections.defaultdict(lambda: {'bods': [], 'dos': [], 'wqis': [], 'hotspots': 0, 'total': 0})
for r in rows:
    y = int(r['year'])
    year_stats[y]['total'] += 1
    if r['is_hotspot'] == '1': year_stats[y]['hotspots'] += 1
    if r['bod']: year_stats[y]['bods'].append(float(r['bod']))
    if r['dissolved_oxygen']: year_stats[y]['dos'].append(float(r['dissolved_oxygen']))
    if r['wqi']: year_stats[y]['wqis'].append(float(r['wqi']))

print("\n--- TEMPORAL PROGRESSION OVER TIME (2003 - 2014) ---")
for y in sorted(year_stats.keys()):
    d = year_stats[y]
    rate = (d['hotspots'] / d['total']) * 100
    avg_bod = sum(d['bods'])/len(d['bods']) if d['bods'] else 0
    avg_do = sum(d['dos'])/len(d['dos']) if d['dos'] else 0
    avg_wqi = sum(d['wqis'])/len(d['wqis']) if d['wqis'] else 0
    print(f"  Year {y} | Records: {d['total']:3} | Hotspots: {rate:5.1f}% | Avg BOD: {avg_bod:5.2f} mg/L | Avg DO: {avg_do:4.2f} mg/L | Avg WQI: {avg_wqi:5.1f}")

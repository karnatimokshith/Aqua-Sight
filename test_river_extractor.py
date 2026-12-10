"""
Test river extraction regex and dictionary.
"""
import csv
import re
import collections

raw_path = r"c:\Users\chait\IDV Project\data\water_dataX.csv"

with open(raw_path, "r", encoding="latin-1") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

KNOWN_RIVERS = [
    "GANGA", "GANGES", "YAMUNA", "GODAVARI", "KRISHNA", "CAUVERY", "KAVERI",
    "NARMADA", "TAPTI", "TAPI", "SABARMATI", "BRAHMAPUTRA", "MAHANADI", "DAMODAR",
    "SUBARNAREKHA", "BRAHMANI", "BAITARANI", "BAITERANI", "PERIYAR", "BHARATHAPUZHA",
    "PAMBA", "CHALIYAR", "KALLADA", "MEENACHIL", "KABBANI", "KABINI", "BHAVANI",
    "ZUARI", "MANDOVI", "DAMANGANGA", "DHADAR", "PURNA", "AMBA", "KUNDALIKA",
    "SAVITRI", "VASHISHTI", "SHASTRI", "ULHAS", "KALLALU", "BEAS", "SUTLEJ",
    "RAVI", "GHAGGAR", "GHAGGHAR", "HINDON", "RAMGANGA", "GOMTI", "SARAYU",
    "GHAGHRA", "SON", "BETWA", "CHAMBAL", "KEN", "SINDH", "TONS", "RIHAND",
    "HOOGHLY", "RUPNARAYAN", "HALDI", "JALANGI", "CHURNAI", "MAHI", "BANAS",
    "LUNI", "VAIGAI", "TAMIRAPARANI", "PENNAR", "PALAR", "TUNGABHADRA", "BHIMA",
    "GHATAPRABHA", "MALAPRABHA", "MUNNERU", "MUSI", "MOOSI", "MANJRA", "WARDHA",
    "WAINGANGA", "PENGANGA", "INDRAVATI", "KOLAB", "SIBNATH", "HASDEO", "IB",
    "TEL", "RUSHIKULYA", "VAMSADHARA", "NAGAVALLI", "TIRENA", "KALNA", "ASSONORA",
    "BICHOLIM", "CHAPORA", "KUSHAWATI", "TALPONA", "GIRNA", "MUTHA", "MULA",
    "PAWANA", "BINDUSARA", "KANHAN", "KOLAR", "MORNA", "NERA", "PANZARA", "SURYA",
    "PATIALA KI RAO", "SUKHNA CHOE", "ATTAWA CHOE", "KHARKAI", "GANDAK", "KOSI",
    "BAGMATI", "BURHI GANDAK", "KAMLA", "BARAK", "DISANG", "DHANSIRI", "SUBANSIRI",
    "KOPILI", "KOLONG", "DEEPOR BEEL", "UMTREW", "MYNTDU", "WAHKHARU", "SIMSANG",
    "LUKHA", "TLAWNG", "TUIRIAL", "CHITE", "GUMTI", "HAORA", "MANU"
]

def extract_river(loc):
    if not loc or loc.strip().upper() in ['NAN', '']:
        return "Unknown Waterbody"
    loc_clean = loc.strip().upper()
    loc_clean = re.sub(r'[\r\n\t]+', ' ', loc_clean)
    loc_clean = re.sub(r'NAN', '', loc_clean) # Remove spurious NAN artifacts in text
    
    # Check known rivers list
    for r in KNOWN_RIVERS:
        pattern = r'\b' + re.escape(r) + r'\b'
        if re.search(pattern, loc_clean):
            return r.title()
            
    # Try pattern like "RIVER X AT", "X AT", "RIVER X NEAR", "RIVER X"
    m = re.search(r'(?:RIVER\s+)?([A-Z\s]{3,25}?)(?:\s+(?:AT|NEAR|BEFORE|AFTER|D/S|U/S|ON|OPP|ACROSS|BRIDGE)\b|,)', loc_clean)
    if m:
        candidate = m.group(1).replace("RIVER", "").strip()
        if len(candidate) >= 3 and not any(kw in candidate for kw in ['BRIDGE', 'WATER', 'TOWN', 'DIST', 'STATE', 'VILLAGE']):
            return candidate.title()
            
    return "Other Regional River"

river_counts = collections.Counter()
unknowns = []
for r in rows:
    loc = r['LOCATIONS'].strip()
    riv = extract_river(loc)
    river_counts[riv] += 1
    if riv in ["Unknown Waterbody", "Other Regional River"]:
        unknowns.append(loc)

print(f"Total river categories identified: {len(river_counts)}")
print("\nTop 25 rivers identified:")
for riv, count in river_counts.most_common(25):
    print(f"  {riv}: {count} records")

print(f"\nUnidentified / generic: {len(unknowns)} / {len(rows)}")
for u in unknowns[:10]:
    print(f"  Unidentified sample: {u}")

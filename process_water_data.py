"""
Comprehensive data processing, cleaning, geocoding, and WQI calculation
for Kaggle Indian Water Quality dataset (water_dataX.csv).
Outputs data/cleaned_water_quality.csv
"""

import os
import csv
import re
import math
import hashlib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
INPUT_FILE = os.path.join(DATA_DIR, "water_dataX.csv")
OUTPUT_FILE = os.path.join(DATA_DIR, "cleaned_water_quality.csv")

# Known Indian State centroids (approximate lat/long)
STATE_COORDINATES = {
    "ANDHRA PRADESH": (15.9129, 79.7400),
    "ARUNACHAL PRADESH": (28.2180, 94.7278),
    "ASSAM": (26.2006, 92.9376),
    "BIHAR": (25.0961, 85.3131),
    "CHANDIGARH": (30.7333, 76.7794),
    "CHHATTISGARH": (21.2787, 81.8661),
    "DADRA AND NAGAR HAVELI": (20.1809, 73.0169),
    "DAMAN & DIU": (20.4283, 72.8397),
    "DELHI": (28.7041, 77.1025),
    "GOA": (15.2993, 74.1240),
    "GUJARAT": (22.2587, 71.1924),
    "HARYANA": (29.0588, 76.0856),
    "HIMACHAL PRADESH": (31.1048, 77.1734),
    "JAMMU & KASHMIR": (33.7782, 76.5762),
    "JHARKHAND": (23.6102, 85.2799),
    "KARNATAKA": (15.3173, 75.7139),
    "KERALA": (10.8505, 76.2711),
    "MADHYA PRADESH": (22.9734, 78.6569),
    "MAHARASHTRA": (19.7515, 75.7139),
    "MANIPUR": (24.6637, 93.9063),
    "MEGHALAYA": (25.4670, 91.3662),
    "MIZORAM": (23.1645, 92.9376),
    "NAGALAND": (26.1584, 94.5624),
    "ODISHA": (20.9517, 85.0985),
    "ORISSA": (20.9517, 85.0985),
    "PUDUCHERRY": (11.9416, 79.8083),
    "PONDICHERRY": (11.9416, 79.8083),
    "PUNJAB": (31.1471, 75.3412),
    "RAJASTHAN": (27.0238, 74.2179),
    "SIKKIM": (27.5330, 88.5122),
    "TAMILNADU": (11.1271, 78.6569),
    "TAMIL NADU": (11.1271, 78.6569),
    "TRIPURA": (23.9408, 91.9882),
    "UTTAR PRADESH": (26.8467, 80.9462),
    "UTTARAKHAND": (30.0668, 79.0193),
    "WEST BENGAL": (22.9868, 87.8550)
}

# Key river and city anchor points for realistic location mapping
LOCATION_ANCHORS = {
    # Goa rivers & locations
    "MANDOVI": (15.5000, 73.8500),
    "ZUARI": (15.3200, 73.9500),
    "PANAJI": (15.4909, 73.8278),
    "BORIM": (15.3486, 74.0044),
    "MARCAIM": (15.3900, 73.9700),
    "PANCHAWADI": (15.2800, 74.0300),
    "KALNA": (15.7500, 73.8500),
    "ASSONORA": (15.6300, 73.9000),
    "BICHOLIM": (15.6000, 73.9500),
    "CHAPORA": (15.6200, 73.7400),
    "KHANDEPAR": (15.4200, 74.0500),
    "KUSHAWATI": (15.2000, 74.0500),
    "TALPONA": (15.0000, 74.0400),
    "VALVONT": (15.5800, 74.0200),
    "MADHUBAN": (20.2400, 73.0800),
    "DAMANGANGA": (20.4000, 72.8500),
    "SILVASA": (20.2763, 73.0083),

    # Kerala rivers
    "PERIYAR": (10.1500, 76.3500),
    "ALUVA": (10.1076, 76.3516),
    "KALAMASSERY": (10.0544, 76.3188),
    "BHARATHAPUZHA": (10.7500, 76.1500),
    "PAMBA": (9.3500, 76.5500),
    "CHALIYAR": (11.2300, 75.8300),
    "KALLADA": (9.0000, 76.6500),
    "MEENACHIL": (9.6000, 76.5200),
    "ACHENKOIL": (9.2500, 76.5000),
    "MANIMALA": (9.4500, 76.6000),
    "MUVATTUPUZHA": (9.9800, 76.5800),
    "KABBANI": (11.7500, 76.2500),
    "BHAVANI": (11.3500, 76.7000),
    "NEYYAR": (8.3989, 77.0850),

    # Maharashtra rivers
    "MITHI": (19.0600, 72.8600),
    "ULHAS": (19.2200, 73.1500),
    "PATALGANGA": (18.8500, 73.1200),
    "KUNDALIKA": (18.5500, 72.9500),
    "SAVITRI": (18.0500, 73.1500),
    "VASHISHTI": (17.5500, 73.1800),
    "SHASTRI": (17.2000, 73.2500),
    "MUTHA": (18.5204, 73.8567),
    "MULA": (18.5800, 73.8000),
    "PAWANA": (18.6200, 73.7800),
    "GODAVARI": (19.9975, 73.7898),
    "KRISHNA": (16.9000, 74.4000),
    "KOLAR": (21.2500, 79.0500),
    "KANHAN": (21.2200, 79.2500),
    "WARDHA": (20.7400, 78.6000),
    "WAINGANGA": (20.5000, 79.9000),

    # North India / Ganga basin
    "GANGA": (25.3176, 83.0062),
    "VARANASI": (25.3176, 83.0062),
    "KANPUR": (26.4499, 80.3319),
    "ALLAHABAD": (25.4358, 81.8463),
    "HARIDWAR": (29.9457, 78.1642),
    "RISHIKESH": (30.0869, 78.2676),
    "PATNA": (25.5941, 85.1376),
    "KOLKATA": (22.5726, 88.3639),
    "HOWRAH": (22.5958, 88.2636),
    "HOOGHLY": (22.8900, 88.4000),
    "YAMUNA": (28.6139, 77.2090),
    "DELHI": (28.6139, 77.2090),
    "AGRA": (27.1767, 78.0081),
    "MATHURA": (27.4924, 77.6737),
    "OKHLA": (28.5300, 77.3000),
    "GOMTI": (26.8467, 80.9462),
    "LUCKNOW": (26.8467, 80.9462),
    "HINDON": (28.6692, 77.4538),
    "GHAZIABAD": (28.6692, 77.4538),
    "RAMGANGA": (28.3670, 79.4304),
    "SARAYU": (26.7922, 82.1998),
    "AYODHYA": (26.7922, 82.1998),

    # Punjab / Haryana / North-West
    "GHAGGAR": (30.3000, 76.5000),
    "PATIALA": (30.3398, 76.3869),
    "MARKANDA": (30.1500, 76.8500),
    "SUTLEJ": (31.1000, 75.8000),
    "BEAS": (31.5000, 75.3000),
    "SUKHNA": (30.7420, 76.8188),
    "CHANDIGARH": (30.7333, 76.7794),
    "LUDHIANA": (30.9010, 75.8573),

    # Gujarat
    "SABARMATI": (23.0225, 72.5714),
    "AHMEDABAD": (23.0225, 72.5714),
    "NARMADA": (21.7051, 72.9959),
    "BHARUCH": (21.7051, 72.9959),
    "TAPTI": (21.1702, 72.8311),
    "TAPI": (21.1702, 72.8311),
    "SURAT": (21.1702, 72.8311),
    "MAHI": (22.3000, 73.2000),
    "DHADAR": (22.1500, 72.9000),
    "BHADAR": (21.7500, 70.6000),
    "JETPUR": (21.7500, 70.6200),
    "PURNA": (20.9500, 72.9200),
    "NAVSARI": (20.9500, 72.9200),
    "VALSAD": (20.6100, 72.9300),
    "KOLAK": (20.4500, 72.8800),

    # South India / East Coast
    "CAUVERY": (10.7905, 78.7047),
    "KAVERI": (10.7905, 78.7047),
    "TIRUCHIRAPPALLI": (10.7905, 78.7047),
    "TAMIRAPARANI": (8.7139, 77.7567),
    "TAMBARAPARANI": (8.7139, 77.7567),
    "TIRUNELVELI": (8.7139, 77.7567),
    "VAIGAI": (9.9252, 78.1198),
    "MADURAI": (9.9252, 78.1198),
    "GODAVARI_AP": (16.9891, 81.7840),
    "RAJAHMUNDRY": (16.9891, 81.7840),
    "KRISHNA_AP": (16.5062, 80.6480),
    "VIJAYAWADA": (16.5062, 80.6480),
    "MUSI": (17.3850, 78.4867),
    "HYDERABAD": (17.3850, 78.4867),
    "NAGAVALLI": (18.3000, 83.9000),
    "VAMSADHARA": (18.6000, 83.9500),
    "MAHANADI": (20.4625, 85.8828),
    "CUTTACK": (20.4625, 85.8828),
    "BRAHMANI": (20.8000, 86.1000),
    "BAITARANI": (20.9000, 86.4000),
    "RUSHIKULYA": (19.3500, 85.0500),
    "SUBARNAREKHA": (22.8046, 86.2029),
    "JAMSHEDPUR": (22.8046, 86.2029),
    "DAMODAR": (23.6800, 86.9500),
    "DHANBAD": (23.7957, 86.4304),

    # North-East
    "BRAHMAPUTRA": (26.1445, 91.7362),
    "GUWAHATI": (26.1445, 91.7362),
    "IMPHAL": (24.8170, 93.9368),
    "IRIL": (24.8000, 93.9700),
    "THOUBAL": (24.6300, 94.0100),
    "NAMBUL": (24.7800, 93.9200),
    "UMTREW": (25.8000, 91.8000),
    "MYNTDU": (25.4500, 92.2000),
    "WAHKHARU": (25.5000, 91.6000),
    "SIMSANG": (25.3000, 90.6000),
    "LUKHA": (25.2000, 92.3500),
    "TLAWNG": (23.7271, 92.7176),
    "AIZAWL": (23.7271, 92.7176),
    "TUIRIAL": (23.7500, 92.8000),
    "CHITE": (23.7100, 92.7400),
    "GUMTI": (23.5000, 91.6000),
    "HAORA": (23.8315, 91.2868),
    "AGARTALA": (23.8315, 91.2868)
}

KNOWN_RIVERS = [
    "GANGA", "YAMUNA", "GODAVARI", "KRISHNA", "CAUVERY", "KAVERI",
    "NARMADA", "TAPTI", "TAPI", "SABARMATI", "BRAHMAPUTRA", "MAHANADI", "DAMODAR",
    "SUBARNAREKHA", "BRAHMANI", "BAITARANI", "BAITERANI", "PERIYAR", "BHARATHAPUZHA",
    "PAMBA", "CHALIYAR", "KALLADA", "MEENACHIL", "KABBANI", "KABINI", "BHAVANI",
    "ACHENKOIL", "MANIMALA", "MUVATTUPUZHA", "ZUARI", "MANDOVI", "DAMANGANGA",
    "DHADAR", "PURNA", "AMBA", "KUNDALIKA", "SAVITRI", "VASHISHTI", "SHASTRI",
    "ULHAS", "PATALGANGA", "MITHI", "BEAS", "SUTLEJ", "RAVI", "GHAGGAR", "GHAGGHAR",
    "HINDON", "RAMGANGA", "GOMTI", "SARAYU", "GHAGHRA", "SON", "BETWA", "CHAMBAL",
    "KEN", "SINDH", "TONS", "RIHAND", "HOOGHLY", "RUPNARAYAN", "HALDI", "JALANGI",
    "MAHI", "BANAS", "LUNI", "BHADAR", "VAIGAI", "TAMIRAPARANI", "TAMBARAPARANI",
    "PENNAR", "PALAR", "TUNGABHADRA", "BHIMA", "GHATAPRABHA", "MALAPRABHA",
    "MUNNERU", "MUSI", "MOOSI", "MANJRA", "WARDHA", "WAINGANGA", "PENGANGA",
    "INDRAVATI", "HASDEO", "IB", "TEL", "RUSHIKULYA", "VAMSADHARA", "NAGAVALLI",
    "KALNA", "ASSONORA", "BICHOLIM", "CHAPORA", "KUSHAWATI", "TALPONA", "KHANDEPAR",
    "VALVONT", "MUTHA", "MULA", "PAWANA", "BINDUSARA", "KANHAN", "KOLAR", "MORNA",
    "PATIALA KI RAO", "SUKHNA CHOE", "ATTAWA CHOE", "KHARKAI", "BARAK", "DISANG",
    "DHANSIRI", "SUBANSIRI", "KOPILI", "KOLONG", "UMTREW", "MYNTDU", "WAHKHARU",
    "SIMSANG", "LUKHA", "TLAWNG", "TUIRIAL", "CHITE", "GUMTI", "HAORA", "MANU",
    "IMPHAL", "IRIL", "THOUBAL", "NAMBUL", "MANIPUR", "MARKANDA", "KOLAK", "NEYYAR",
    "KARAMANA", "SAL", "BHATSA", "SURYA", "KALI", "PANZARA"
]

def clean_float(val):
    if val is None:
        return None
    s = str(val).strip().replace('\r', '').replace('\n', '')
    if not s or s.upper() in ['NAN', 'NA', 'NIL', '-', '?', 'NULL']:
        return None
    try:
        return float(s)
    except ValueError:
        m = re.search(r'[-+]?\d*\.?\d+', s)
        if m:
            try:
                return float(m.group(0))
            except ValueError:
                return None
        return None

def normalize_state(raw_state):
    if not raw_state or raw_state.strip().upper() in ['NAN', '']:
        return None
    s = raw_state.strip().upper()
    s = s.replace('&AMP;', '&').replace('  ', ' ')
    if 'TAMIL' in s: return 'TAMIL NADU'
    if 'ORISSA' in s or 'ODISHA' in s: return 'ODISHA'
    if 'PONDICHERRY' in s or 'PUDUCHERRY' in s: return 'PUDUCHERRY'
    if 'DAMAN' in s or 'DIU' in s: return 'DAMAN & DIU'
    if 'DADRA' in s or 'HAVELI' in s: return 'DADRA & NAGAR HAVELI'
    if 'MAHARASHTRA' in s: return 'MAHARASHTRA'
    if 'KERALA' in s: return 'KERALA'
    if 'GUJARAT' in s: return 'GUJARAT'
    if 'ANDHRA' in s: return 'ANDHRA PRADESH'
    if 'UTTAR PRADESH' in s: return 'UTTAR PRADESH'
    if 'WEST BENGAL' in s: return 'WEST BENGAL'
    if 'MADHYA PRADESH' in s: return 'MADHYA PRADESH'
    return s.title().upper()

def extract_river_name(loc):
    if not loc or loc.strip().upper() in ['NAN', '']:
        return "Regional Waterbody"
    s = loc.strip().upper()
    s = re.sub(r'[\r\n\t]+', ' ', s)
    s = re.sub(r'\bNAN\b', '', s)
    
    # Direct match on known rivers
    for riv in KNOWN_RIVERS:
        pattern = r'\b' + re.escape(riv) + r'\b'
        if re.search(pattern, s):
            name = riv.title()
            if name in ['Tapi', 'Tapti']: return 'Tapi'
            if name in ['Cauvery', 'Kaveri']: return 'Cauvery'
            if name in ['Tambiraparani', 'Tambaraparani']: return 'Tamiraparani'
            if name in ['Ghagghar']: return 'Ghaggar'
            if name in ['Baiterani']: return 'Baitarani'
            if name in ['Moosi']: return 'Musi'
            if name in ['R Neyyar']: return 'Neyyar'
            return name
            
    # Pattern match: "RIVER XYZ AT" or "XYZ RIVER"
    m = re.search(r'RIVER\s+([A-Z\s]{3,20}?)(?:\s+(?:AT|NEAR|BEFORE|AFTER|D/S|U/S|ON|OPP|BRIDGE)|,|$)', s)
    if m:
        c = m.group(1).strip()
        if len(c) >= 3 and not any(k in c for k in ['WATER', 'TOWN', 'VILLAGE', 'BRIDGE']):
            return c.title()
            
    m2 = re.search(r'([A-Z]{3,20})\s+RIVER', s)
    if m2:
        return m2.group(1).strip().title()

    m3 = re.search(r'^([A-Z\s]{3,20}?)\s+(?:AT|NEAR|D/S|U/S)\b', s)
    if m3:
        c = m3.group(1).strip()
        if len(c) >= 3 and not any(k in c for k in ['WATER', 'TOWN', 'VILLAGE', 'BRIDGE', 'STATION', 'SAMPLE']):
            return c.title()

    return "Regional Tributary"

def geocode_record(location, river, state, station_code):
    loc_upper = (location or "").upper()
    riv_upper = (river or "").upper()
    state_upper = (state or "").upper()

    # 1. Check specific location keywords in LOCATION_ANCHORS
    for kw, coords in LOCATION_ANCHORS.items():
        if kw in loc_upper or kw in riv_upper:
            h = int(hashlib.md5(f"{station_code}_{location}".encode('utf-8')).hexdigest()[:6], 16)
            lat_jitter = ((h % 100) - 50) / 1000.0  # +/- 0.05 deg (~5 km)
            lon_jitter = (((h // 100) % 100) - 50) / 1000.0
            return coords[0] + lat_jitter, coords[1] + lon_jitter

    # 2. Check state centroid
    for st, coords in STATE_COORDINATES.items():
        if st in state_upper:
            h = int(hashlib.md5(f"{station_code}_{location}_{river}".encode('utf-8')).hexdigest()[:6], 16)
            lat_jitter = ((h % 200) - 100) / 400.0  # +/- 0.25 deg
            lon_jitter = (((h // 200) % 200) - 100) / 400.0
            return coords[0] + lat_jitter, coords[1] + lon_jitter

    # Fallback to central India
    return 20.5937, 78.9629

def compute_wqi(do, ph, bod, cond, nitrate, coliform):
    """
    Weighted Arithmetic Water Quality Index (WAWQI) based on CPCB / WHO standards.
    Sub-indices are capped at 250 to prevent extreme bacterial outliers from breaking the composite metric.
    
    Parameters:
      DO: Dissolved Oxygen (mg/l) - Ideal: 14.6, Standard: 5.0, Weight: 0.25
      PH: pH - Ideal: 7.0, Standard: 8.5 (or 6.5), Weight: 0.15
      BOD: Biochemical Oxygen Demand (mg/l) - Ideal: 0, Standard: 3.0, Weight: 0.25
      Conductivity: (µmhos/cm) - Ideal: 0, Standard: 1000.0, Weight: 0.10
      Nitrate: (mg/l) - Ideal: 0, Standard: 20.0, Weight: 0.10
      Coliform: (MPN/100ml) - Ideal: 0, Standard: 500.0, Weight: 0.15
    """
    weights = {
        'do': 0.25,
        'ph': 0.15,
        'bod': 0.25,
        'cond': 0.10,
        'nitrate': 0.10,
        'coliform': 0.15
    }
    
    weighted_sum = 0.0
    weight_total = 0.0
    
    # 1. DO sub-index: q_do = 100 * |DO - 14.6| / |5.0 - 14.6|
    if do is not None and not math.isnan(do):
        q_do = 100.0 * abs(do - 14.6) / 9.6
        q_do = min(max(q_do, 0.0), 250.0)
        weighted_sum += weights['do'] * q_do
        weight_total += weights['do']
        
    # 2. pH sub-index
    if ph is not None and not math.isnan(ph):
        if ph >= 7.0:
            q_ph = 100.0 * (ph - 7.0) / 1.5
        else:
            q_ph = 100.0 * (7.0 - ph) / 0.5
        q_ph = min(max(q_ph, 0.0), 250.0)
        weighted_sum += weights['ph'] * q_ph
        weight_total += weights['ph']

    # 3. BOD sub-index: q_bod = 100 * (BOD / 3.0)
    if bod is not None and not math.isnan(bod):
        q_bod = 100.0 * (bod / 3.0)
        q_bod = min(max(q_bod, 0.0), 250.0)
        weighted_sum += weights['bod'] * q_bod
        weight_total += weights['bod']

    # 4. Conductivity sub-index: q_cond = 100 * (Cond / 1000.0)
    if cond is not None and not math.isnan(cond):
        q_cond = 100.0 * (cond / 1000.0)
        q_cond = min(max(q_cond, 0.0), 250.0)
        weighted_sum += weights['cond'] * q_cond
        weight_total += weights['cond']

    # 5. Nitrate sub-index: q_nitrate = 100 * (Nitrate / 20.0)
    if nitrate is not None and not math.isnan(nitrate):
        q_nitrate = 100.0 * (nitrate / 20.0)
        q_nitrate = min(max(q_nitrate, 0.0), 250.0)
        weighted_sum += weights['nitrate'] * q_nitrate
        weight_total += weights['nitrate']

    # 6. Coliform sub-index: q_col = 100 * (Coliform / 500.0)
    if coliform is not None and not math.isnan(coliform):
        q_col = 100.0 * (coliform / 500.0)
        q_col = min(max(q_col, 0.0), 250.0)
        weighted_sum += weights['coliform'] * q_col
        weight_total += weights['coliform']

    if weight_total == 0:
        return None, None, "Unknown"

    wqi = weighted_sum / weight_total
    
    # Intuitive Water Health Score (0 - 100, where 100 = cleanest, 0 = toxic)
    # 0 WQI -> 100 score; 50 WQI -> 70 score; 100 WQI -> 35 score; >150 WQI -> 0 score
    health_score = round(max(0.0, min(100.0, 100.0 - (wqi * 0.65))), 1)

    # Standard CPCB / Brown WAWQI Classification
    if wqi <= 25:
        category = "Excellent (Pristine)"
    elif wqi <= 50:
        category = "Good (Suitable for Bathing)"
    elif wqi <= 75:
        category = "Moderate / Stressed"
    elif wqi <= 100:
        category = "Poor (Heavily Polluted)"
    else:
        category = "Critical Hotspot (Toxic / Unusable)"

    return round(wqi, 1), health_score, category

def process_data():
    print(f"Reading raw file: {INPUT_FILE}")
    with open(INPUT_FILE, "r", encoding="latin-1") as f:
        reader = csv.DictReader(f)
        raw_rows = list(reader)

    print(f"Loaded {len(raw_rows)} records.")

    # 1. Build station -> known state mapping
    station_state_map = {}
    for r in raw_rows:
        sc = r.get('STATION CODE', '').strip()
        st = normalize_state(r.get('STATE', ''))
        if sc and sc.upper() != 'NAN' and st:
            station_state_map[sc] = st

    # 2. Process rows
    cleaned_rows = []
    hotspot_count = 0

    for r in raw_rows:
        station_code = r.get('STATION CODE', '').strip()
        location_raw = r.get('LOCATIONS', '').strip()
        state_raw = r.get('STATE', '').strip()
        year_raw = r.get('year', '').strip()

        # Parse year
        try:
            year = int(float(year_raw))
        except (ValueError, TypeError):
            continue

        # Skip completely empty placeholder rows
        if not location_raw or (station_code.upper() == 'NAN' and location_raw.upper() == 'NAN'):
            continue

        # Clean location text
        location_clean = re.sub(r'[\r\n\t]+', ' ', location_raw).strip()
        location_clean = re.sub(r'\bNAN\b', '', location_clean).strip()
        if not location_clean:
            location_clean = f"Station {station_code}"

        # Resolve state
        state = normalize_state(state_raw)
        if not state and station_code in station_state_map:
            state = station_state_map[station_code]
        if not state:
            loc_upper = location_clean.upper()
            for st in STATE_COORDINATES:
                if st in loc_upper:
                    state = normalize_state(st)
                    break
            if not state:
                if 'GOA' in loc_upper: state = 'GOA'
                elif 'DAMAN' in loc_upper: state = 'DAMAN & DIU'
                elif 'A.P.' in loc_upper: state = 'ANDHRA PRADESH'
                elif 'CHANDIGARH' in loc_upper: state = 'CHANDIGARH'
                elif 'KERALA' in loc_upper: state = 'KERALA'
                elif 'GUJARAT' in loc_upper: state = 'GUJARAT'
                elif 'MAHARASHTRA' in loc_upper: state = 'MAHARASHTRA'
                elif 'DELHI' in loc_upper: state = 'DELHI'
                else: state = 'OTHER / INTER-STATE'

        # Extract River
        river = extract_river_name(location_clean)

        # Parse numeric parameters
        temp = clean_float(r.get('Temp'))
        do = clean_float(r.get('D.O. (mg/l)'))
        ph = clean_float(r.get('PH'))
        cond = clean_float(r.get('CONDUCTIVITY (µmhos/cm)'))
        bod = clean_float(r.get('B.O.D. (mg/l)'))
        nitrate = clean_float(r.get('NITRATENAN N+ NITRITENANN (mg/l)'))
        fecal_col = clean_float(r.get('FECAL COLIFORM (MPN/100ml)'))
        total_col = clean_float(r.get('TOTAL COLIFORM (MPN/100ml)Mean'))

        # Prefer total_coliform, fallback to fecal_coliform
        coliform = total_col if total_col is not None else fecal_col

        # Compute WQI & Health Score
        wqi, health_score, wqi_category = compute_wqi(do, ph, bod, cond, nitrate, coliform)

        # Geocode
        lat, lon = geocode_record(location_clean, river, state, station_code)

        # Hotspot Identification logic
        # Standard CPCB criteria: BOD > 5.0 mg/l is severely polluted stretch; DO < 4.0 is critical; Coliform > 5000 is heavily infected
        is_hotspot = False
        hotspot_reasons = []

        if bod is not None and bod > 5.0:
            is_hotspot = True
            hotspot_reasons.append(f"Excessive BOD ({bod} mg/L > 5.0)")
        if do is not None and do < 4.0:
            is_hotspot = True
            hotspot_reasons.append(f"Hypoxic/Low DO ({do} mg/L < 4.0)")
        if total_col is not None and total_col > 5000:
            is_hotspot = True
            hotspot_reasons.append(f"Severe Coliform ({int(total_col):,} MPN/100ml)")
        if wqi is not None and wqi > 100:
            is_hotspot = True
            hotspot_reasons.append(f"Critical WQI ({wqi})")

        hotspot_status = "Critical Hotspot" if is_hotspot else ("Moderately Stressed" if (wqi and wqi > 50) else "Clean / Good")
        if is_hotspot:
            hotspot_count += 1

        cleaned_rows.append({
            'station_code': station_code if station_code.upper() != 'NAN' else f"STN_{len(cleaned_rows)+1}",
            'location': location_clean,
            'river': river,
            'state': state,
            'year': year,
            'temperature': temp,
            'dissolved_oxygen': do,
            'ph': ph,
            'conductivity': cond,
            'bod': bod,
            'nitrate': nitrate,
            'fecal_coliform': fecal_col,
            'total_coliform': total_col,
            'wqi': wqi,
            'health_score': health_score,
            'wqi_category': wqi_category,
            'is_hotspot': 1 if is_hotspot else 0,
            'hotspot_status': hotspot_status,
            'hotspot_reason': "; ".join(hotspot_reasons) if hotspot_reasons else "Normal",
            'latitude': round(lat, 4),
            'longitude': round(lon, 4)
        })

    # Save to CSV
    fieldnames = list(cleaned_rows[0].keys())
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cleaned_rows)

    print(f"\nProcessing complete!")
    print(f"Total valid records: {len(cleaned_rows)}")
    print(f"Identified Hotspots: {hotspot_count} ({round(hotspot_count / len(cleaned_rows) * 100, 1)}%)")
    print(f"Saved cleaned dataset to: {OUTPUT_FILE}")

if __name__ == "__main__":
    process_data()

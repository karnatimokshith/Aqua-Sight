"""
Inspect the raw Kaggle water quality CSV file using standard library.
"""
import csv

raw_path = r"c:\Users\chait\IDV Project\data\water_dataX.csv"

encodings = ["utf-8", "latin-1", "iso-8859-1", "cp1252"]

for enc in encodings:
    try:
        with open(raw_path, "r", encoding=enc) as f:
            reader = csv.reader(f)
            headers = next(reader)
            print(f"--- Encoding: {enc} ---")
            print("Headers:", headers)
            row_count = 0
            sample_rows = []
            for i, row in enumerate(reader):
                row_count += 1
                if i < 5:
                    sample_rows.append(row)
            print(f"Total rows: {row_count}")
            print("\nSample row 1:")
            for h, v in zip(headers, sample_rows[0]):
                print(f"  {h}: {v}")
            print("\nSample row 2:")
            for h, v in zip(headers, sample_rows[1]):
                print(f"  {h}: {v}")
            break
    except UnicodeDecodeError as e:
        print(f"Encoding {enc} failed: {e}")

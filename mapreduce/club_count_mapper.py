import sys
import csv

for line in sys.stdin:

    try:
        row = next(csv.reader([line]))

        if not row or row[0] == "sofifa_id":
            continue

        club = row[7].strip()

        if club:
            print(f"{club}\t1")

    except (IndexError, csv.Error):
        continue
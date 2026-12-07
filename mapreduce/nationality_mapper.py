import sys
import csv

for line in sys.stdin:

    row = next(csv.reader([line]))

    if not row or row[0] == "sofifa_id":
        continue

    nationality = row[6].strip()

    if nationality:
        print(nationality + "\t1")
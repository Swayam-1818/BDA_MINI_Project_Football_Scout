import sys
import csv
import json

indices = {'club': 7, 'age': 3, 'overall': 9, 'potential': 10, 'pace': 17, 'shooting': 18, 'passing': 19, 'dribbling': 20, 'defending': 21, 'physic': 22, 'value_eur': 11}

attributes = [
    "age",
    "overall",
    "potential",
    "pace",
    "shooting",
    "passing",
    "dribbling",
    "defending",
    "physic",
    "value_eur"
]

for line in sys.stdin:

    row = next(csv.reader([line]))

    if not row or row[0] == "sofifa_id":
        continue

    club = row[indices["club"]].strip()

    values = {}

    for attr in attributes:

        value = row[indices[attr]].strip()

        values[attr] = (
            float(value) if value else None
        )

    print(club + "\t" + json.dumps(values))
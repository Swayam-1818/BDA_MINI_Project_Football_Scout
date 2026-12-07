import sys
import csv
import json

indices = {'primary_position': 58, 'overall': 9, 'potential': 10, 'pace': 17, 'shooting': 18, 'passing': 19, 'dribbling': 20, 'defending': 21, 'physic': 22, 'gk_diving': 52, 'gk_handling': 53, 'gk_kicking': 54, 'gk_reflexes': 55, 'gk_speed': 56, 'gk_positioning': 57}
attributes = ['overall', 'potential', 'pace', 'shooting', 'passing', 'dribbling', 'defending', 'physic', 'gk_diving', 'gk_handling', 'gk_kicking', 'gk_reflexes', 'gk_speed', 'gk_positioning']

for line in sys.stdin:

    row = next(csv.reader([line]))

    if not row or row[0] == "sofifa_id":
        continue

    position = row[indices["primary_position"]]

    values = {}

    for attr in attributes:

        value = row[indices[attr]].strip()

        values[attr] = (
            float(value) if value else None
        )

    print(position + "\t" + json.dumps(values))
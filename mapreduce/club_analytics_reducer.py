import sys
import json
from itertools import groupby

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

def read_records():

    for line in sys.stdin:

        club, values = line.rstrip("\n").split("\t", 1)

        yield club, json.loads(values)

for club, records in groupby(
    read_records(),
    key=lambda x: x[0]
):

    sums = {attr: 0.0 for attr in attributes}

    counts = {attr: 0 for attr in attributes}

    total_players = 0

    for _, values in records:

        total_players += 1

        for attr in attributes:

            value = values[attr]

            if value is not None:

                sums[attr] += value
                counts[attr] += 1

    result = {
        "total_players": total_players
    }

    for attr in attributes:

        if attr == "value_eur":

            result["total_market_value"] = int(sums[attr])

        else:

            result["avg_" + attr] = (
                round(sums[attr] / counts[attr], 2)
                if counts[attr] > 0 else None
            )

    print(club + "\t" + json.dumps(result))
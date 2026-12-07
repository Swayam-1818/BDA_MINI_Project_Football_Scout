import sys
import json
from itertools import groupby

attributes = ['overall', 'potential', 'pace', 'shooting', 'passing', 'dribbling', 'defending', 'physic', 'gk_diving', 'gk_handling', 'gk_kicking', 'gk_reflexes', 'gk_speed', 'gk_positioning']

def read_records():

    for line in sys.stdin:

        position, values = line.rstrip("\n").split("\t", 1)

        yield position, json.loads(values)

for position, records in groupby(
    read_records(),
    key=lambda x: x[0]
):

    sums = {attr: 0.0 for attr in attributes}
    counts = {attr: 0 for attr in attributes}
    minimums = {attr: float("inf") for attr in attributes}
    maximums = {attr: float("-inf") for attr in attributes}

    total_players = 0

    for _, values in records:

        total_players += 1

        for attr in attributes:

            value = values[attr]

            if value is not None:

                sums[attr] += value
                counts[attr] += 1

                minimums[attr] = min(
                    minimums[attr], value
                )

                maximums[attr] = max(
                    maximums[attr], value
                )

    result = {
        "total_players": total_players
    }

    for attr in attributes:

        result["avg_" + attr] = (
            round(sums[attr] / counts[attr], 2)
            if counts[attr] else None
        )

        result["min_" + attr] = (
            minimums[attr]
            if counts[attr] else None
        )

        result["max_" + attr] = (
            maximums[attr]
            if counts[attr] else None
        )

    print(position + "\t" + json.dumps(result))
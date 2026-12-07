import pandas as pd

import plotly.graph_objects as go

from pyspark.sql import functions as F

position_priorities = {'CAM': ['passing', 'dribbling', 'shooting', 'pace', 'physic', 'defending'],
 'CB': ['defending', 'physic', 'pace', 'passing', 'dribbling', 'shooting'],
 'CDM': ['defending', 'physic', 'passing', 'dribbling', 'pace', 'shooting'],
 'CF': ['shooting', 'dribbling', 'passing', 'pace', 'physic', 'defending'],
 'CM': ['passing', 'dribbling', 'physic', 'defending', 'pace', 'shooting'],
 'GK': ['gk_reflexes',
        'gk_diving',
        'gk_handling',
        'gk_positioning',
        'gk_kicking',
        'gk_speed'],
 'LB': ['defending', 'pace', 'physic', 'passing', 'dribbling', 'shooting'],
 'LM': ['pace', 'passing', 'dribbling', 'shooting', 'physic', 'defending'],
 'LW': ['pace', 'dribbling', 'shooting', 'passing', 'physic', 'defending'],
 'LWB': ['pace', 'defending', 'passing', 'physic', 'dribbling', 'shooting'],
 'RB': ['defending', 'pace', 'physic', 'passing', 'dribbling', 'shooting'],
 'RM': ['pace', 'passing', 'dribbling', 'shooting', 'physic', 'defending'],
 'RW': ['pace', 'dribbling', 'shooting', 'passing', 'physic', 'defending'],
 'RWB': ['pace', 'defending', 'passing', 'physic', 'dribbling', 'shooting'],
 'ST': ['shooting', 'pace', 'dribbling', 'physic', 'passing', 'defending']}

formations = {'3-5-2': ['GK', 'CB', 'CB', 'CB', 'LM', 'CM', 'CDM', 'CM', 'RM', 'ST', 'ST'],
 '4-2-3-1': ['GK',
             'LB',
             'CB',
             'CB',
             'RB',
             'CDM',
             'CDM',
             'LM',
             'CAM',
             'RM',
             'ST'],
 '4-3-3': ['GK', 'LB', 'CB', 'CB', 'RB', 'CM', 'CDM', 'CM', 'LW', 'ST', 'RW'],
 '4-4-2': ['GK', 'LB', 'CB', 'CB', 'RB', 'LM', 'CM', 'CM', 'RM', 'ST', 'ST']}

formation_coordinates = {'3-5-2': [(50, 8),
           (25, 27),
           (50, 25),
           (75, 27),
           (10, 58),
           (30, 60),
           (50, 45),
           (70, 60),
           (90, 58),
           (35, 87),
           (65, 87)],
 '4-2-3-1': [(50, 8),
             (15, 28),
             (38, 25),
             (62, 25),
             (85, 28),
             (35, 45),
             (65, 45),
             (15, 70),
             (50, 70),
             (85, 70),
             (50, 90)],
 '4-3-3': [(50, 8),
           (15, 30),
           (38, 25),
           (62, 25),
           (85, 30),
           (25, 55),
           (50, 45),
           (75, 55),
           (15, 82),
           (50, 90),
           (85, 82)],
 '4-4-2': [(50, 8),
           (15, 30),
           (38, 25),
           (62, 25),
           (85, 30),
           (15, 60),
           (38, 55),
           (62, 55),
           (85, 60),
           (35, 87),
           (65, 87)]}

hive_attribute_mapping = {'physic': 'avg_physical'}

def identify_weak_positions(club):

    club_positions = hive_squad_df[
        hive_squad_df["club"] == club
    ]

    results = []

    for _, row in club_positions.iterrows():

        position = row["position"]

        benchmark = position_analytics_df[
            position_analytics_df["position"] == position
        ]

        if benchmark.empty:
            continue

        benchmark = benchmark.iloc[0]

        for attribute in position_priorities[position]:

            hive_column = hive_attribute_mapping.get(
                attribute, "avg_" + attribute
            )

            benchmark_column = "avg_" + attribute

            club_average = row[hive_column]
            dataset_average = benchmark[benchmark_column]

            if pd.isna(club_average) or pd.isna(dataset_average):
                continue

            if club_average < dataset_average:

                results.append({
                    "Position": position,
                    "Squad Players": row["total_players"],
                    "Attribute": attribute,
                    "Club Average": round(club_average, 2),
                    "Dataset Average": round(dataset_average, 2),
                    "Attribute Deficit": round(
                        dataset_average - club_average, 2
                    )
                })

    columns = [
        "Position", "Squad Players", "Attribute",
        "Club Average", "Dataset Average",
        "Attribute Deficit"
    ]

    return pd.DataFrame(
        results, columns=columns
    ).sort_values(
        "Attribute Deficit", ascending=False
    ).reset_index(drop=True)


def identify_weak_players(club, position, limit=8):

    attributes = position_priorities[position]

    squad = spark_df.filter(
        (F.col("club") == club) &
        (F.col("primary_position") == position)
    )

    averages = squad.agg(
        *[
            F.avg(attribute).alias(attribute)
            for attribute in attributes
        ]
    ).first().asDict()

    if any(averages[a] is None for a in attributes):
        return pd.DataFrame()

    primary_attribute = attributes[0]

    weak_players = squad.filter(
        F.col(primary_attribute) <
        averages[primary_attribute]
    )

    result = (
        weak_players
        .orderBy(
            *[
                F.col(attribute).asc_nulls_last()
                for attribute in attributes
            ],
            F.col("sofifa_id").asc()
        )
        .select(
            "sofifa_id",
            "short_name",
            "club",
            "primary_position",
            "age",
            "overall",
            *attributes,
            "value_eur"
        )
        .limit(limit)
        .toPandas()
    )

    return result


def recommend_players(
    club,
    position,
    budget_million=50,
    min_age=16,
    max_age=40,
    minimum_attributes=None,
    limit=5,
    sort_priorities=None
):

    attributes = position_priorities[position]

    priorities = (
        sort_priorities
        if sort_priorities is not None
        else attributes
    )

    if (
        len(priorities) != len(attributes)
        or set(priorities) != set(attributes)
    ):
        raise ValueError("Invalid attribute priorities")

    budget = budget_million * 1_000_000

    candidates = spark_df.filter(

        F.array_contains(
            F.split(
                F.col("player_positions"),
                r"\s*,\s*"
            ),
            position
        )

        & (F.col("club") != club)

        & (F.col("value_eur") > 0)

        & (F.col("value_eur") <= budget)

        & (F.col("age").between(min_age, max_age))
    )

    for attribute in attributes:
        candidates = candidates.filter(
            F.col(attribute).isNotNull()
        )

    if minimum_attributes:

        for attribute, minimum in minimum_attributes.items():

            if attribute not in attributes:
                raise ValueError(
                    f"Invalid attribute: {attribute}"
                )

            candidates = candidates.filter(
                F.col(attribute) >= minimum
            )

    recommendations = (
        candidates
        .orderBy(
            *[
                F.col(attribute).desc()
                for attribute in priorities
            ],
            F.col("value_eur").asc(),
            F.col("sofifa_id").asc()
        )
        .select(
            "sofifa_id",
            "short_name",
            "club",
            "nationality",
            "age",
            "player_positions",
            "overall",
            "potential",
            *attributes,
            "value_eur"
        )
        .limit(limit)
        .toPandas()
    )

    return recommendations


def recommend_starting_xi(club, formation="4-3-3"):

    if formation not in formations:
        raise ValueError("Invalid formation")

    squad = spark_df.filter(
        F.col("club") == club
    )

    selected_ids = []
    starting_xi = []

    for slot, position in enumerate(
        formations[formation], start=1
    ):

        attributes = position_priorities[position]

        candidates = squad.filter(
            F.array_contains(
                F.split(
                    F.col("player_positions"),
                    r"\s*,\s*"
                ),
                position
            )
        )

        if selected_ids:
            candidates = candidates.filter(
                ~F.col("sofifa_id").isin(selected_ids)
            )

        for attribute in attributes:
            candidates = candidates.filter(
                F.col(attribute).isNotNull()
            )

        best_player = (
            candidates
            .orderBy(
                *[
                    F.col(attribute).desc()
                    for attribute in attributes
                ],
                F.col("overall").desc(),
                F.col("sofifa_id").asc()
            )
            .limit(1)
            .collect()
        )

        if best_player:

            player = best_player[0].asDict()

            selected_ids.append(player["sofifa_id"])

            starting_xi.append({
                "Slot": slot,
                "Position": position,
                "Player ID": player["sofifa_id"],
                "Player": player["short_name"],
                "Natural Position": player["primary_position"],
                "Age": player["age"],
                "Overall": player["overall"],
                "Potential": player["potential"],
                "Key Attribute": attributes[0],
                "Attribute Value": player[attributes[0]],
                "Market Value": player["value_eur"],
                "Status": "Selected"
            })

        else:

            starting_xi.append({
                "Slot": slot,
                "Position": position,
                "Player": "Vacant",
                "Status": "Replacement Required"
            })

    return pd.DataFrame(starting_xi)


def draw_football_pitch(lineup, formation, club):

    coordinates = formation_coordinates[formation]

    fig = go.Figure()

    # Grass stripes
    for y in range(0, 100, 10):

        fig.add_shape(
            type="rect",
            x0=0, x1=100,
            y0=y, y1=y+10,
            fillcolor=(
                "#176B3A" if y % 20 == 0
                else "#1C7843"
            ),
            line_width=0,
            layer="below"
        )

    # Pitch boundary
    fig.add_shape(
        type="rect",
        x0=0, x1=100,
        y0=0, y1=100,
        line=dict(color="white", width=2)
    )

    # Halfway line
    fig.add_shape(
        type="line",
        x0=0, x1=100,
        y0=50, y1=50,
        line=dict(color="white", width=2)
    )

    # Centre circle
    fig.add_shape(
        type="circle",
        x0=36, x1=64,
        y0=41, y1=59,
        line=dict(color="white", width=2)
    )

    # Penalty areas
    for y0, y1 in [(0, 16), (84, 100)]:

        fig.add_shape(
            type="rect",
            x0=20, x1=80,
            y0=y0, y1=y1,
            line=dict(color="white", width=2)
        )

    # Goal areas
    for y0, y1 in [(0, 6), (94, 100)]:

        fig.add_shape(
            type="rect",
            x0=36, x1=64,
            y0=y0, y1=y1,
            line=dict(color="white", width=2)
        )

    # Player markers
    for i, row in lineup.iterrows():

        x, y = coordinates[int(row["Slot"]) - 1]

        vacant = row["Status"] != "Selected"

        rating = (
            "--" if vacant
            else str(int(row["Overall"]))
        )

        fig.add_trace(
            go.Scatter(
                x=[x],
                y=[y],
                mode="markers+text",
                marker=dict(
                    size=43,
                    color="#B91C1C" if vacant else "#102A43",
                    line=dict(color="#FFFFFF", width=2)
                ),
                text=[rating],
                textposition="middle center",
                textfont=dict(
                    color="white",
                    size=14
                ),
                hovertext=(
                    f"{row['Player']}<br>"
                    f"Position: {row['Position']}<br>"
                    f"Overall: {rating}"
                ),
                hoverinfo="text",
                showlegend=False
            )
        )

        fig.add_annotation(
            x=x,
            y=y-5.5,
            text=(
                f"<b>{row['Player']}</b><br>"
                f"{row['Position']}"
            ),
            showarrow=False,
            font=dict(color="white", size=11),
            bgcolor="rgba(0,0,0,0.35)"
        )

    fig.update_layout(
        title=f"{club} | Starting XI | {formation}",
        template="plotly_dark",
        paper_bgcolor="#0B1728",
        plot_bgcolor="#176B3A",
        height=780,
        margin=dict(l=20, r=20, t=60, b=20),

        xaxis=dict(
            visible=False,
            range=[-3, 103],
            fixedrange=True
        ),

        yaxis=dict(
            visible=False,
            range=[-3, 103],
            fixedrange=True
        )
    )

    return fig



def identify_club_weak_players(club, limit=8):

    from pyspark.sql import functions as F

    limit = min(max(int(limit), 1), 8)

    squad = spark_df.filter(
        F.col("club") == club
    )

    # Dataset-wide position averages
    benchmarks = position_analytics_df.set_index(
        "position"
    )

    weak_players = []

    for position, attributes in position_priorities.items():

        if position not in benchmarks.index:
            continue

        position_squad = squad.filter(
            F.col("primary_position") == position
        )

        benchmark = benchmarks.loc[position]

        columns = [
            "sofifa_id",
            "short_name",
            "club",
            "primary_position",
            "age",
            "overall",
            "potential",
            "value_eur"
        ] + attributes

        players = position_squad.select(
            *columns
        ).dropna(subset=attributes).collect()

        for player in players:

            row = player.asDict()

            weak_attributes = []
            deficits = {}

            for attribute in attributes:

                average = benchmark.get(
                    "avg_" + attribute
                )

                if pd.notna(average):

                    deficit = float(average) - float(
                        row[attribute]
                    )

                    deficits[attribute] = deficit

                    if deficit > 0:
                        weak_attributes.append(attribute)

            # At least one of the three primary
            # position attributes must be below average
            key_weaknesses = [
                attribute
                for attribute in attributes[:3]
                if attribute in weak_attributes
            ]

            if not key_weaknesses:
                continue

            main_weakness = key_weaknesses[0]

            row["weak_attribute"] = main_weakness

            row["attribute_value"] = row[
                main_weakness
            ]

            row["position_average"] = round(
                float(
                    benchmark["avg_" + main_weakness]
                ), 2
            )

            row["attribute_deficit"] = round(
                deficits[main_weakness], 2
            )

            row["weak_attributes"] = ", ".join(
                weak_attributes
            )

            weak_players.append(row)

    if not weak_players:
        return pd.DataFrame()

    result = pd.DataFrame(weak_players)

    result = result.sort_values(
        by=[
            "attribute_deficit",
            "overall",
            "sofifa_id"
        ],
        ascending=[False, True, True]
    )

    return result.head(limit).reset_index(drop=True)






def recommend_player_replacements(
    player_id,
    budget_million=50,
    limit=5
):

    from pyspark.sql import functions as F

    limit = min(max(int(limit), 1), 5)

    if budget_million <= 0:
        raise ValueError("Budget must be positive.")

    # Retrieve original player
    original = spark_df.filter(
        F.col("sofifa_id") == int(player_id)
    ).first()

    if original is None:
        raise ValueError("Player not found.")

    original = original.asDict()

    position = original["primary_position"]
    club = original["club"]

    attributes = position_priorities[position]

    budget = budget_million * 1_000_000

    # Find eligible substitutes
    candidates = spark_df.filter(

        (F.col("sofifa_id") != int(player_id)) &

        (F.col("club") != club) &

        (F.col("value_eur") > 0) &

        (F.col("value_eur") <= budget) &

        F.array_contains(
            F.split(
                F.col("player_positions"),
                r"\s*,\s*"
            ),
            position
        )
    )

    # Ensure applicable attributes are available
    candidates = candidates.dropna(
        subset=attributes
    )

    # Rank by position-specific attributes
    # Lower attributes than the original are allowed
    sort_columns = [
        F.col(attribute).desc()
        for attribute in attributes
    ]

    # Additional tie-breaking criteria
    sort_columns += [
        F.col("overall").desc(),
        F.col("potential").desc(),
        F.col("value_eur").asc(),
        F.col("sofifa_id").asc()
    ]

    candidates = candidates.orderBy(
        *sort_columns
    )

    output_columns = [
        "sofifa_id",
        "short_name",
        "club",
        "nationality",
        "age",
        "player_positions",
        "primary_position",
        "overall",
        "potential",
        "value_eur"
    ] + attributes

    recommendations = candidates.select(
        *output_columns
    ).limit(limit).toPandas()

    return original, recommendations


players = LOAD '/content/drive/MyDrive/BDA_Football_Project/pig/football_players.tsv'
USING PigStorage('\t')
AS (
    player_id:long,
    player_name:chararray,
    club:chararray,
    nationality:chararray,
    age:int,
    position:chararray,
    positions:chararray,
    overall:double,
    potential:double,
    value_eur:double,
    pace:double,
    shooting:double,
    passing:double,
    dribbling:double,
    defending:double,
    physic:double,
    gk_diving:double,
    gk_handling:double,
    gk_kicking:double,
    gk_reflexes:double,
    gk_speed:double,
    gk_positioning:double
);

eligible_players = FILTER players BY
    position == 'ST'
    AND club != 'FC Barcelona'
    AND age <= 28
    AND value_eur > 0
    AND value_eur <= 50000000
    AND shooting >= 80
    AND pace >= 75
    AND passing >= 65
    AND dribbling >= 75
    AND defending >= 25
    AND physic >= 70;

selected_players = FOREACH eligible_players GENERATE
    player_name,
    club,
    age,
    position,
    overall,
    pace,
    shooting,
    passing,
    dribbling,
    defending,
    physic,
    value_eur;

sorted_players = ORDER selected_players BY
    shooting DESC,
    pace DESC,
    dribbling DESC,
    physic DESC,
    passing DESC,
    defending DESC,
    value_eur ASC,
    player_name ASC;

top_players = LIMIT sorted_players 5;

STORE top_players INTO '/content/pig_recommendations' USING PigStorage('\t');

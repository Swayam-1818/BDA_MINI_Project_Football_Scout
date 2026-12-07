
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

DESCRIBE players;

sample_players = FOREACH players GENERATE
    player_name,
    club,
    position,
    overall,
    potential;

sample_players = LIMIT sample_players 10;

DUMP sample_players;

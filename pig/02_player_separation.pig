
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

outfield = FILTER players BY position != 'GK';

goalkeepers = FILTER players BY position == 'GK';

outfield_group = GROUP outfield ALL;

gk_group = GROUP goalkeepers ALL;

outfield_count = FOREACH outfield_group GENERATE
    'Outfield Players',
    COUNT(outfield);

gk_count = FOREACH gk_group GENERATE
    'Goalkeepers',
    COUNT(goalkeepers);

DUMP outfield_count;

DUMP gk_count;

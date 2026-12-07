players = LOAD '/content/pig_test.csv'
USING PigStorage(',')
AS (
    player_name:chararray,
    position:chararray,
    overall:int
);

DESCRIBE players;

filtered_players = FILTER players BY overall >= 92;

DUMP filtered_players;
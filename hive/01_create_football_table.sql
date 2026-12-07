
CREATE DATABASE IF NOT EXISTS football_db;

USE football_db;

CREATE EXTERNAL TABLE IF NOT EXISTS football_players (
    player_id BIGINT,
    player_name STRING,
    club STRING,
    nationality STRING,
    age INT,
    position STRING,
    positions STRING,
    overall DOUBLE,
    potential DOUBLE,
    value_eur DOUBLE,
    pace DOUBLE,
    shooting DOUBLE,
    passing DOUBLE,
    dribbling DOUBLE,
    defending DOUBLE,
    physic DOUBLE,
    gk_diving DOUBLE,
    gk_handling DOUBLE,
    gk_kicking DOUBLE,
    gk_reflexes DOUBLE,
    gk_speed DOUBLE,
    gk_positioning DOUBLE
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '\t'
STORED AS TEXTFILE
LOCATION '/football/pig/input';

SHOW TABLES;

SELECT COUNT(*) AS total_players
FROM football_players;

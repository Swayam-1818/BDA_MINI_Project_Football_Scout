
USE football_db;

ALTER TABLE football_players
SET LOCATION 'hdfs://localhost:9000/football/pig/input';

SET hive.compute.query.using.stats=false;

SELECT COUNT(*) AS total_players
FROM football_players;

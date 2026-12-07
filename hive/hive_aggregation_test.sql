
USE football_db;

SET hive.execution.engine=mr;

SELECT COUNT(*) AS total_players
FROM football_players;


USE football_db;

SET hive.execution.engine=mr;
SET hive.compute.query.using.stats=false;

SELECT
    club,
    position,
    COUNT(*) AS total_players,
    ROUND(AVG(overall), 2) AS avg_overall,
    ROUND(AVG(potential), 2) AS avg_potential,
    ROUND(AVG(pace), 2) AS avg_pace,
    ROUND(AVG(shooting), 2) AS avg_shooting,
    ROUND(AVG(passing), 2) AS avg_passing,
    ROUND(AVG(dribbling), 2) AS avg_dribbling,
    ROUND(AVG(defending), 2) AS avg_defending,
    ROUND(AVG(physic), 2) AS avg_physical,
    ROUND(AVG(gk_diving), 2) AS avg_gk_diving,
    ROUND(AVG(gk_handling), 2) AS avg_gk_handling,
    ROUND(AVG(gk_kicking), 2) AS avg_gk_kicking,
    ROUND(AVG(gk_reflexes), 2) AS avg_gk_reflexes,
    ROUND(AVG(gk_speed), 2) AS avg_gk_speed,
    ROUND(AVG(gk_positioning), 2) AS avg_gk_positioning,
    SUM(value_eur) AS total_market_value
FROM football_players
GROUP BY club, position
ORDER BY club, position;

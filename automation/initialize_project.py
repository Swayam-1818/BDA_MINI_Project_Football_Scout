
import os
import sys
import json
import pandas as pd

from pathlib import Path
from pyspark.sql import SparkSession

import football_engine as engine

BASE_PATH = Path(__file__).resolve().parent
PROJECT_PATH = BASE_PATH.parent


def validate_project():

    with open(BASE_PATH / "project_config.json") as f:
        config = json.load(f)

    missing = [
        filename
        for filename in config["required_files"]
        if not (PROJECT_PATH / filename).is_file()
    ]

    if missing:
        raise FileNotFoundError(
            "Missing project files: " + str(missing)
        )

    print("Project file validation: PASSED")

    return config


def initialize_project():

    config = validate_project()

    os.environ["JAVA_HOME"] = (
        "/usr/lib/jvm/java-17-openjdk-amd64"
    )

    os.environ["PYSPARK_PYTHON"] = sys.executable

    spark = (
        SparkSession.builder
        .appName("Football_BDA_Dashboard")
        .master(config["spark"]["master"])
        .config(
            "spark.driver.memory",
            config["spark"]["driver_memory"]
        )
        .config(
            "spark.sql.shuffle.partitions",
            config["spark"]["shuffle_partitions"]
        )
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    cleaned_path = (
        PROJECT_PATH /
        "processed_data/football_cleaned.csv"
    )

    spark_df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(cleaned_path.as_uri())
    )

    spark_df.cache()

    total_players = spark_df.count()

    if total_players != 18278:
        raise ValueError("Unexpected dataset size")

    # Load saved Big Data analytics

    football_df = pd.read_csv(cleaned_path)

    club_analytics_df = pd.read_csv(
        PROJECT_PATH / "results/club_analytics.csv"
    )

    position_analytics_df = pd.read_csv(
        PROJECT_PATH / "results/position_analytics.csv"
    )

    hive_squad_df = pd.read_csv(
        PROJECT_PATH /
        "results/hive_club_position_analysis.csv"
    )

    benchmark_df = pd.read_csv(
        PROJECT_PATH /
        "benchmark/framework_benchmark_results.csv"
    )

    comparison_df = pd.read_csv(
        PROJECT_PATH /
        "benchmark/framework_performance_comparison.csv"
    )

    # Connect data to saved recommendation engine

    engine.spark_df = spark_df

    engine.hive_squad_df = hive_squad_df

    engine.position_analytics_df = (
        position_analytics_df
    )

    print("Spark Version:", spark.version)
    print("Total Players:", total_players)
    print("Project initialization completed!")

    return {
        "spark": spark,
        "spark_df": spark_df,
        "football_df": football_df,
        "club_analytics_df": club_analytics_df,
        "position_analytics_df": position_analytics_df,
        "hive_squad_df": hive_squad_df,
        "benchmark_df": benchmark_df,
        "comparison_df": comparison_df,
        "engine": engine
    }

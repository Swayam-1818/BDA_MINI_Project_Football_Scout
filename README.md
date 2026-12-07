# ⚽ Intelligent Football Player Selection and Team Recommendation Using Big Data Analytics

**M.Tech Computer Engineering | Big Data Analytics Mini Project**

**Developed by:** Swayam Deokar

## 📌 Project Overview

This project implements a Big Data Analytics-based football scouting and team recommendation system using the FIFA 20 player dataset.

The system integrates Hadoop, HDFS, MapReduce, Apache Pig, Apache Hive and Apache Spark to process football player data, analyze team performance, identify weak players, recommend suitable replacements and generate starting lineups through an interactive Streamlit dashboard.

## 🎯 Project Objectives

- Process football player data using Big Data technologies.
- Perform club-wise, position-wise and nationality-wise analytics.
- Identify weak players using positional attribute benchmarks.
- Recommend suitable replacements based on position, budget and player attributes.
- Generate a Starting XI for different football formations.
- Compare the execution performance of Hadoop MapReduce and Apache Spark.
- Provide an interactive football-themed dashboard.

## 📊 Dataset

**Dataset:** FIFA 20 Players Dataset

| Parameter | Value |
|---|---:|
| Total Players | 18,278 |
| Original Attributes | 104 |
| Processed Attributes | 60 |
| Club Labels | 698 |
| Nationalities | 162 |
| Outfield Players | 16,242 |
| Goalkeepers | 2,036 |
| Playing Positions | 15 |

## 🛠️ Technologies Used

| Technology | Application in Project |
|---|---|
| Hadoop | Big Data processing framework |
| HDFS | Storage of raw and processed datasets |
| MapReduce | Club, position and nationality analytics |
| Apache Pig | Data filtering, transformation and player shortlisting |
| Apache Hive | External tables, HiveQL queries and aggregations |
| Apache Spark | RDD processing, DataFrame analytics and recommendations |
| Python | Data preprocessing and application development |
| Streamlit | Interactive dashboard |
| Plotly | Interactive charts and football pitch visualization |
| Google Colab | Implementation and execution environment |
| Google Drive | Persistent project storage |

## 🏗️ System Architecture

```text
FIFA 20 Dataset
       |
Data Cleaning and Preprocessing
       |
     HDFS
       |
       +-- Hadoop MapReduce
       +-- Apache Pig
       +-- Apache Hive
       |
Apache Spark Recommendation Engine
       |
Streamlit Dashboard
       |
       +-- Club Analysis
       +-- Player Analysis
       +-- Starting XI
```

## ⚙️ Big Data Implementation

### 1. Hadoop and HDFS

- Storage of raw and processed football datasets.
- HDFS directory and file management.
- Separation of outfield players and goalkeepers.

### 2. Hadoop MapReduce

Four analytical jobs were implemented:

- Club Player Count
- Club Attribute Analytics
- Position Attribute Analytics
- Nationality Analytics

| MapReduce Job | Execution Time |
|---|---:|
| Club Player Count | 7.00 s |
| Club Attribute Analytics | 11.47 s |
| Position Attribute Analytics | 10.30 s |
| Nationality Analytics | 10.14 s |

### 3. Apache Pig

Pig Latin operations are used for player shortlisting and data transformation.

Operations include LOAD, FILTER, FOREACH, ORDER, LIMIT and STORE.

### 4. Apache Hive

HiveQL is used for structured football data analysis.

Features include external tables, filtering, GROUP BY, COUNT, AVG and ORDER BY operations.

### 5. Apache Spark

Apache Spark implements:

- RDD-based club player counting.
- DataFrame-based filtering and sorting.
- Position-specific player recommendation.
- Budget-based candidate selection.
- Starting XI generation.

## ⚽ Dashboard Features

### Club Analysis

- Select a football club.
- View squad statistics and market value.
- Identify weak players using positional benchmarks.
- Obtain the top five eligible replacement recommendations.

### Player Analysis

- Search and select a football player.
- Specify a transfer budget.
- Find suitable replacement players.
- Compare original and recommended player attributes.
- Visualize comparisons using radar and bar charts.

### Starting XI

Generate a lineup using the following formations:

- 4-3-3
- 4-4-2
- 4-2-3-1
- 3-5-2

The selected players are displayed on an interactive football pitch.

## 🧠 Recommendation Methodology

The recommendation engine uses direct attribute-based filtering and multi-attribute sorting.

Candidates are selected based on:

- Playing position compatibility.
- Transfer budget.
- Position-specific attribute priorities.
- Player availability within the candidate dataset.

Outfield player attributes include pace, shooting, passing, dribbling, defending and physical ability.

Goalkeepers are evaluated using diving, handling, kicking, reflexes, speed and positioning.

The system does not use cosine similarity, fuzzy logic, machine learning or a composite recommendation score.

## 📈 Performance Evaluation

Hadoop MapReduce and Apache Spark were compared using the club player count operation.

| Dataset Records | MapReduce | Spark | Speedup |
|---:|---:|---:|---:|
| 18,278 | 8.92 s | 4.48 s | 1.99x |
| 182,780 | 15.42 s | 4.59 s | 3.36x |
| 913,900 | 29.26 s | 18.99 s | 1.54x |

**Maximum observed speedup:** 3.36x

**Maximum observed execution time reduction:** 70.21%

Larger datasets were generated by replicating the original dataset. These experiments were conducted in a local Colab environment and do not represent a multi-node production cluster benchmark.

## 🚀 How to Run the Project

### Complete Implementation

Open the main notebook to explore the complete Big Data Analytics implementation:

[BDA_MINI_PROJECT.ipynb](https://colab.research.google.com/github/Swayam-1818/BDA_MINI_Project_Football_Scout/blob/main/BDA_MINI_PROJECT.ipynb)

### Quick Dashboard Demo

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Swayam-1818/BDA_MINI_Project_Football_Scout/blob/main/Football_BDA_Demo.ipynb)

1. Click the **Open in Colab** button above.
2. Sign in to your Google account.
3. Select **Runtime → Run all**.
4. Wait for the automatic project download and environment setup.
5. Open the generated Streamlit dashboard URL.
6. Explore Club Analysis, Player Analysis and Starting XI Recommendation.

### Automatic Setup

The demo notebook automatically:

- Downloads all required project files from GitHub.
- Installs Java, PySpark, Streamlit and required dependencies.
- Validates datasets and saved Big Data analytics.
- Launches the interactive football recommendation dashboard.

### Requirements

- Google account
- Internet connection
- Web browser

**No Google Drive access, manual dataset download or local software installation is required for the dashboard demo.**

**Note:** The generated dashboard URL is temporary and remains accessible while the Google Colab runtime is active.

## 📁 Repository Structure

```text
BDA_MINI_Project_Football_Scout/
├── BDA_MINI_PROJECT.ipynb
├── Football_BDA_Demo.ipynb
├── dataset/
├── processed_data/
├── mapreduce/
├── pig/
├── hive/
├── spark/
├── automation/
├── dashboard/
├── recommendation/
├── results/
├── benchmark/
├── requirements.txt
└── README.md
```

## 🔮 Future Scope

- Integration of updated football datasets.
- Real-time football performance analytics.
- Multi-node Hadoop and Spark deployment.
- Advanced team formation optimization.
- Integration with live football data APIs.

## 🎓 Conclusion

The project demonstrates the practical integration of major Big Data technologies for football analytics and player recommendation. It combines data storage, processing, querying, performance benchmarking and interactive visualization within a unified application.

## 👨‍💻 Author

**Swayam Deokar**

M.Tech Computer Engineering

Big Data Analytics Mini Project — 2026

Developed for academic purposes.

# 🗄️ SQLite Revenue Pipeline

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![ETL](https://img.shields.io/badge/ETL_Pipeline-FF6B35?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)

> A Python ETL pipeline that ingests raw city revenue data, transforms it using SQL aggregation logic, and loads structured outputs into a SQLite database — demonstrating core data engineering patterns in a lightweight, portable setup.

---

## 📌 Overview

This project simulates a real-world ETL pipeline used in data engineering workflows:

- **Extract** — Reads raw city revenue data from a CSV source (`data.csv`)
- **Transform** — Aggregates revenue by city using SQL window functions and grouping logic
- **Load** — Persists structured results into a SQLite database (`pipeline.db`) and writes output files

---

## 🏗️ Architecture

```
data.csv (raw source)
      │
      ▼
  pipeline.py  ──► Extract → Transform → Load
      │
      ├──► pipeline.db  (SQLite database)
      └──► output       (aggregated results)
```

---

## 📁 Project Structure

```
SQLite-revenue-pipeline/
├── pipeline.py       # Main ETL pipeline script
├── data.csv          # Raw city revenue data (source)
├── pipeline.db       # SQLite database (output)
├── output            # Aggregated results output
└── README.md
```

---

## ⚙️ How It Works

**1. Extract**
Reads raw revenue records from `data.csv` into a pandas DataFrame.

**2. Transform**
Applies SQL-based aggregation:
- Groups revenue by city
- Calculates total, average, and count metrics
- Handles null values and data type casting

**3. Load**
Writes transformed data into SQLite tables and exports results to the `output` file.

---

## 🚀 Getting Started

**Prerequisites**
```bash
Python 3.8+
pip install pandas sqlite3
```

**Run the pipeline**
```bash
git clone https://github.com/akhila8978/SQLite-revenue-pipeline.git
cd SQLite-revenue-pipeline
python pipeline.py
```

**Output**
- Aggregated results written to `pipeline.db`
- Summary exported to `output` file

---

## 💡 Key Concepts Demonstrated

- ETL pipeline design with Extract → Transform → Load pattern
- SQLite database creation and table management with Python
- CSV ingestion and data transformation using Pandas
- SQL aggregation — GROUP BY, SUM, AVG, COUNT
- File I/O handling for data outputs

---

## 🔗 Related Skills

`Python` `SQL` `SQLite` `ETL Pipelines` `Pandas` `Data Transformation` `Data Aggregation`

---

## 👩‍💻 Author

**Akhila Kurre** — Data Engineer @ TCS

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/akhila-kurre-75582a1bb/)
[![GitHub](https://img.shields.io/badge/GitHub-akhila8978-181717?style=flat-square&logo=github)](https://github.com/akhila8978)

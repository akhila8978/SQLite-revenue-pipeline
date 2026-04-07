
This project demonstrates an **ETL pipeline** using Python, Pandas, and SQLite.  


The pipeline performs:
- **Extract**: Load raw CSV data
- **Transform**: Validate schema, clean data, enforce types
- **Load**: Save into SQLite database
- **Query**: Run SQL analytics and export results
- **Log**: Track pipeline execution with timestamps and row counts

---

## 🛠️ Tech Stack
- **Python 3.9+**
- **Pandas**
- **SQLite3**
- **Logging module**

---

1- Extract (E)
- You start with a raw CSV file (data.csv).
- Using Pandas, you read that file into a DataFrame (a table in Python).
- This is the “extract” step: pulling data from a source.
2 - Transform (T)
- You can validate the schema (check column names and data types).
- You can clean the data (handle missing values, enforce types).
- This is the “transform” step: preparing data so it’s reliable.
3 - Load (L)
- You connect to a SQLite database (pipeline.db).
- You load the DataFrame into a SQL table (sales).
- This is the “load” step: moving data into a structured database.
4- Query / Analytics
- Once the data is in SQLite, you run SQL queries on it.
- Example: SELECT city, SUM(revenue) FROM sales GROUP BY city;
- This gives you insights like total revenue per city.
5- Output
- You print results in Python.
- Optionally, you export results to a CSV (city_revenue.csv).
- You also log the steps in pipeline.log for observability.





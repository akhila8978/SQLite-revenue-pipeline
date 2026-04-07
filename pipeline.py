import sqlite3 
import pandas as pd

# Reading csv file
df = pd.read_csv("data.csv")

# connecting to sqlite3
conn = sqlite3.connect("pipeline.db")

# loas data frame(in Pandas is basically a table of data with rows and columns, similar to an Excel sheet or a SQL table.) into sql lite

df.to_sql("sales",conn,if_exists="replace",index = False)

# sql query

query = "select city,sum(revenue) as total_revenue from sales Group By city"
result = pd.read_sql(query,conn)

# result 
print(result)
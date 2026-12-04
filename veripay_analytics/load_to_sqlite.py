import pandas as pd
import sqlite3

# Load the CSV
df = pd.read_csv("transactions.csv")

# Connect to SQLite (creates the file automatically)
conn = sqlite3.connect("veripay.db")

# Load data into SQLite
df.to_sql("transactions", conn, if_exists="replace", index=False)

print("Data loaded into veripay.db successfully!")
print(f"Total records: {len(df)}")

# Test with a quick SQL query
result = pd.read_sql_query("SELECT status, COUNT(*) as count FROM transactions GROUP BY status", conn)
print(result)

conn.close()

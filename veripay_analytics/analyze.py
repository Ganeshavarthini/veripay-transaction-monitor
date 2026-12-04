import pandas as pd
import sqlite3

conn = sqlite3.connect("veripay.db")

# 1. Average transaction amount per day
print("=== Average Amount Per Day ===")
q1 = pd.read_sql_query("""
    SELECT DATE(timestamp) as date, 
           ROUND(AVG(amount), 2) as avg_amount,
           COUNT(*) as total_transactions
    FROM transactions
    GROUP BY DATE(timestamp)
    ORDER BY date
""", conn)
print(q1)

# 2. Transaction success vs failure
print("\n=== Success vs Failure ===")
q2 = pd.read_sql_query("""
    SELECT status, 
           COUNT(*) as count,
           ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM transactions), 2) as percentage
    FROM transactions
    GROUP BY status
""", conn)
print(q2)

# 3. Peak transaction hours
print("\n=== Peak Hours ===")
q3 = pd.read_sql_query("""
    SELECT STRFTIME('%H', timestamp) as hour,
           COUNT(*) as total
    FROM transactions
    GROUP BY hour
    ORDER BY total DESC
    LIMIT 5
""", conn)
print(q3)

# 4. Top transaction amounts
print("\n=== Top 5 Transactions ===")
q4 = pd.read_sql_query("""
    SELECT doc_id, amount, status, timestamp
    FROM transactions
    ORDER BY amount DESC
    LIMIT 15
""", conn)
print(q4)

conn.close()
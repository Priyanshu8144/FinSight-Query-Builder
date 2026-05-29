import sqlite3

conn = sqlite3.connect("sample.db")

cursor = conn.cursor()

tables = ["customers", "transactions", "wallets", "merchants"]

for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(table, count)

conn.close()
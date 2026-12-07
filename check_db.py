import sqlite3

conn = sqlite3.connect("blinkit_sla.db")
cur = conn.cursor()

cur.execute("""
SELECT name FROM sqlite_master
WHERE type='table';
""")

tables = cur.fetchall()

print("Database Tables:")
for table in tables:
    print(table[0])

conn.close()
import sqlite3

conn = sqlite3.connect("blinkit_sla.db")
cur = conn.cursor()

for table in ["dark_stores", "hour_bands", "orders"]:
    cur.execute(f"SELECT COUNT(*) FROM {table}")
    count = cur.fetchone()[0]
    print(table, ":", count, "rows")

conn.close()
import sqlite3

conn = sqlite3.connect("blinkit_sla.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM orders LIMIT 5")

for row in cursor.fetchall():
    print(row)

conn.close()



import sqlite3

db = 'database/food_delivery.db'
conn = sqlite3.connect(db)
cur = conn.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cur.fetchall()
print('Tables in', db, ':')
for t in tables:
    print('-', t[0])
conn.close()

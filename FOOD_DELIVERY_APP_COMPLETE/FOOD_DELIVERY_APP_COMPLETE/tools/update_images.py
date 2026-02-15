import sqlite3, os

db = os.path.join(os.path.dirname(__file__), '..', 'database', 'food_delivery.db')
print('DB path:', db, 'exists:', os.path.exists(db))
if os.path.exists(db):
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    try:
        cur.execute("UPDATE restaurants SET image_path = ? WHERE restaurant_id = 1", ('images/restaurant1.svg',))
        cur.execute("UPDATE restaurants SET image_path = ? WHERE restaurant_id = 2", ('images/restaurant2.svg',))
        cur.execute("UPDATE restaurants SET image_path = ? WHERE restaurant_id = 3", ('images/restaurant3.svg',))
        conn.commit()
        print('Updated image paths')
    except Exception as e:
        print('Error', e)
    finally:
        conn.close()
else:
    print('Database not found')

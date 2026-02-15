import sqlite3, os

root = os.path.dirname(__file__)
db_path = os.path.join(root, '..', 'database', 'food_delivery.db')

if not os.path.exists(db_path):
    print('DB not found:', db_path)
    raise SystemExit(1)

conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Ensure there are restaurant entries for ids 4..40
for rid in range(4, 41):
    cur.execute('SELECT restaurant_id FROM restaurants WHERE restaurant_id = ?', (rid,))
    if cur.fetchone():
        # update image path if needed
        img = f'images/restaurant_{rid}.jpg'
        cur.execute('UPDATE restaurants SET image_path = ? WHERE restaurant_id = ?', (img, rid))
        print('Updated existing restaurant', rid)
    else:
        name = f'Restaurant {rid}'
        cuisine = 'International'
        delivery_time = 30
        address = f'{rid} Sample St'
        admin_user_id = 222222222
        rating = 4.0
        is_active = 1
        image_path = f'images/restaurant_{rid}.jpg'
        try:
            cur.execute('INSERT INTO restaurants (restaurant_id, name, cuisine_type, delivery_time, address, admin_user_id, rating, is_active, image_path, user_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
                        (rid, name, cuisine, delivery_time, address, admin_user_id, rating, is_active, image_path, admin_user_id))
            print('Inserted restaurant', rid)
        except Exception as e:
            print('Error inserting', rid, e)

conn.commit()
conn.close()
print('Done')

import sqlite3, os

root = os.path.dirname(__file__)
db_path = os.path.join(root, '..', 'database', 'food_delivery.db')

if not os.path.exists(db_path):
    print('DB not found:', db_path)
    raise SystemExit(1)

conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Check existing menu counts by restaurant
cur.execute('SELECT restaurant_id, COUNT(*) as cnt FROM menu GROUP BY restaurant_id')
existing = {r[0]: r[1] for r in cur.fetchall()}

inserted = 0
for rid in range(4, 41):
    cnt = existing.get(rid, 0)
    # add two items if none exist
    if cnt == 0:
        item1 = (None, rid, f'Special Dish A {rid}', f'Delicious signature dish A from restaurant {rid}', round(8.99 + (rid % 5), 2), 1)
        item2 = (None, rid, f'Special Dish B {rid}', f'Homemade special B from restaurant {rid}', round(10.49 + (rid % 7), 2), 1)
        try:
            cur.execute('INSERT INTO menu (menu_id, restaurant_id, item_name, description, price, is_available) VALUES (?, ?, ?, ?, ?, ?)', item1)
            cur.execute('INSERT INTO menu (menu_id, restaurant_id, item_name, description, price, is_available) VALUES (?, ?, ?, ?, ?, ?)', item2)
            inserted += 2
            print(f'Inserted 2 menu items for restaurant {rid}')
        except Exception as e:
            print('Error inserting menu for', rid, e)
    else:
        print(f'restaurant {rid} already has {cnt} menu items, skipping')

conn.commit()
conn.close()
print('Done. Inserted', inserted, 'menu items')

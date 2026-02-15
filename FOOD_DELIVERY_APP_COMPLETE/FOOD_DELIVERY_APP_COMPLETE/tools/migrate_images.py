import os, shutil, sqlite3

root = os.path.dirname(__file__)
src_dir = os.path.join(root, '..', 'templates', 'webapp', 'images')
dst_dir = os.path.join(root, '..', 'static', 'images')
db_path = os.path.join(root, '..', 'database', 'food_delivery.db')

print('src_dir', src_dir)
print('dst_dir', dst_dir)
print('db_path', db_path)

if not os.path.isdir(src_dir):
    print('Source images folder not found')
    raise SystemExit(1)

if not os.path.isdir(dst_dir):
    os.makedirs(dst_dir, exist_ok=True)

# copy jpg/png files
copied = []
for name in os.listdir(src_dir):
    if name.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
        src = os.path.join(src_dir, name)
        dst = os.path.join(dst_dir, name)
        try:
            shutil.copy2(src, dst)
            copied.append(name)
        except Exception as e:
            print('copy error', name, e)

print('Copied files:', len(copied))

if not os.path.exists(db_path):
    print('DB not found:', db_path)
    raise SystemExit(0)

# Update restaurants in DB to use images/<filename> for first 10 restaurants if corresponding file exists
conn = sqlite3.connect(db_path)
cur = conn.cursor()

cur.execute('SELECT restaurant_id, name, image_path FROM restaurants')
rows = cur.fetchall()

for r in rows:
    rid = r[0]
    # try candidate filenames: restaurant_<id>.jpg or restaurant_<n>.jpg
    candidates = [f'restaurant_{rid}.jpg', f'restaurant_{rid}.jpeg', f'restaurant_{rid}.png', f'restaurant_{rid}.gif']
    chosen = None
    for c in candidates:
        if c in copied:
            chosen = c
            break
    if chosen is None:
        # fallback to restaurant_1.jpg,2,3 based on modulo
        alt = f'restaurant_{(rid-1) % 40 + 1}.jpg'
        if alt in copied:
            chosen = alt
    if chosen:
        newpath = f'images/{chosen}'
        try:
            cur.execute('UPDATE restaurants SET image_path = ? WHERE restaurant_id = ?', (newpath, rid))
            print('Updated', rid, '->', newpath)
        except Exception as e:
            print('DB update error', rid, e)

conn.commit()
conn.close()
print('Migration complete')

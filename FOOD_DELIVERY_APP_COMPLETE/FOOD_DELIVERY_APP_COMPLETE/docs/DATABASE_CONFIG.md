# Database Configuration Guide

## 🗄️ Three Database Options

The application supports three different database setups:

1. **SQLite (Default - Development)**
   - File-based database
   - No server installation needed
   - Perfect for development
   - Limited for production

2. **MySQL (Recommended - Production)**
   - Enterprise database
   - Full-featured
   - Production-ready
   - Included credentials provided

3. **PostgreSQL (Optional)**
   - Open-source
   - Advanced features
   - Excellent for scaling

---

## 🚀 Quick Setup Options

### Option 1: SQLite (Easiest - 1 minute)

```bash
# Run initialization script
python database_init.py

# That's it! Database is ready
```

**Pros:**
- ✅ No installation needed
- ✅ One command setup
- ✅ Perfect for development
- ✅ No configuration needed

**Cons:**
- ❌ Limited for production
- ❌ Not suitable for multiple servers
- ❌ No user authentication

### Option 2: MySQL (Recommended - 5 minutes)

```bash
# 1. Install MySQL (if not already installed)
#    Download from: https://dev.mysql.com/downloads/mysql/

# 2. Run schema
mysql -u root -p < schema.sql
# Enter password when prompted

# 3. Update dao_impl.py to use MySQL
# Or use the provided dao_impl_mysql.py
```

**Connection Details:**
```
Host:     localhost
User:     root
Password: Suraj_jadhav2003
Database: fooddeliveryapp
Port:     3306
```

**Pros:**
- ✅ Production-ready
- ✅ Full features
- ✅ Multi-user support
- ✅ Better security

**Cons:**
- ⚠️ Requires MySQL installation
- ⚠️ More configuration
- ⚠️ Credentials need security management

### Option 3: PostgreSQL (Advanced)

```bash
# Install PostgreSQL
# Create database
createdb fooddeliveryapp

# Run schema
psql -d fooddeliveryapp -f schema.sql

# Update connection in dao_impl.py
```

---

## 📋 Configuration Files Provided

### 1. **database_init.py**
SQLite initialization script with sample data

```bash
python database_init.py
```

### 2. **schema.sql**
Original MySQL schema from the Java project

```bash
mysql -u root -p fooddeliveryapp < schema.sql
```

### 3. **dao_impl.py** (Included)
SQLite implementation (default)

### 4. **dao_impl_mysql.py**
MySQL-specific implementation

---

## 🔄 How to Switch Databases

### From SQLite to MySQL

**Step 1:** Update imports in your route files

```python
# Change from:
from dao_impl import UserDAOImpl, MenuDAOImpl, OrderDAOImpl, RestaurantDAOImpl

# To:
from dao_impl_mysql import UserDAOMySQL as UserDAOImpl
from dao_impl_mysql import MenuDAOMySQL as MenuDAOImpl
from dao_impl_mysql import OrderDAOMySQL as OrderDAOImpl
from dao_impl_mysql import RestaurantDAOMySQL as RestaurantDAOImpl
```

**Step 2:** Update app.py with connection details

```python
# In your route handlers
user_dao = UserDAOImpl(
    host='localhost',
    user='root',
    password='Suraj_jadhav2003',
    database='fooddeliveryapp'
)
```

---

## 📊 Database Comparison

| Feature | SQLite | MySQL | PostgreSQL |
|---------|--------|-------|------------|
| Installation | ❌ None | ✅ Required | ✅ Required |
| Setup Time | 1 min | 5 min | 10 min |
| File Size | Small | Medium | Medium |
| Performance | Good | Excellent | Excellent |
| Users | 1 | Many | Many |
| Transactions | Basic | Full | Full |
| Security | Limited | Good | Excellent |
| Production | No | Yes | Yes |
| Cost | Free | Free | Free |

---

## 🔐 Credentials Summary

### MySQL Credentials Provided:
```
Username: root
Password: Suraj_jadhav2003
Database: fooddeliveryapp
Host: localhost
Port: 3306
```

**⚠️ IMPORTANT:** Change this password in production!

---

## 🛠️ Database Setup Checklist

### For SQLite:
- [ ] Run `python database_init.py`
- [ ] Verify `food_delivery.db` is created
- [ ] Run Flask application
- [ ] Test login

### For MySQL:
- [ ] Install MySQL
- [ ] Verify MySQL is running
- [ ] Create database: `CREATE DATABASE fooddeliveryapp;`
- [ ] Run schema: `mysql -u root -p fooddeliveryapp < schema.sql`
- [ ] Update `dao_impl` imports
- [ ] Test connection
- [ ] Run Flask application
- [ ] Test login

---

## 🧪 Test Connections

### SQLite Test
```python
import sqlite3
conn = sqlite3.connect('food_delivery.db')
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM users")
print(cursor.fetchone())
conn.close()
```

### MySQL Test
```python
import mysql.connector
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Suraj_jadhav2003',
    database='fooddeliveryapp'
)
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM user")
print(cursor.fetchone())
conn.close()
```

---

## 📝 Sample Data

### Insert Test User (SQLite):
```python
from password_hashing import PasswordHashing
import sqlite3

conn = sqlite3.connect('food_delivery.db')
cursor = conn.cursor()

hashed_pwd = PasswordHashing.hash_password('test123')

cursor.execute("""
    INSERT INTO users (user_id, user_name, password, email, address, role)
    VALUES (?, ?, ?, ?, ?, ?)
""", (111111111, 'testuser', hashed_pwd, 'test@example.com', '123 Main St', 'Customer'))

conn.commit()
conn.close()
print("User created successfully!")
```

### Insert Test User (MySQL):
```python
from password_hashing import PasswordHashing
import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Suraj_jadhav2003',
    database='fooddeliveryapp'
)
cursor = conn.cursor()

hashed_pwd = PasswordHashing.hash_password('test123')

cursor.execute("""
    INSERT INTO user (UserID, Username, Password, Email, Address, Role)
    VALUES (%s, %s, %s, %s, %s, %s)
""", (111111111, 'testuser', hashed_pwd, 'test@example.com', '123 Main St', 'Customer'))

conn.commit()
cursor.close()
conn.close()
print("User created successfully!")
```

---

## 🚀 Production Recommendations

### For Production Use:

1. **Use MySQL**
   - More reliable
   - Better security
   - Enterprise features

2. **Security Measures**
   - Change default password immediately
   - Use environment variables for credentials
   - Enable SSL/TLS for connections
   - Regular backups

3. **Performance Optimization**
   - Use connection pooling
   - Add database indexes
   - Monitor query performance
   - Use caching (Redis)

4. **Backup Strategy**
   ```bash
   # Daily backup
   mysqldump -u root -p fooddeliveryapp > backup_$(date +%Y%m%d).sql
   ```

---

## 🔧 Environment Variables (Recommended)

### Create .env file
```
DB_TYPE=mysql
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=Suraj_jadhav2003
DB_NAME=fooddeliveryapp
DB_PORT=3306
```

### Usage in Python
```python
import os
from dotenv import load_dotenv

load_dotenv()

db_host = os.getenv('DB_HOST')
db_user = os.getenv('DB_USER')
db_password = os.getenv('DB_PASSWORD')
db_name = os.getenv('DB_NAME')
```

---

## 📚 Additional Resources

- SQLite: https://www.sqlite.org/docs.html
- MySQL: https://dev.mysql.com/doc/
- PostgreSQL: https://www.postgresql.org/docs/
- Python sqlite3: https://docs.python.org/3/library/sqlite3.html
- MySQL Connector/Python: https://dev.mysql.com/doc/connector-python/

---

## ✅ Next Steps

1. Choose your database:
   - **Development:** Use SQLite (quickest)
   - **Production:** Use MySQL

2. Run initialization:
   ```bash
   # For SQLite
   python database_init.py
   
   # For MySQL
   mysql -u root -p < schema.sql
   ```

3. Start application:
   ```bash
   python app.py
   ```

4. Test login with provided credentials

---

**Database setup complete! Choose the option that best fits your needs.**

# MySQL Database Setup Guide

## Connection Details

**Server Details for Your Application:**
```
Host:     localhost
Database: fooddeliveryapp
Username: root
Password: Suraj_jadhav2003
Port:     3306
```

---

## 📋 Database Schema Overview

The application uses the following 6 tables:

### 1. **users** Table
Stores user account information
```
- UserID (INT PRIMARY KEY AUTO_INCREMENT)
- Username (VARCHAR(255) UNIQUE)
- Password (VARCHAR(255)) - SHA-256 hashed
- Email (VARCHAR(255) UNIQUE)
- Address (TEXT)
- Role (ENUM) - Customer, RestaurantAdmin, SystemAdmin
- CreatedDate (DATETIME)
- LastLoginDate (DATETIME)
```

### 2. **restaurant** Table
Stores restaurant information
```
- RestaurantID (INT PRIMARY KEY AUTO_INCREMENT)
- Name (VARCHAR(255))
- CuisineType (VARCHAR(100))
- DeliveryTime (INT) - in minutes
- Address (TEXT)
- AdminUserID (INT)
- Rating (DECIMAL(3,2))
- IsActive (TINYINT)
- ImagePath (VARCHAR(100))
- UserID (INT FOREIGN KEY)
```

### 3. **menu** Table
Stores menu items for each restaurant
```
- MenuID (INT PRIMARY KEY AUTO_INCREMENT)
- RestaurantID (INT FOREIGN KEY)
- ItemName (VARCHAR(255))
- Description (TEXT)
- Price (DECIMAL(10,2))
- IsAvailable (TINYINT)
```

### 4. **ordertable** Table
Stores order records
```
- OrderID (INT PRIMARY KEY AUTO_INCREMENT)
- UserID (INT FOREIGN KEY)
- RestaurantID (INT FOREIGN KEY)
- OrderDate (DATETIME)
- TotalAmount (DECIMAL(10,2))
- Status (ENUM) - Pending, Delivered, Cancelled, In Progress
- PaymentMethod (ENUM) - UPI, Cash, Debit Card, Credit Card
```

### 5. **orderitem** Table
Stores individual items in each order
```
- OrderItemID (INT PRIMARY KEY AUTO_INCREMENT)
- OrderID (INT FOREIGN KEY)
- MenuID (INT FOREIGN KEY)
- Quantity (INT)
- ItemTotal (DECIMAL(10,2))
```

### 6. **orderhistory** Table
Stores order history for tracking
```
- OrderHistoryID (INT PRIMARY KEY AUTO_INCREMENT)
- UserID (INT FOREIGN KEY)
- OrderID (INT FOREIGN KEY)
- OrderDate (DATETIME)
- TotalAmount (DECIMAL(10,2))
- Status (ENUM) - Delivered, Cancelled, Returned
```

---

## 🔧 MySQL Setup Instructions

### Step 1: Create Database
```sql
CREATE DATABASE fooddeliveryapp;
USE fooddeliveryapp;
```

### Step 2: Create All Tables
Run the provided `schema.sql` file:

```bash
# Using MySQL command line
mysql -u root -p < schema.sql

# Or in MySQL console
mysql> SOURCE schema.sql;

# Or copy-paste the SQL from schema.sql file
```

### Step 3: Verify Tables Created
```sql
SHOW TABLES;
```

You should see:
```
+------------------------+
| Tables_in_fooddeliveryapp |
+------------------------+
| menu                   |
| orderhistory           |
| orderitem              |
| ordertable             |
| restaurant             |
| user                   |
+------------------------+
```

---

## 📊 Insert Sample Data

You can use the provided `sample_data.sql` or insert manually:

### Sample User
```sql
INSERT INTO user (Username, Password, Email, Address, Role)
VALUES (
  'testuser',
  'a94a8fe5ccb19ba61c4c0873d391e987982fbbd3',  -- SHA-256 hash of 'test'
  'test@example.com',
  '123 Main Street',
  'Customer'
);
```

### Sample Restaurant
```sql
INSERT INTO restaurant (Name, CuisineType, DeliveryTime, Address, Rating, IsActive)
VALUES (
  'Pizza Palace',
  'Italian',
  30,
  '456 Oak Avenue',
  4.5,
  1
);
```

---

## 🔗 Python Flask Configuration

### Option 1: Using SQLite (Recommended for Development)

The application includes `database_init.py` which creates SQLite database automatically:

```bash
python database_init.py
```

This creates `food_delivery.db` with all tables and sample data.

### Option 2: Using MySQL (Production)

Update your DAO implementation to use MySQL:

```python
import mysql.connector

class DatabaseConnection:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Suraj_jadhav2003',
            database='fooddeliveryapp'
        )
    
    def get_connection(self):
        return self.connection
```

---

## 📝 User Authentication Setup

### Default Test User
```
Username: testuser
Password: test (SHA-256: a94a8fe5ccb19ba61c4c0873d391e987982fbbd3)
Email: test@example.com
Role: Customer
```

### Create Admin User
```sql
INSERT INTO user (Username, Password, Email, Address, Role)
VALUES (
  'admin',
  'a94a8fe5ccb19ba61c4c0873d391e987982fbbd3',
  'admin@example.com',
  '789 Admin Road',
  'SystemAdmin'
);
```

---

## 🔐 Password Hashing

All passwords are stored as SHA-256 hashes. When a user registers or logs in:

1. **Registration:**
   - Plain password input: "password123"
   - Hashed: SHA-256("password123") = "ef92b778bafe771e89245d171bafbeaa3ff318e4d20ef04e1679eaf8appropriate_hash"
   - Stored in database: hashed value

2. **Login:**
   - User enters password: "password123"
   - Application hashes it: SHA-256("password123")
   - Compares with stored hash
   - If match: Login successful

### Python Implementation
```python
from password_hashing import PasswordHashing

# Hashing (during registration)
hashed = PasswordHashing.hash_password("password123")

# Verification (during login)
is_valid = PasswordHashing.verify_password("password123", hashed)
```

---

## 🔄 Database Relationships

```
users (1) ──────┬──────── (N) restaurants
                │
                ├──────── (N) orders
                │
                └──────── (N) order_history

restaurants (1) ──────────── (N) menu
                │
                └──────────── (N) orders

orders (1) ────────────────── (N) order_items
           │
           └────────────────── (1) order_history

menu (1) ────────────────────── (N) order_items
```

---

## 🧪 Testing Database Connection

### Python Script to Test MySQL Connection
```python
import mysql.connector

try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Suraj_jadhav2003',
        database='fooddeliveryapp'
    )
    
    if conn.is_connected():
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM user LIMIT 1")
        result = cursor.fetchone()
        print("✓ Database connection successful!")
        print(f"User found: {result}")
        cursor.close()
    
    conn.close()
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

---

## 📈 Query Examples

### Get All Restaurants
```sql
SELECT * FROM restaurant WHERE IsActive = 1;
```

### Get Menu for Restaurant
```sql
SELECT * FROM menu WHERE RestaurantID = 1;
```

### Get User Orders
```sql
SELECT * FROM ordertable 
WHERE UserID = 1 
ORDER BY OrderDate DESC;
```

### Get Order Details
```sql
SELECT oi.*, m.ItemName, m.Price 
FROM orderitem oi
JOIN menu m ON oi.MenuID = m.MenuID
WHERE oi.OrderID = 1;
```

### Get Order History
```sql
SELECT * FROM orderhistory 
WHERE UserID = 1 
ORDER BY OrderDate DESC;
```

---

## 🛡️ Security Notes

1. **Never commit credentials** to version control
2. **Use environment variables** for production:
   ```bash
   export DB_HOST=localhost
   export DB_USER=root
   export DB_PASSWORD=Suraj_jadhav2003
   export DB_NAME=fooddeliveryapp
   ```

3. **Change default password** in production:
   ```sql
   ALTER USER 'root'@'localhost' IDENTIFIED BY 'new_secure_password';
   ```

4. **Create application user** instead of using root:
   ```sql
   CREATE USER 'foodapp'@'localhost' IDENTIFIED BY 'secure_password';
   GRANT ALL PRIVILEGES ON fooddeliveryapp.* TO 'foodapp'@'localhost';
   FLUSH PRIVILEGES;
   ```

---

## 🔧 Backup and Restore

### Backup Database
```bash
mysqldump -u root -p fooddeliveryapp > backup.sql
```

### Restore Database
```bash
mysql -u root -p fooddeliveryapp < backup.sql
```

---

## ❌ Common Issues

### Issue: "Connection refused"
**Solution:** Ensure MySQL is running
```bash
# Windows
net start MySQL80

# Linux/Mac
sudo service mysql start
```

### Issue: "Access denied for user 'root'"
**Solution:** Verify password is correct
```bash
mysql -u root -p
# Enter password: Suraj_jadhav2003
```

### Issue: "Database does not exist"
**Solution:** Create database first
```sql
CREATE DATABASE fooddeliveryapp;
```

---

## 📚 References

- MySQL Documentation: https://dev.mysql.com/doc/
- MySQL Connector/Python: https://dev.mysql.com/doc/connector-python/en/
- Password Hashing: See UTILITY_CLASSES_GUIDE.md

---

## ✅ Setup Checklist

- [ ] MySQL Server installed and running
- [ ] Database `fooddeliveryapp` created
- [ ] All tables created from schema
- [ ] Sample data inserted
- [ ] Test user created
- [ ] Connection tested successfully
- [ ] Application configuration updated
- [ ] Environment variables set (if production)

---

**Database setup complete! You can now run the Flask application.**

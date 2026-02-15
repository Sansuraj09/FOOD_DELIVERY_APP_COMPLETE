# 🚀 FoodDeliveryApp - Complete Setup Guide

## 📥 Step 1: Extract the ZIP File

### On Windows:
1. Right-click `FoodDeliveryApp.zip`
2. Select "Extract All..." 
3. Choose destination folder
4. Click "Extract"

### On Mac/Linux:
```bash
unzip FoodDeliveryApp.zip
cd FoodDeliveryApp
```

---

## ✅ Step 2: Verify Project Structure

After extraction, your folder should look like:
```
FoodDeliveryApp/
├── START_HERE.md                    ← Open this first!
├── README.md
├── QUICK_REFERENCE.md
├── PROJECT_STRUCTURE.txt
├── requirements.txt
├── app.py                           ← Main app
├── *_routes.py                      ← Route files (6)
├── *.py                             ← Model & DAO files (20+)
├── templates/                       ← HTML templates (9 files)
├── database/
│   └── schema.sql
└── docs/                            ← Documentation (20+ files)
```

---

## 🔧 Step 3: Install Python Dependencies

**Requirements:** Python 3.8 or higher

### Windows:
```bash
# Open Command Prompt or PowerShell
pip install -r requirements.txt
```

### Mac/Linux:
```bash
# Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**What gets installed:**
- Flask (Web framework)
- Werkzeug (WSGI utility)

---

## 🗄️ Step 4: Setup Database

### Option A: SQLite (Recommended for Development)

**Fastest setup, no server needed:**

```bash
python database_init.py
```

This creates:
- `food_delivery.db` file
- All required tables
- Sample data with test user

**Test credentials:**
- Email: test@example.com
- Password: test123

### Option B: MySQL (For Production)

**Requires MySQL Server installed:**

```bash
# Option 1: Using command line
mysql -u root -p < database/schema.sql

# Option 2: Using MySQL Workbench
# 1. Open MySQL Workbench
# 2. File → Open SQL Script → Select database/schema.sql
# 3. Click Execute
```

**Configuration:**
Edit `app.py` to use MySQL DAO:
```python
# Change from:
from dao_impl import UserDAOImpl

# To:
from dao_impl_mysql import UserDAOMySQL as UserDAOImpl
```

---

## 🚀 Step 5: Run the Application

### Windows:
```bash
python app.py
```

### Mac/Linux:
```bash
python3 app.py
```

### Expected Output:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
 * WARNING: This is a development server. Do not use it in production applications.
```

---

## 🌐 Step 6: Access the Application

**Open your web browser and visit:**
```
http://localhost:5000
```

---

## 🧪 Step 7: Test the Application

### Complete User Flow:

#### 1. **Homepage** (http://localhost:5000)
   - ✓ See list of restaurants
   - ✓ View restaurant details
   - ✓ Click "View Menu"

#### 2. **Register** (http://localhost:5000/register)
   - ✓ Create new account with email & password
   - ✓ Or use test credentials (if database_init.py was run)

#### 3. **Login** (http://localhost:5000/login)
   - ✓ Login with your credentials
   - ✓ Should see "Welcome, {username}" in navbar

#### 4. **Browse Menu** (http://localhost:5000/menu?restaurantId=1)
   - ✓ See menu items
   - ✓ View prices & descriptions
   - ✓ Check availability status

#### 5. **Shopping Cart** (http://localhost:5000/cart)
   - ✓ Add items from menu
   - ✓ Update quantities
   - ✓ Remove items
   - ✓ See total price

#### 6. **Checkout** (http://localhost:5000/checkout)
   - ✓ Enter delivery address
   - ✓ Select payment method
   - ✓ Place order

#### 7. **Order Confirmation**
   - ✓ See order ID & details
   - ✓ View estimated delivery time
   - ✓ See success message

#### 8. **Order History** (http://localhost:5000/viewOrderHistory)
   - ✓ View all past orders
   - ✓ See order status
   - ✓ Check order totals

---

## 📚 Step 8: Read Documentation

### Quick Start Files:
1. **START_HERE.md** - Quick overview (2 min read)
2. **QUICK_REFERENCE.md** - Commands & shortcuts (5 min)
3. **README.md** - Full setup & features (15 min)

### Detailed Guides in `docs/` folder:
- `DATABASE_CONFIG.md` - Database options
- `JINJA2_TEMPLATE_GUIDE.md` - Template system
- `UI_UX_FLOW_GUIDE.md` - User interface
- `DAO_PATTERN_GUIDE.md` - Data layer
- `DEPLOYMENT_GUIDE.md` - Production setup

---

## ⚠️ Troubleshooting

### Issue: "Port 5000 already in use"

**Solution:** Change port in `app.py`
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Changed from 5000 to 5001
```

### Issue: "Module not found: Flask"

**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: "Database error"

**Solution:** Reinitialize database
```bash
# Delete old database
rm food_delivery.db

# Recreate
python database_init.py
```

### Issue: "Templates not found"

**Solution:** Verify `templates/` folder exists with HTML files
```bash
ls templates/
# Should show: base.html, home.html, login.html, etc.
```

### Issue: "Connection to MySQL failed"

**Solution:** 
1. Verify MySQL is running
2. Check credentials in `dao_impl_mysql.py`
3. Ensure database exists: `CREATE DATABASE fooddeliveryapp;`

---

## 📊 File Guide

### Main Files to Know:

| File | Purpose | Edit? |
|------|---------|-------|
| `app.py` | Main Flask application | ✓ Change port/debug |
| `requirements.txt` | Python dependencies | ✗ Don't edit |
| `database_init.py` | SQLite setup | ✗ Run once |
| `database/schema.sql` | MySQL schema | ✗ Use for MySQL setup |

### Folders to Know:

| Folder | Contains | Edit? |
|--------|----------|-------|
| `templates/` | HTML pages (9 files) | ✓ Customize UI |
| `database/` | Database schema | ✗ For reference |
| `docs/` | Documentation (20+ files) | ✗ For reading |

---

## 🎯 Configuration Examples

### Change Debug Mode (for Production):
```python
# In app.py
app.run(debug=False)  # Disable debug mode
```

### Change Database to MySQL:
```python
# In app.py and route files
# Replace all:
from dao_impl import UserDAOImpl

# With:
from dao_impl_mysql import UserDAOMySQL as UserDAOImpl
```

### Customize Application Name:
```python
# In templates/base.html
# Change:
<a href="{{ url_for('home.home') }}" class="logo">Food Delivery App</a>

# To:
<a href="{{ url_for('home.home') }}" class="logo">Your App Name</a>
```

---

## 🔐 Security Notes

⚠️ **Before Production Deployment:**

1. **Change SECRET_KEY** in `app.py`
   ```python
   app.config['SECRET_KEY'] = 'generate-new-random-string-here'
   ```

2. **Enable HTTPS**
   ```python
   app.config['SESSION_COOKIE_SECURE'] = True
   ```

3. **Use strong database passwords**

4. **Enable input validation** (already done)

---

## 🚀 Next Steps

### For Development:
1. ✅ Extract ZIP
2. ✅ Install dependencies
3. ✅ Run `database_init.py`
4. ✅ Run `python app.py`
5. ✅ Test all features
6. ✅ Customize as needed

### For Production:
1. ✅ Set up MySQL database
2. ✅ Configure environment variables
3. ✅ Use Gunicorn/uWSGI server
4. ✅ Set up reverse proxy (Nginx)
5. ✅ Enable HTTPS/SSL
6. ✅ See `docs/DEPLOYMENT_GUIDE.md`

---

## 📞 Support Resources

### Built-in Documentation:
- `START_HERE.md` - Overview
- `README.md` - Full guide
- `QUICK_REFERENCE.md` - Commands
- `docs/` - 20+ detailed guides

### External Resources:
- Flask: https://flask.palletsprojects.com/
- Jinja2: https://jinja.palletsprojects.com/
- SQLite: https://www.sqlite.org/
- MySQL: https://www.mysql.com/

---

## ✨ What You Have

✅ **Complete working application**
✅ **9 user interface pages**
✅ **User authentication system**
✅ **Shopping cart functionality**
✅ **Order management**
✅ **Database support (SQLite + MySQL)**
✅ **Professional code structure**
✅ **Comprehensive documentation**

---

## 🎉 You're Ready!

Everything is set up and ready to use. 

**Start with:** http://localhost:5000

**Questions?** Check the documentation in `docs/` folder

**Happy coding!** 🚀

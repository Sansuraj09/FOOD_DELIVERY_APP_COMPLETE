# Food Delivery Application - Python/Flask Conversion

## Overview
This document describes the Python/Flask conversion of the Java servlet-based food delivery application.

## Project Structure

```
food-delivery/
├── app.py                      # Main Flask application
├── cart.py                     # Cart model
├── cart_item.py               # CartItem model
├── menu.py                    # Menu model
├── order.py                   # Order model
├── order_item.py              # OrderItem model
├── order_history.py           # OrderHistory model
├── restaurant.py              # Restaurant model
├── user.py                    # User model
├── cart_routes.py             # Cart route handlers
├── checkout_routes.py         # Checkout route handlers
├── home_routes.py             # Home page route
├── auth_routes.py             # Authentication routes (login, register, logout)
├── menu_routes.py             # Menu and cart view routes
├── order_history_routes.py    # Order history route
├── dao_base.py                # Abstract DAO base classes
├── dao_impl.py                # Concrete DAO implementations
├── password_hashing.py        # Password hashing utility
├── user_id_generator.py       # User ID generation utility
├── templates/                 # HTML templates (Jinja2)
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── menu.html
│   ├── cart.html
│   ├── checkout.html
│   ├── order_confirmation.html
│   └── vieworderhistory.html
└── food_delivery.db          # SQLite database

```

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup Steps

1. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install required packages:**
```bash
pip install flask
```

3. **Initialize the database:**
Create the database schema by running:
```python
python database_init.py
```

4. **Run the application:**
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Route Mapping

### Authentication Routes
- `GET /login` - Display login page
- `POST /login` - Handle login
- `GET /register` - Display registration page
- `POST /register` - Handle user registration
- `GET /logout` - Logout user

### Home Routes
- `GET /` - Display home page with restaurants
- `GET /home` - Display home page with restaurants

### Menu Routes
- `GET /menu?restaurantId=<id>` - Display menu for a restaurant
- `GET /cart` - Display shopping cart

### Cart Routes
- `POST /cart` - Handle cart operations (add, update, remove)

### Checkout Routes
- `GET /checkout` - Display checkout page
- `POST /checkout` - Process order checkout
- `GET /order-confirmation` - Display order confirmation

### Order History Routes
- `GET /viewOrderHistory` - Display user's order history

## Key Differences from Java Servlets

### 1. **Session Management**
**Java Servlet:**
```java
HttpSession session = request.getSession();
session.setAttribute("loggedInUser", user);
```

**Python/Flask:**
```python
from flask import session
session['loggedInUser'] = user
session.modified = True
```

### 2. **Request Parameters**
**Java Servlet:**
```java
String email = request.getParameter("email");
int quantity = Integer.parseInt(request.getParameter("quantity"));
```

**Python/Flask:**
```python
from flask import request
email = request.form.get('email')
quantity = int(request.form.get('quantity'))
```

### 3. **Redirects and Forwarding**
**Java Servlet:**
```java
response.sendRedirect("login.jsp");
request.getRequestDispatcher("home.jsp").forward(request, response);
```

**Python/Flask:**
```python
from flask import redirect, url_for, render_template
return redirect(url_for('auth.login'))
return render_template('home.html', variables=variables)
```

### 4. **DAO Pattern**
**Java:** Uses inheritance with abstract classes
```java
public abstract class UserDAO {
    abstract User getUserByEmail(String email);
}
```

**Python:** Uses ABC (Abstract Base Classes)
```python
from abc import ABC, abstractmethod

class UserDAO(ABC):
    @abstractmethod
    def get_user_by_email(self, email):
        pass
```

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    user_name TEXT NOT NULL,
    password TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    address TEXT,
    role TEXT
);
```

### Restaurants Table
```sql
CREATE TABLE restaurants (
    restaurant_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    cuisine_type TEXT,
    delivery_time INTEGER,
    address TEXT,
    admin_user_id INTEGER,
    rating REAL,
    is_active BOOLEAN,
    image_path TEXT
);
```

### Menu Table
```sql
CREATE TABLE menu (
    menu_id INTEGER PRIMARY KEY AUTOINCREMENT,
    restaurant_id INTEGER NOT NULL,
    item_name TEXT NOT NULL,
    description TEXT,
    price REAL NOT NULL,
    is_available BOOLEAN,
    FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id)
);
```

### Orders Table
```sql
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    restaurant_id INTEGER NOT NULL,
    order_date DATETIME,
    total_amount REAL,
    status TEXT,
    payment_method TEXT,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id)
);
```

### Order Items Table
```sql
CREATE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL,
    menu_id INTEGER NOT NULL,
    quantity INTEGER,
    item_total REAL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (menu_id) REFERENCES menu(menu_id)
);
```

## Security Considerations

1. **Password Hashing:**
   - Uses SHA-256 with salt
   - Implements constant-time comparison to prevent timing attacks

2. **Session Security:**
   - Set `SESSION_COOKIE_HTTPONLY = True` to prevent JavaScript access
   - Use HTTPS in production (`SESSION_COOKIE_SECURE = True`)

3. **Input Validation:**
   - All user inputs are validated before processing
   - Integer parsing with try-catch for numeric inputs

## Usage Examples

### Adding to Cart
```python
POST /cart
{
    "action": "add",
    "itemId": "5",
    "quantity": "2"
}
```

### User Login
```python
POST /login
{
    "email": "user@example.com",
    "password": "password123"
}
```

### Checkout
```python
POST /checkout
{
    "paymentMethod": "credit_card"
}
```

## Future Enhancements

1. Implement ORM (SQLAlchemy) for better database abstraction
2. Add REST API endpoints
3. Implement JWT tokens for stateless authentication
4. Add email notifications for order status
5. Implement payment gateway integration
6. Add admin dashboard
7. Implement rating and review system

## Troubleshooting

### Database Errors
- Ensure `food_delivery.db` exists and is writable
- Check database schema matches expected tables

### Session Issues
- Verify `SECRET_KEY` is set in app configuration
- Check session timeout settings

### Import Errors
- Ensure all modules are in the same directory or in PYTHONPATH
- Verify all dependencies are installed with `pip install -r requirements.txt`

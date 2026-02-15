"""
SQLite Database Schema for Food Delivery Application
This script creates all necessary tables for the application
"""

import sqlite3
from datetime import datetime


def create_sqlite_schema(db_name='food_delivery.db'):
    """
    Create SQLite database schema
    
    Args:
        db_name (str): Name of the SQLite database file
    """
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    try:
        # Drop existing tables (for fresh installation)
        cursor.execute("DROP TABLE IF EXISTS order_items")
        cursor.execute("DROP TABLE IF EXISTS order_history")
        cursor.execute("DROP TABLE IF EXISTS orders")
        cursor.execute("DROP TABLE IF EXISTS menu")
        cursor.execute("DROP TABLE IF EXISTS restaurants")
        cursor.execute("DROP TABLE IF EXISTS users")
        
        # Create Users Table
        cursor.execute("""
            CREATE TABLE users (
                user_id INTEGER PRIMARY KEY,
                user_name TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                address TEXT,
                role TEXT CHECK(role IN ('Customer', 'RestaurantAdmin', 'SystemAdmin')),
                created_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                last_login_date DATETIME
            )
        """)
        
        # Create Restaurants Table
        cursor.execute("""
            CREATE TABLE restaurants (
                restaurant_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                cuisine_type TEXT,
                delivery_time INTEGER,
                address TEXT NOT NULL,
                admin_user_id INTEGER,
                rating REAL DEFAULT 0.0,
                is_active BOOLEAN DEFAULT 1,
                image_path TEXT,
                user_id INTEGER,
                FOREIGN KEY(user_id) REFERENCES users(user_id)
            )
        """)
        
        # Create Menu Table
        cursor.execute("""
            CREATE TABLE menu (
                menu_id INTEGER PRIMARY KEY AUTOINCREMENT,
                restaurant_id INTEGER NOT NULL,
                item_name TEXT NOT NULL,
                description TEXT,
                price REAL NOT NULL,
                is_available BOOLEAN DEFAULT 1,
                FOREIGN KEY(restaurant_id) REFERENCES restaurants(restaurant_id)
            )
        """)
        
        # Create Orders Table
        cursor.execute("""
            CREATE TABLE orders (
                order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                restaurant_id INTEGER NOT NULL,
                order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                total_amount REAL NOT NULL,
                status TEXT CHECK(status IN ('Pending', 'Delivered', 'Cancelled', 'In Progress')),
                payment_method TEXT CHECK(payment_method IN ('UPI', 'Cash', 'Debit Card', 'Credit Card')),
                FOREIGN KEY(user_id) REFERENCES users(user_id),
                FOREIGN KEY(restaurant_id) REFERENCES restaurants(restaurant_id)
            )
        """)
        
        # Create Order Items Table
        cursor.execute("""
            CREATE TABLE order_items (
                order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                menu_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                item_total REAL NOT NULL,
                FOREIGN KEY(order_id) REFERENCES orders(order_id),
                FOREIGN KEY(menu_id) REFERENCES menu(menu_id)
            )
        """)
        
        # Create Order History Table
        cursor.execute("""
            CREATE TABLE order_history (
                order_history_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                order_id INTEGER,
                order_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                total_amount REAL,
                status TEXT CHECK(status IN ('Delivered', 'Cancelled', 'Returned')),
                FOREIGN KEY(user_id) REFERENCES users(user_id),
                FOREIGN KEY(order_id) REFERENCES orders(order_id)
            )
        """)
        
        # Create Indexes for faster queries
        cursor.execute("CREATE INDEX idx_restaurants_active ON restaurants(is_active)")
        cursor.execute("CREATE INDEX idx_menu_restaurant ON menu(restaurant_id)")
        cursor.execute("CREATE INDEX idx_orders_user ON orders(user_id)")
        cursor.execute("CREATE INDEX idx_orders_status ON orders(status)")
        cursor.execute("CREATE INDEX idx_order_items_order ON order_items(order_id)")
        cursor.execute("CREATE INDEX idx_order_history_user ON order_history(user_id)")
        
        conn.commit()
        print(f"✓ SQLite schema created successfully in '{db_name}'")
        
    except Exception as e:
        print(f"✗ Error creating schema: {e}")
        conn.rollback()
    finally:
        conn.close()


def insert_sample_data(db_name='food_delivery.db'):
    """
    Insert sample data for testing
    
    Args:
        db_name (str): Name of the SQLite database file
    """
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    try:
        # Sample Users
        sample_users = [
            (111111111, 'john_doe', 'a94a8fe5ccb19ba61c4c0873d391e987982fbbd3', 'john@example.com', '123 Main St', 'Customer'),
            (222222222, 'pizza_admin', 'a94a8fe5ccb19ba61c4c0873d391e987982fbbd3', 'pizzaadmin@example.com', '456 Oak Ave', 'RestaurantAdmin'),
            (333333333, 'system_admin', 'a94a8fe5ccb19ba61c4c0873d391e987982fbbd3', 'sysadmin@example.com', '789 System St', 'SystemAdmin'),
        ]
        
        for user in sample_users:
            cursor.execute("""
                INSERT INTO users (user_id, user_name, password, email, address, role)
                VALUES (?, ?, ?, ?, ?, ?)
            """, user)
        
        # Sample Restaurants
        sample_restaurants = [
            (1, 'Pizza Palace', 'Italian', 30, '100 Pizza St', 222222222, 4.5, 1, '/images/pizza.jpg', 222222222),
            (2, 'Burger Barn', 'American', 25, '200 Burger Ave', 222222222, 4.2, 1, '/images/burger.jpg', 222222222),
            (3, 'Curry House', 'Indian', 35, '300 Curry Ln', 222222222, 4.7, 1, '/images/curry.jpg', 222222222),
        ]
        
        for restaurant in sample_restaurants:
            cursor.execute("""
                INSERT INTO restaurants (restaurant_id, name, cuisine_type, delivery_time, address, admin_user_id, rating, is_active, image_path, user_id)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, restaurant)
        
        # Sample Menu Items
        sample_menu = [
            (1, 1, 'Margherita Pizza', 'Classic pizza with tomato and mozzarella', 12.99, 1),
            (2, 1, 'Pepperoni Pizza', 'Pizza with pepperoni and cheese', 14.99, 1),
            (3, 2, 'Classic Burger', 'Burger with beef patty and lettuce', 9.99, 1),
            (4, 2, 'Cheese Burger', 'Burger with extra cheese', 10.99, 1),
            (5, 3, 'Chicken Tikka', 'Spiced chicken pieces', 11.99, 1),
            (6, 3, 'Biryani', 'Traditional rice dish', 13.99, 1),
        ]
        
        for menu_item in sample_menu:
            cursor.execute("""
                INSERT INTO menu (menu_id, restaurant_id, item_name, description, price, is_available)
                VALUES (?, ?, ?, ?, ?, ?)
            """, menu_item)
        
        # Sample Orders
        sample_orders = [
            (1, 111111111, 1, datetime.now(), 27.98, 'Delivered', 'Credit Card'),
            (2, 111111111, 2, datetime.now(), 20.98, 'Pending', 'UPI'),
        ]
        
        for order in sample_orders:
            cursor.execute("""
                INSERT INTO orders (order_id, user_id, restaurant_id, order_date, total_amount, status, payment_method)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, order)
        
        # Sample Order Items
        sample_order_items = [
            (1, 1, 1, 2, 25.98),
            (2, 1, 2, 2, 19.98),
        ]
        
        for order_item in sample_order_items:
            cursor.execute("""
                INSERT INTO order_items (order_item_id, order_id, menu_id, quantity, item_total)
                VALUES (?, ?, ?, ?, ?)
            """, order_item)
        
        conn.commit()
        print("✓ Sample data inserted successfully")
        
    except Exception as e:
        print(f"✗ Error inserting sample data: {e}")
        conn.rollback()
    finally:
        conn.close()


if __name__ == '__main__':
    # Create schema
    create_sqlite_schema()
    
    # Insert sample data
    insert_sample_data()
    
    print("\n✓ Database initialization complete!")
    print("  You can now run: python app.py")

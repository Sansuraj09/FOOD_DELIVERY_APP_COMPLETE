"""
Lightweight concrete DAO implementations using SQLite.
This file provides the minimal methods used by the Flask routes:
- RestaurantDAOImpl.get_all_restaurants()
- MenuDAOImpl.get_menu(), get_all_menu_by_restaurant()
- UserDAOImpl.get_user_by_email(), add_user()
- OrderDAOImpl.add_order(), add_order_items(), get_all_orders_by_user()

Uses the pre-initialized database at `database/food_delivery.db`.
"""

import sqlite3
from typing import List, Optional
from datetime import datetime
import os

from user import User
from menu import Menu
from order import Order
from order_item import OrderItem
from restaurant import Restaurant

DB_DEFAULT = os.path.join(os.path.dirname(__file__), '..', 'database', 'food_delivery.db')


class DatabaseConnection:
    def __init__(self, db_name: str = DB_DEFAULT):
        self.db_name = db_name

    def get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn


class UserDAOImpl:
    def __init__(self, db_name: str = DB_DEFAULT):
        self.db = DatabaseConnection(db_name)

    def add_user(self, user: User) -> bool:
        conn = self.db.get_connection()
        cur = conn.cursor()
        try:
            cur.execute(
                """INSERT INTO users (user_id, user_name, password, email, address, role)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (user.get_user_id(), user.get_user_name(), user.get_password(), user.get_email(), user.get_address(), user.get_role())
            )
            conn.commit()
            return True
        except Exception as e:
            print('add_user error:', e)
            return False
        finally:
            conn.close()

    def get_user_by_email(self, email: str) -> Optional[User]:
        conn = self.db.get_connection()
        cur = conn.cursor()
        try:
            cur.execute("SELECT * FROM users WHERE email = ?", (email,))
            row = cur.fetchone()
            if not row:
                return None
            return User(
                user_id=row['user_id'],
                user_name=row['user_name'],
                password=row['password'],
                email=row['email'],
                address=row['address'],
                role=row['role']
            )
        finally:
            conn.close()


class MenuDAOImpl:
    def __init__(self, db_name: str = DB_DEFAULT):
        self.db = DatabaseConnection(db_name)

    def get_menu(self, menu_id: int) -> Optional[Menu]:
        conn = self.db.get_connection()
        cur = conn.cursor()
        try:
            cur.execute("SELECT * FROM menu WHERE menu_id = ?", (menu_id,))
            row = cur.fetchone()
            if not row:
                return None
            return Menu(
                menu_id=row['menu_id'],
                restaurant_id=row['restaurant_id'],
                item_name=row['item_name'],
                description=row['description'],
                price=row['price'],
                is_available=bool(row['is_available'])
            )
        finally:
            conn.close()

    def get_all_menu_by_restaurant(self, restaurant_id: int) -> List[Menu]:
        conn = self.db.get_connection()
        cur = conn.cursor()
        try:
            cur.execute("SELECT * FROM menu WHERE restaurant_id = ?", (restaurant_id,))
            rows = cur.fetchall()
            menus = []
            for row in rows:
                menus.append(Menu(
                    menu_id=row['menu_id'],
                    restaurant_id=row['restaurant_id'],
                    item_name=row['item_name'],
                    description=row['description'],
                    price=row['price'],
                    is_available=bool(row['is_available'])
                ))
            return menus
        finally:
            conn.close()


class RestaurantDAOImpl:
    def __init__(self, db_name: str = DB_DEFAULT):
        self.db = DatabaseConnection(db_name)

    def get_all_restaurants(self) -> List[Restaurant]:
        conn = self.db.get_connection()
        cur = conn.cursor()
        try:
            cur.execute("SELECT * FROM restaurants WHERE is_active = 1")
            rows = cur.fetchall()
            rest_list = []
            for row in rows:
                rest_list.append(Restaurant(
                    restaurant_id=row['restaurant_id'],
                    name=row['name'],
                    cuisine_type=row['cuisine_type'],
                    delivery_time=row['delivery_time'],
                    address=row['address'],
                    admin_user_id=row['admin_user_id'],
                    rating=row['rating'],
                    is_active=bool(row['is_active']),
                    image_path=row.get('image_path') if 'image_path' in row.keys() else None
                ))
            return rest_list
        finally:
            conn.close()


class OrderDAOImpl:
    def __init__(self, db_name: str = DB_DEFAULT):
        self.db = DatabaseConnection(db_name)

    def add_order(self, order: Order) -> Optional[int]:
        conn = self.db.get_connection()
        cur = conn.cursor()
        try:
            order_date = order.get_order_date()
            # store as ISO string if datetime
            if hasattr(order_date, 'isoformat'):
                order_date = order_date.isoformat()
            cur.execute(
                """INSERT INTO orders (user_id, restaurant_id, order_date, total_amount, status, payment_method)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (order.get_user_id(), order.get_restaurant_id(), order_date, order.get_total_amount(), order.get_status(), order.get_payment_method())
            )
            conn.commit()
            return cur.lastrowid
        except Exception as e:
            print('add_order error:', e)
            return None
        finally:
            conn.close()

    def add_order_items(self, order_id: int, items: List[OrderItem]) -> bool:
        conn = self.db.get_connection()
        cur = conn.cursor()
        try:
            for item in items:
                cur.execute(
                    """INSERT INTO order_items (order_id, menu_id, quantity, item_total)
                       VALUES (?, ?, ?, ?)""",
                    (order_id, item.get_menu_id(), item.get_quantity(), item.get_item_total())
                )
            conn.commit()
            return True
        except Exception as e:
            print('add_order_items error:', e)
            return False
        finally:
            conn.close()

    def get_all_orders_by_user(self, user_id: int) -> List[Order]:
        conn = self.db.get_connection()
        cur = conn.cursor()
        try:
            cur.execute("SELECT * FROM orders WHERE user_id = ? ORDER BY order_date DESC", (user_id,))
            rows = cur.fetchall()
            orders = []
            for row in rows:
                orders.append(Order(
                    order_id=row['order_id'],
                    user_id=row['user_id'],
                    restaurant_id=row['restaurant_id'],
                    order_date=row['order_date'],
                    total_amount=row['total_amount'],
                    status=row['status'],
                    payment_method=row['payment_method']
                ))
            return orders
        finally:
            conn.close()

print(__doc__)
"""

Concrete implementations of DAO classes
These implement the actual database operations using SQLite
Converted from Java MySQL implementations to Python SQLite
"""

import sqlite3
from datetime import datetime
from typing import List, Optional

from user_dao import UserDAO
from menu_dao import MenuDAO
from order_dao import OrderDAO
from order_history_dao import OrderHistoryDAO
from order_item_dao import OrderItemDAO
from restaurant_dao import RestaurantDAO

from user import User
from menu import Menu
from order import Order
from order_item import OrderItem
from order_history import OrderHistory
from restaurant import Restaurant


class DatabaseConnection:
    """Helper class for database connection management"""
    
    def __init__(self, db_name: str = 'database/food_delivery.db'):
        self.db_name = db_name
    
    def get_connection(self) -> sqlite3.Connection:
        """
        Get database connection with row factory
        
        Returns:
            sqlite3.Connection: Database connection object
        """
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn


class UserDAOImpl(UserDAO):
    """
    Implementation of UserDAO using SQLite
    Converted from UserDAOImp.java
    """
    
    def __init__(self, db_name: str = 'database/food_delivery.db'):
        self.db = DatabaseConnection(db_name)
    
    def add_user(self, user: User) -> bool:
        """Add a new user to the database"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO users (user_id, user_name, password, email, address, role)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (user.get_user_id(), user.get_user_name(), user.get_password(),
                 user.get_email(), user.get_address(), user.get_role())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding user: {e}")
            return False
        finally:
            conn.close()
    
    def get_user(self, user_id: int) -> Optional[User]:
        """Get user by user ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
            row = cursor.fetchone()
            if row:
                return User(
                    user_id=row['user_id'],
                    user_name=row['user_name'],
                    password=row['password'],
                    email=row['email'],
                    address=row['address'],
                    role=row['role']
                )
            return None
        finally:
            conn.close()
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email address"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
            row = cursor.fetchone()
            if row:
                return User(
                    user_id=row['user_id'],
                    user_name=row['user_name'],
                    password=row['password'],
                    email=row['email'],
                    address=row['address'],
                    role=row['role']
                )
            return None
        finally:
            conn.close()
    
    def get_user_by_username(self, username: str) -> Optional[User]:
        """Get user by username"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM users WHERE user_name = ?", (username,))
            row = cursor.fetchone()
            if row:
                return User(
                    user_id=row['user_id'],
                    user_name=row['user_name'],
                    password=row['password'],
                    email=row['email'],
                    address=row['address'],
                    role=row['role']
                )
            return None
        finally:
            conn.close()
    
    def update_user(self, user: User) -> bool:
        """Update user information"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """UPDATE users SET user_name=?, password=?, email=?, address=?, role=?
                   WHERE user_id=?""",
                (user.get_user_name(), user.get_password(), user.get_email(),
                 user.get_address(), user.get_role(), user.get_user_id())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error updating user: {e}")
            return False
        finally:
            conn.close()
    
    def delete_user(self, user_id: int) -> bool:
        """Delete user by ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM users WHERE user_id = ?", (user_id,))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error deleting user: {e}")
            return False
        finally:
            conn.close()
    
    def get_all_users(self) -> List[User]:
        """Get all users from database"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM users")
            rows = cursor.fetchall()
            users = []
            for row in rows:
                users.append(User(
                    user_id=row['user_id'],
                    user_name=row['user_name'],
                    password=row['password'],
                    email=row['email'],
                    address=row['address'],
                    role=row['role']
                ))
            return users
        finally:
            conn.close()


class MenuDAOImpl(MenuDAO):
    """
    Implementation of MenuDAO using SQLite
    Converted from MenuDAOImp.java
    """
    
    def __init__(self, db_name: str = 'database/food_delivery.db'):
        self.db = DatabaseConnection(db_name)
    
    def add_menu(self, menu: Menu) -> bool:
        """Add a new menu item"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO menu (menu_id, restaurant_id, item_name, description, price, is_available)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (menu.get_menu_id(), menu.get_restaurant_id(), menu.get_item_name(),
                 menu.get_description(), menu.get_price(), menu.is_available())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding menu: {e}")
            return False
        finally:
            conn.close()
    
    def get_menu(self, menu_id: int) -> Optional[Menu]:
        """Get menu item by ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM menu WHERE menu_id = ?", (menu_id,))
            row = cursor.fetchone()
            if row:
                return Menu(
                    menu_id=row['menu_id'],
                    restaurant_id=row['restaurant_id'],
                    item_name=row['item_name'],
                    description=row['description'],
                    price=row['price'],
                    is_available=bool(row['is_available'])
                )
            return None
        finally:
            conn.close()
    
    def get_all_menu_by_restaurant(self, restaurant_id: int) -> List[Menu]:
        """Get all menu items for a restaurant"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM menu WHERE restaurant_id = ?", (restaurant_id,))
            rows = cursor.fetchall()
            menus = []
            for row in rows:
                menus.append(Menu(
                    menu_id=row['menu_id'],
                    restaurant_id=row['restaurant_id'],
                    item_name=row['item_name'],
                    description=row['description'],
                    price=row['price'],
                    is_available=bool(row['is_available'])
                ))
            return menus
        finally:
            conn.close()
    
    def update_menu(self, menu: Menu) -> bool:
        """Update menu item"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """UPDATE menu SET restaurant_id=?, item_name=?, description=?, price=?, is_available=?
                   WHERE menu_id=?""",
                (menu.get_restaurant_id(), menu.get_item_name(), menu.get_description(),
                 menu.get_price(), menu.is_available(), menu.get_menu_id())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error updating menu: {e}")
            return False
        finally:
            conn.close()
    
    def delete_menu(self, menu_id: int) -> bool:
        """Delete menu item"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM menu WHERE menu_id = ?", (menu_id,))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error deleting menu: {e}")
            return False
        finally:
            conn.close()


class OrderDAOImpl(OrderDAO):
    """
    Implementation of OrderDAO using SQLite
    Converted from OrderDAOImp.java
    """
    
    def __init__(self, db_name: str = 'database/food_delivery.db'):
        self.db = DatabaseConnection(db_name)
    
    def add_order(self, order: Order) -> int:
        """Add a new order and return generated order ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO orders (user_id, restaurant_id, order_date, total_amount, status, payment_method)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (order.get_user_id(), order.get_restaurant_id(), order.get_order_date(),
                 order.get_total_amount(), order.get_status(), order.get_payment_method())
            )
            conn.commit()
            return cursor.lastrowid
        except Exception as e:
            print(f"Error adding order: {e}")
            return None
        finally:
            conn.close()
    
    def add_order_items(self, order_id: int, items: List[OrderItem]) -> bool:
        """Add order items to an order"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            for item in items:
                cursor.execute(
                    """INSERT INTO order_items (order_id, menu_id, quantity, item_total)
                       VALUES (?, ?, ?, ?)""",
                    (order_id, item.get_menu_id(), item.get_quantity(), item.get_item_total())
                )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding order items: {e}")
            return False
        finally:
            conn.close()
    
    def get_order(self, order_id: int) -> Optional[Order]:
        """Get order by ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,))
            row = cursor.fetchone()
            if row:
                return Order(
                    order_id=row['order_id'],
                    user_id=row['user_id'],
                    restaurant_id=row['restaurant_id'],
                    order_date=row['order_date'],
                    total_amount=row['total_amount'],
                    status=row['status'],
                    payment_method=row['payment_method']
                )
            return None
        finally:
            conn.close()
    
    def get_all_orders_by_user(self, user_id: int) -> List[Order]:
        """Get all orders for a specific user"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM orders WHERE user_id = ? ORDER BY order_date DESC", (user_id,))
            rows = cursor.fetchall()
            orders = []
            for row in rows:
                orders.append(Order(
                    order_id=row['order_id'],
                    user_id=row['user_id'],
                    restaurant_id=row['restaurant_id'],
                    order_date=row['order_date'],
                    total_amount=row['total_amount'],
                    status=row['status'],
                    payment_method=row['payment_method']
                ))
            return orders
        finally:
            conn.close()
    
    def get_all_orders(self) -> List[Order]:
        """Get all orders from database"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM orders ORDER BY order_date DESC")
            rows = cursor.fetchall()
            orders = []
            for row in rows:
                orders.append(Order(
                    order_id=row['order_id'],
                    user_id=row['user_id'],
                    restaurant_id=row['restaurant_id'],
                    order_date=row['order_date'],
                    total_amount=row['total_amount'],
                    status=row['status'],
                    payment_method=row['payment_method']
                ))
            return orders
        finally:
            conn.close()
    
    def update_order(self, order: Order) -> bool:
        """Update order information"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """UPDATE orders SET user_id=?, restaurant_id=?, order_date=?, total_amount=?, status=?, payment_method=?
                   WHERE order_id=?""",
                (order.get_user_id(), order.get_restaurant_id(), order.get_order_date(),
                 order.get_total_amount(), order.get_status(), order.get_payment_method(), order.get_order_id())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error updating order: {e}")
            return False
        finally:
            conn.close()
    
    def delete_order(self, order_id: int) -> bool:
        """Delete order and all associated order items"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM order_items WHERE order_id = ?", (order_id,))
            cursor.execute("DELETE FROM orders WHERE order_id = ?", (order_id,))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error deleting order: {e}")
            return False
        finally:
            conn.close()


class OrderHistoryDAOImpl(OrderHistoryDAO):
    """
    Implementation of OrderHistoryDAO using SQLite
    Converted from OrderHistoryDAOImp.java
    """
    
    def __init__(self, db_name: str = 'database/food_delivery.db'):
        self.db = DatabaseConnection(db_name)
    
    def add_order_history(self, order_history: OrderHistory) -> bool:
        """Add a new order history record"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO order_history (order_history_id, user_id, order_id, order_date, total_amount, status)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (order_history.get_order_history_id(), order_history.get_user_id(), 
                 order_history.get_order_id(), order_history.get_order_date(),
                 order_history.get_total_amount(), order_history.get_status())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding order history: {e}")
            return False
        finally:
            conn.close()
    
    def get_order_history(self, order_history_id: int) -> Optional[OrderHistory]:
        """Get order history record by ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM order_history WHERE order_history_id = ?", (order_history_id,))
            row = cursor.fetchone()
            if row:
                return OrderHistory(
                    order_history_id=row['order_history_id'],
                    user_id=row['user_id'],
                    order_id=row['order_id'],
                    order_date=row['order_date'],
                    total_amount=row['total_amount'],
                    status=row['status']
                )
            return None
        finally:
            conn.close()
    
    def get_order_histories_by_user(self, user_id: int) -> List[OrderHistory]:
        """Get all order histories for a user"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM order_history WHERE user_id = ?", (user_id,))
            rows = cursor.fetchall()
            histories = []
            for row in rows:
                histories.append(OrderHistory(
                    order_history_id=row['order_history_id'],
                    user_id=row['user_id'],
                    order_id=row['order_id'],
                    order_date=row['order_date'],
                    total_amount=row['total_amount'],
                    status=row['status']
                ))
            return histories
        finally:
            conn.close()
    
    def update_history(self, order_history: OrderHistory) -> bool:
        """Update order history record"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """UPDATE order_history SET user_id=?, order_id=?, order_date=?, total_amount=?, status=?
                   WHERE order_history_id=?""",
                (order_history.get_user_id(), order_history.get_order_id(), 
                 order_history.get_order_date(), order_history.get_total_amount(),
                 order_history.get_status(), order_history.get_order_history_id())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error updating order history: {e}")
            return False
        finally:
            conn.close()
    
    def delete_order_history(self, order_history_id: int) -> bool:
        """Delete order history record"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM order_history WHERE order_history_id = ?", (order_history_id,))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error deleting order history: {e}")
            return False
        finally:
            conn.close()


class OrderItemDAOImpl(OrderItemDAO):
    """
    Implementation of OrderItemDAO using SQLite
    Converted from OrderItemDAOImp.java
    """
    
    def __init__(self, db_name: str = 'database/food_delivery.db'):
        self.db = DatabaseConnection(db_name)
    
    def add_order_item(self, order_item: OrderItem) -> bool:
        """Add a new order item"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO order_items (order_item_id, order_id, menu_id, quantity, item_total)
                   VALUES (?, ?, ?, ?, ?)""",
                (order_item.get_order_item_id(), order_item.get_order_id(), order_item.get_menu_id(),
                 order_item.get_quantity(), order_item.get_item_total())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding order item: {e}")
            return False
        finally:
            conn.close()
    
    def get_order_item(self, order_item_id: int) -> Optional[OrderItem]:
        """Get order item by ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM order_items WHERE order_item_id = ?", (order_item_id,))
            row = cursor.fetchone()
            if row:
                return OrderItem(
                    order_item_id=row['order_item_id'],
                    order_id=row['order_id'],
                    menu_id=row['menu_id'],
                    quantity=row['quantity'],
                    item_total=row['item_total']
                )
            return None
        finally:
            conn.close()
    
    def get_order_items_by_order(self, order_id: int) -> List[OrderItem]:
        """Get all order items for a specific order"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM order_items WHERE order_id = ?", (order_id,))
            rows = cursor.fetchall()
            items = []
            for row in rows:
                items.append(OrderItem(
                    order_item_id=row['order_item_id'],
                    order_id=row['order_id'],
                    menu_id=row['menu_id'],
                    quantity=row['quantity'],
                    item_total=row['item_total']
                ))
            return items
        finally:
            conn.close()
    
    def update_order_item(self, order_item: OrderItem) -> bool:
        """Update order item"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """UPDATE order_items SET order_id=?, menu_id=?, quantity=?, item_total=?
                   WHERE order_item_id=?""",
                (order_item.get_order_id(), order_item.get_menu_id(), order_item.get_quantity(),
                 order_item.get_item_total(), order_item.get_order_item_id())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error updating order item: {e}")
            return False
        finally:
            conn.close()
    
    def delete_order_item(self, order_item_id: int) -> bool:
        """Delete order item"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM order_items WHERE order_item_id = ?", (order_item_id,))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error deleting order item: {e}")
            return False
        finally:
            conn.close()


class RestaurantDAOImpl(RestaurantDAO):
    """
    Implementation of RestaurantDAO using SQLite
    Converted from RestaurantDAOImp.java
    """
    
    def __init__(self, db_name: str = 'database/food_delivery.db'):
        self.db = DatabaseConnection(db_name)
    
    def add_restaurant(self, restaurant: Restaurant) -> bool:
        """Add a new restaurant"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO restaurants (restaurant_id, name, cuisine_type, delivery_time, address, admin_user_id, rating, is_active, image_path)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (restaurant.get_restaurant_id(), restaurant.get_name(), restaurant.get_cuisine_type(),
                 restaurant.get_delivery_time(), restaurant.get_address(), restaurant.get_admin_user_id(),
                 restaurant.get_rating(), restaurant.is_active(), restaurant.get_image_path())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding restaurant: {e}")
            return False
        finally:
            conn.close()
    
    def get_restaurant(self, restaurant_id: int) -> Optional[Restaurant]:
        """Get restaurant by ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM restaurants WHERE restaurant_id = ?", (restaurant_id,))
            row = cursor.fetchone()
            if row:
                return Restaurant(
                    restaurant_id=row['restaurant_id'],
                    name=row['name'],
                    cuisine_type=row['cuisine_type'],
                    delivery_time=row['delivery_time'],
                    address=row['address'],
                    admin_user_id=row['admin_user_id'],
                    rating=row['rating'],
                    is_active=bool(row['is_active']),
                    image_path=row['image_path']
                )
            return None
        finally:
            conn.close()
    
    def get_all_restaurants(self) -> List[Restaurant]:
        """Get all restaurants"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM restaurants WHERE is_active = 1")
            rows = cursor.fetchall()
            restaurants = []
            for row in rows:
                restaurants.append(Restaurant(
                    restaurant_id=row['restaurant_id'],
                    name=row['name'],
                    cuisine_type=row['cuisine_type'],
                    delivery_time=row['delivery_time'],
                    address=row['address'],
                    admin_user_id=row['admin_user_id'],
                    rating=row['rating'],
                    is_active=bool(row['is_active']),
                    image_path=row['image_path']
                ))
            return restaurants
        finally:
            conn.close()
    
    def update_restaurant(self, restaurant: Restaurant) -> bool:
        """Update restaurant information"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """UPDATE restaurants SET name=?, cuisine_type=?, delivery_time=?, address=?, admin_user_id=?, rating=?, is_active=?, image_path=?
                   WHERE restaurant_id=?""",
                (restaurant.get_name(), restaurant.get_cuisine_type(), restaurant.get_delivery_time(),
                 restaurant.get_address(), restaurant.get_admin_user_id(), restaurant.get_rating(),
                 restaurant.is_active(), restaurant.get_image_path(), restaurant.get_restaurant_id())
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error updating restaurant: {e}")
            return False
        finally:
            conn.close()
    
    def delete_restaurant(self, restaurant_id: int) -> bool:
        """Delete restaurant"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM restaurants WHERE restaurant_id = ?", (restaurant_id,))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error deleting restaurant: {e}")
            return False
        finally:
            conn.close()

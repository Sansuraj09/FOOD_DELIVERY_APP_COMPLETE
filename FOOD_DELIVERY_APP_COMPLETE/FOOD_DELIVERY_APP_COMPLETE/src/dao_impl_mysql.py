"""
MySQL DAO Implementation for Food Delivery Application
Use this instead of dao_impl.py if you're using MySQL database
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime
from typing import List

from user import User
from menu import Menu
from order import Order
from order_item import OrderItem
from restaurant import Restaurant
from order_history import OrderHistory


class MySQLConnection:
    """Helper class for MySQL database connection management"""
    
    def __init__(self, host='localhost', user='root', password='Suraj_jadhav2003', database='fooddeliveryapp', port=3306):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port
    
    def get_connection(self):
        """Get MySQL database connection"""
        try:
            conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )
            return conn
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            return None


class UserDAOMySQL:
    """MySQL implementation of UserDAO"""
    
    def __init__(self, host='localhost', user='root', password='Suraj_jadhav2003', database='fooddeliveryapp'):
        self.db = MySQLConnection(host, user, password, database)
    
    def add_user(self, user: User) -> bool:
        """Add a new user to the database"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO user (UserID, Username, Password, Email, Address, Role)
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                (user.get_user_id(), user.get_user_name(), user.get_password(),
                 user.get_email(), user.get_address(), user.get_role())
            )
            conn.commit()
            return True
        except Error as e:
            print(f"Error adding user: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def get_user_by_email(self, email: str) -> User:
        """Get user by email address"""
        conn = self.db.get_connection()
        if not conn:
            return None
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM user WHERE Email = %s", (email,))
            row = cursor.fetchone()
            
            if row:
                return User(
                    user_id=row['UserID'],
                    user_name=row['Username'],
                    password=row['Password'],
                    email=row['Email'],
                    address=row['Address'],
                    role=row['Role']
                )
            return None
        except Error as e:
            print(f"Error fetching user by email: {e}")
            return None
        finally:
            cursor.close()
            conn.close()
    
    def get_user_by_id(self, user_id: int) -> User:
        """Get user by user ID"""
        conn = self.db.get_connection()
        if not conn:
            return None
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM user WHERE UserID = %s", (user_id,))
            row = cursor.fetchone()
            
            if row:
                return User(
                    user_id=row['UserID'],
                    user_name=row['Username'],
                    password=row['Password'],
                    email=row['Email'],
                    address=row['Address'],
                    role=row['Role']
                )
            return None
        except Error as e:
            print(f"Error fetching user by ID: {e}")
            return None
        finally:
            cursor.close()
            conn.close()
    
    def get_user_by_username(self, username: str) -> User:
        """Get user by username"""
        conn = self.db.get_connection()
        if not conn:
            return None
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM user WHERE Username = %s", (username,))
            row = cursor.fetchone()
            
            if row:
                return User(
                    user_id=row['UserID'],
                    user_name=row['Username'],
                    password=row['Password'],
                    email=row['Email'],
                    address=row['Address'],
                    role=row['Role']
                )
            return None
        except Error as e:
            print(f"Error fetching user by username: {e}")
            return None
        finally:
            cursor.close()
            conn.close()
    
    def get_all_users(self) -> List[User]:
        """Get all users"""
        conn = self.db.get_connection()
        if not conn:
            return []
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM user")
            rows = cursor.fetchall()
            
            users = []
            for row in rows:
                users.append(User(
                    user_id=row['UserID'],
                    user_name=row['Username'],
                    password=row['Password'],
                    email=row['Email'],
                    address=row['Address'],
                    role=row['Role']
                ))
            return users
        except Error as e:
            print(f"Error fetching all users: {e}")
            return []
        finally:
            cursor.close()
            conn.close()
    
    def update_user(self, user: User) -> bool:
        """Update user information"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                """UPDATE user SET Username=%s, Password=%s, Email=%s, Address=%s, Role=%s
                   WHERE UserID=%s""",
                (user.get_user_name(), user.get_password(), user.get_email(),
                 user.get_address(), user.get_role(), user.get_user_id())
            )
            conn.commit()
            return True
        except Error as e:
            print(f"Error updating user: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def delete_user(self, user_id: int) -> bool:
        """Delete user by ID"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM user WHERE UserID = %s", (user_id,))
            conn.commit()
            return True
        except Error as e:
            print(f"Error deleting user: {e}")
            return False
        finally:
            cursor.close()
            conn.close()


class MenuDAOMySQL:
    """MySQL implementation of MenuDAO"""
    
    def __init__(self, host='localhost', user='root', password='Suraj_jadhav2003', database='fooddeliveryapp'):
        self.db = MySQLConnection(host, user, password, database)
    
    def add_menu(self, menu: Menu) -> bool:
        """Add a new menu item"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO menu (RestaurantID, ItemName, Description, Price, IsAvailable)
                   VALUES (%s, %s, %s, %s, %s)""",
                (menu.get_restaurant_id(), menu.get_item_name(), menu.get_description(),
                 menu.get_price(), menu.is_available())
            )
            conn.commit()
            return True
        except Error as e:
            print(f"Error adding menu: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def get_menu(self, menu_id: int) -> Menu:
        """Get menu item by ID"""
        conn = self.db.get_connection()
        if not conn:
            return None
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM menu WHERE MenuID = %s", (menu_id,))
            row = cursor.fetchone()
            
            if row:
                return Menu(
                    menu_id=row['MenuID'],
                    restaurant_id=row['RestaurantID'],
                    item_name=row['ItemName'],
                    description=row['Description'],
                    price=row['Price'],
                    is_available=bool(row['IsAvailable'])
                )
            return None
        except Error as e:
            print(f"Error fetching menu: {e}")
            return None
        finally:
            cursor.close()
            conn.close()
    
    def get_all_menu_by_restaurant(self, restaurant_id: int) -> List[Menu]:
        """Get all menu items for a restaurant"""
        conn = self.db.get_connection()
        if not conn:
            return []
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM menu WHERE RestaurantID = %s", (restaurant_id,))
            rows = cursor.fetchall()
            
            menus = []
            for row in rows:
                menus.append(Menu(
                    menu_id=row['MenuID'],
                    restaurant_id=row['RestaurantID'],
                    item_name=row['ItemName'],
                    description=row['Description'],
                    price=row['Price'],
                    is_available=bool(row['IsAvailable'])
                ))
            return menus
        except Error as e:
            print(f"Error fetching menu items: {e}")
            return []
        finally:
            cursor.close()
            conn.close()
    
    def update_menu(self, menu: Menu) -> bool:
        """Update menu item"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                """UPDATE menu SET RestaurantID=%s, ItemName=%s, Description=%s, Price=%s, IsAvailable=%s
                   WHERE MenuID=%s""",
                (menu.get_restaurant_id(), menu.get_item_name(), menu.get_description(),
                 menu.get_price(), menu.is_available(), menu.get_menu_id())
            )
            conn.commit()
            return True
        except Error as e:
            print(f"Error updating menu: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def delete_menu(self, menu_id: int) -> bool:
        """Delete menu item"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM menu WHERE MenuID = %s", (menu_id,))
            conn.commit()
            return True
        except Error as e:
            print(f"Error deleting menu: {e}")
            return False
        finally:
            cursor.close()
            conn.close()


class OrderDAOMySQL:
    """MySQL implementation of OrderDAO"""
    
    def __init__(self, host='localhost', user='root', password='Suraj_jadhav2003', database='fooddeliveryapp'):
        self.db = MySQLConnection(host, user, password, database)
    
    def add_order(self, order: Order) -> int:
        """Add a new order and return order ID"""
        conn = self.db.get_connection()
        if not conn:
            return None
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO ordertable (UserID, RestaurantID, OrderDate, TotalAmount, Status, PaymentMethod)
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                (order.get_user_id(), order.get_restaurant_id(), order.get_order_date(),
                 order.get_total_amount(), order.get_status(), order.get_payment_method())
            )
            conn.commit()
            return cursor.lastrowid
        except Error as e:
            print(f"Error adding order: {e}")
            return None
        finally:
            cursor.close()
            conn.close()
    
    def add_order_items(self, order_id: int, items: List[OrderItem]) -> bool:
        """Add order items to an order"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            for item in items:
                cursor.execute(
                    """INSERT INTO orderitem (OrderID, MenuID, Quantity, ItemTotal)
                       VALUES (%s, %s, %s, %s)""",
                    (order_id, item.get_menu_id(), item.get_quantity(), item.get_item_total())
                )
            conn.commit()
            return True
        except Error as e:
            print(f"Error adding order items: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def get_order(self, order_id: int) -> Order:
        """Get order by ID"""
        conn = self.db.get_connection()
        if not conn:
            return None
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM ordertable WHERE OrderID = %s", (order_id,))
            row = cursor.fetchone()
            
            if row:
                return Order(
                    order_id=row['OrderID'],
                    user_id=row['UserID'],
                    restaurant_id=row['RestaurantID'],
                    order_date=row['OrderDate'],
                    total_amount=row['TotalAmount'],
                    status=row['Status'],
                    payment_method=row['PaymentMethod']
                )
            return None
        except Error as e:
            print(f"Error fetching order: {e}")
            return None
        finally:
            cursor.close()
            conn.close()
    
    def get_all_orders_by_user(self, user_id: int) -> List[Order]:
        """Get all orders for a specific user"""
        conn = self.db.get_connection()
        if not conn:
            return []
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM ordertable WHERE UserID = %s ORDER BY OrderDate DESC",
                (user_id,)
            )
            rows = cursor.fetchall()
            
            orders = []
            for row in rows:
                orders.append(Order(
                    order_id=row['OrderID'],
                    user_id=row['UserID'],
                    restaurant_id=row['RestaurantID'],
                    order_date=row['OrderDate'],
                    total_amount=row['TotalAmount'],
                    status=row['Status'],
                    payment_method=row['PaymentMethod']
                ))
            return orders
        except Error as e:
            print(f"Error fetching orders: {e}")
            return []
        finally:
            cursor.close()
            conn.close()
    
    def get_all_orders(self) -> List[Order]:
        """Get all orders"""
        conn = self.db.get_connection()
        if not conn:
            return []
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM ordertable")
            rows = cursor.fetchall()
            
            orders = []
            for row in rows:
                orders.append(Order(
                    order_id=row['OrderID'],
                    user_id=row['UserID'],
                    restaurant_id=row['RestaurantID'],
                    order_date=row['OrderDate'],
                    total_amount=row['TotalAmount'],
                    status=row['Status'],
                    payment_method=row['PaymentMethod']
                ))
            return orders
        except Error as e:
            print(f"Error fetching all orders: {e}")
            return []
        finally:
            cursor.close()
            conn.close()
    
    def update_order(self, order: Order) -> bool:
        """Update order"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                """UPDATE ordertable SET UserID=%s, RestaurantID=%s, OrderDate=%s, TotalAmount=%s, Status=%s, PaymentMethod=%s
                   WHERE OrderID=%s""",
                (order.get_user_id(), order.get_restaurant_id(), order.get_order_date(),
                 order.get_total_amount(), order.get_status(), order.get_payment_method(), order.get_order_id())
            )
            conn.commit()
            return True
        except Error as e:
            print(f"Error updating order: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def delete_order(self, order_id: int) -> bool:
        """Delete order"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM orderitem WHERE OrderID = %s", (order_id,))
            cursor.execute("DELETE FROM ordertable WHERE OrderID = %s", (order_id,))
            conn.commit()
            return True
        except Error as e:
            print(f"Error deleting order: {e}")
            return False
        finally:
            cursor.close()
            conn.close()


class RestaurantDAOMySQL:
    """MySQL implementation of RestaurantDAO"""
    
    def __init__(self, host='localhost', user='root', password='Suraj_jadhav2003', database='fooddeliveryapp'):
        self.db = MySQLConnection(host, user, password, database)
    
    def add_restaurant(self, restaurant: Restaurant) -> int:
        """Add a new restaurant"""
        conn = self.db.get_connection()
        if not conn:
            return None
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO restaurant (Name, CuisineType, DeliveryTime, Address, AdminUserID, Rating, IsActive, ImagePath)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
                (restaurant.get_name(), restaurant.get_cuisine_type(), restaurant.get_delivery_time(),
                 restaurant.get_address(), restaurant.get_admin_user_id(), restaurant.get_rating(),
                 restaurant.is_active(), restaurant.get_image_path())
            )
            conn.commit()
            return cursor.lastrowid
        except Error as e:
            print(f"Error adding restaurant: {e}")
            return None
        finally:
            cursor.close()
            conn.close()
    
    def get_restaurant(self, restaurant_id: int) -> Restaurant:
        """Get restaurant by ID"""
        conn = self.db.get_connection()
        if not conn:
            return None
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM restaurant WHERE RestaurantID = %s", (restaurant_id,))
            row = cursor.fetchone()
            
            if row:
                return Restaurant(
                    restaurant_id=row['RestaurantID'],
                    name=row['Name'],
                    cuisine_type=row['CuisineType'],
                    delivery_time=row['DeliveryTime'],
                    address=row['Address'],
                    admin_user_id=row['AdminUserID'],
                    rating=row['Rating'],
                    is_active=bool(row['IsActive']),
                    image_path=row['ImagePath']
                )
            return None
        except Error as e:
            print(f"Error fetching restaurant: {e}")
            return None
        finally:
            cursor.close()
            conn.close()
    
    def get_all_restaurants(self) -> List[Restaurant]:
        """Get all restaurants"""
        conn = self.db.get_connection()
        if not conn:
            return []
        
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM restaurant WHERE IsActive = 1")
            rows = cursor.fetchall()
            
            restaurants = []
            for row in rows:
                restaurants.append(Restaurant(
                    restaurant_id=row['RestaurantID'],
                    name=row['Name'],
                    cuisine_type=row['CuisineType'],
                    delivery_time=row['DeliveryTime'],
                    address=row['Address'],
                    admin_user_id=row['AdminUserID'],
                    rating=row['Rating'],
                    is_active=bool(row['IsActive']),
                    image_path=row['ImagePath']
                ))
            return restaurants
        except Error as e:
            print(f"Error fetching restaurants: {e}")
            return []
        finally:
            cursor.close()
            conn.close()
    
    def update_restaurant(self, restaurant: Restaurant) -> bool:
        """Update restaurant"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                """UPDATE restaurant SET Name=%s, CuisineType=%s, DeliveryTime=%s, Address=%s, AdminUserID=%s, Rating=%s, IsActive=%s, ImagePath=%s
                   WHERE RestaurantID=%s""",
                (restaurant.get_name(), restaurant.get_cuisine_type(), restaurant.get_delivery_time(),
                 restaurant.get_address(), restaurant.get_admin_user_id(), restaurant.get_rating(),
                 restaurant.is_active(), restaurant.get_image_path(), restaurant.get_restaurant_id())
            )
            conn.commit()
            return True
        except Error as e:
            print(f"Error updating restaurant: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
    
    def delete_restaurant(self, restaurant_id: int) -> bool:
        """Delete restaurant"""
        conn = self.db.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM restaurant WHERE RestaurantID = %s", (restaurant_id,))
            conn.commit()
            return True
        except Error as e:
            print(f"Error deleting restaurant: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

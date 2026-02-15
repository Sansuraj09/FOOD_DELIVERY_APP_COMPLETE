"""
Data Access Object (DAO) classes for database operations
These are abstract base classes that define the interface for data access
"""

from abc import ABC, abstractmethod

class UserDAO(ABC):
    """Abstract base class for User data access"""
    
    @abstractmethod
    def add_user(self, user):
        """Add a new user to the database"""
        pass
    
    @abstractmethod
    def get_user_by_email(self, email):
        """Get user by email address"""
        pass
    
    @abstractmethod
    def get_user_by_id(self, user_id):
        """Get user by user ID"""
        pass
    
    @abstractmethod
    def update_user(self, user):
        """Update user information"""
        pass
    
    @abstractmethod
    def delete_user(self, user_id):
        """Delete user by ID"""
        pass


class MenuDAO(ABC):
    """Abstract base class for Menu data access"""
    
    @abstractmethod
    def add_menu(self, menu):
        """Add a new menu item"""
        pass
    
    @abstractmethod
    def get_menu(self, menu_id):
        """Get menu item by ID"""
        pass
    
    @abstractmethod
    def get_all_menu_by_restaurant(self, restaurant_id):
        """Get all menu items for a restaurant"""
        pass
    
    @abstractmethod
    def update_menu(self, menu):
        """Update menu item"""
        pass
    
    @abstractmethod
    def delete_menu(self, menu_id):
        """Delete menu item"""
        pass


class OrderDAO(ABC):
    """Abstract base class for Order data access"""
    
    @abstractmethod
    def add_order(self, order):
        """Add a new order and return order ID"""
        pass
    
    @abstractmethod
    def add_order_items(self, order_id, order_items):
        """Add order items to an order"""
        pass
    
    @abstractmethod
    def get_order(self, order_id):
        """Get order by ID"""
        pass
    
    @abstractmethod
    def get_all_orders_by_user(self, user_id):
        """Get all orders for a specific user"""
        pass
    
    @abstractmethod
    def update_order(self, order):
        """Update order information"""
        pass
    
    @abstractmethod
    def delete_order(self, order_id):
        """Delete order"""
        pass


class RestaurantDAO(ABC):
    """Abstract base class for Restaurant data access"""
    
    @abstractmethod
    def add_restaurant(self, restaurant):
        """Add a new restaurant"""
        pass
    
    @abstractmethod
    def get_restaurant(self, restaurant_id):
        """Get restaurant by ID"""
        pass
    
    @abstractmethod
    def get_all_restaurants(self):
        """Get all restaurants"""
        pass
    
    @abstractmethod
    def update_restaurant(self, restaurant):
        """Update restaurant information"""
        pass
    
    @abstractmethod
    def delete_restaurant(self, restaurant_id):
        """Delete restaurant"""
        pass

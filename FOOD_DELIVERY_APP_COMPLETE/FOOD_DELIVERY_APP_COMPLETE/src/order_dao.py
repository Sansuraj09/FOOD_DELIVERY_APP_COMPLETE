from abc import ABC, abstractmethod
from typing import List
from order import Order
from order_item import OrderItem


class OrderDAO(ABC):
    """Abstract interface for Order data access operations"""
    
    @abstractmethod
    def add_order(self, order: Order) -> int:
        """
        Add a new order to the database and return the generated order ID
        
        Args:
            order (Order): Order object to add
            
        Returns:
            int: Generated order ID
        """
        pass
    
    @abstractmethod
    def add_order_items(self, order_id: int, items: List[OrderItem]) -> None:
        """
        Add order items to an existing order
        
        Args:
            order_id (int): ID of the order
            items (List[OrderItem]): List of OrderItem objects to add
        """
        pass
    
    @abstractmethod
    def get_order(self, order_id: int) -> Order:
        """
        Retrieve an order by its ID
        
        Args:
            order_id (int): ID of the order
            
        Returns:
            Order: Order object if found, None otherwise
        """
        pass
    
    @abstractmethod
    def update_order(self, order: Order) -> None:
        """
        Update an existing order
        
        Args:
            order (Order): Order object with updated data
        """
        pass
    
    @abstractmethod
    def delete_order(self, order_id: int) -> None:
        """
        Delete an order by its ID
        
        Args:
            order_id (int): ID of the order to delete
        """
        pass
    
    @abstractmethod
    def get_all_orders_by_user(self, user_id: int) -> List[Order]:
        """
        Retrieve all orders for a specific user
        
        Args:
            user_id (int): ID of the user
            
        Returns:
            List[Order]: List of Order objects for the user
        """
        pass
    
    @abstractmethod
    def get_all_orders(self) -> List[Order]:
        """
        Retrieve all orders from the database
        
        Returns:
            List[Order]: List of all Order objects
        """
        pass

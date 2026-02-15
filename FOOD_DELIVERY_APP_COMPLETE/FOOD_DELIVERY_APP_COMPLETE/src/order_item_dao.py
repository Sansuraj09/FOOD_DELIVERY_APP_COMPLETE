from abc import ABC, abstractmethod
from typing import List
from order_item import OrderItem


class OrderItemDAO(ABC):
    """Abstract interface for Order Item data access operations"""
    
    @abstractmethod
    def add_order_item(self, order_item: OrderItem) -> None:
        """
        Add a new order item to the database
        
        Args:
            order_item (OrderItem): OrderItem object to add
        """
        pass
    
    @abstractmethod
    def get_order_item(self, order_item_id: int) -> OrderItem:
        """
        Retrieve an order item by its ID
        
        Args:
            order_item_id (int): ID of the order item
            
        Returns:
            OrderItem: OrderItem object if found, None otherwise
        """
        pass
    
    @abstractmethod
    def update_order_item(self, order_item: OrderItem) -> None:
        """
        Update an existing order item
        
        Args:
            order_item (OrderItem): OrderItem object with updated data
        """
        pass
    
    @abstractmethod
    def delete_order_item(self, order_item_id: int) -> None:
        """
        Delete an order item by its ID
        
        Args:
            order_item_id (int): ID of the order item to delete
        """
        pass
    
    @abstractmethod
    def get_order_items_by_order(self, order_id: int) -> List[OrderItem]:
        """
        Retrieve all order items for a specific order
        
        Args:
            order_id (int): ID of the order
            
        Returns:
            List[OrderItem]: List of OrderItem objects for the order
        """
        pass

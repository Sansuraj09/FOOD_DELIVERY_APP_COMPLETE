from abc import ABC, abstractmethod
from typing import List
from order_history import OrderHistory


class OrderHistoryDAO(ABC):
    """Abstract interface for Order History data access operations"""
    
    @abstractmethod
    def add_order_history(self, order_history: OrderHistory) -> None:
        """
        Add a new order history record to the database
        
        Args:
            order_history (OrderHistory): OrderHistory object to add
        """
        pass
    
    @abstractmethod
    def get_order_history(self, order_history_id: int) -> OrderHistory:
        """
        Retrieve an order history record by its ID
        
        Args:
            order_history_id (int): ID of the order history record
            
        Returns:
            OrderHistory: OrderHistory object if found, None otherwise
        """
        pass
    
    @abstractmethod
    def update_history(self, order_history: OrderHistory) -> None:
        """
        Update an existing order history record
        
        Args:
            order_history (OrderHistory): OrderHistory object with updated data
        """
        pass
    
    @abstractmethod
    def delete_order_history(self, order_history_id: int) -> None:
        """
        Delete an order history record by its ID
        
        Args:
            order_history_id (int): ID of the order history record to delete
        """
        pass
    
    @abstractmethod
    def get_order_histories_by_user(self, user_id: int) -> List[OrderHistory]:
        """
        Retrieve all order history records for a specific user
        
        Args:
            user_id (int): ID of the user
            
        Returns:
            List[OrderHistory]: List of OrderHistory objects for the user
        """
        pass

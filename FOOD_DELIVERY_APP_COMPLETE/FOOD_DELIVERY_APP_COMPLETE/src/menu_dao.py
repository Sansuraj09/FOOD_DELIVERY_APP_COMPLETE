from abc import ABC, abstractmethod
from typing import List
from menu import Menu


class MenuDAO(ABC):
    """Abstract interface for Menu data access operations"""
    
    @abstractmethod
    def add_menu(self, menu: Menu) -> None:
        """
        Add a new menu item to the database
        
        Args:
            menu (Menu): Menu object to add
        """
        pass
    
    @abstractmethod
    def get_menu(self, menu_id: int) -> Menu:
        """
        Retrieve a menu item by its ID
        
        Args:
            menu_id (int): ID of the menu item
            
        Returns:
            Menu: Menu object if found, None otherwise
        """
        pass
    
    @abstractmethod
    def update_menu(self, menu: Menu) -> None:
        """
        Update an existing menu item
        
        Args:
            menu (Menu): Menu object with updated data
        """
        pass
    
    @abstractmethod
    def delete_menu(self, menu_id: int) -> None:
        """
        Delete a menu item by its ID
        
        Args:
            menu_id (int): ID of the menu item to delete
        """
        pass
    
    @abstractmethod
    def get_all_menu_by_restaurant(self, restaurant_id: int) -> List[Menu]:
        """
        Retrieve all menu items for a specific restaurant
        
        Args:
            restaurant_id (int): ID of the restaurant
            
        Returns:
            List[Menu]: List of Menu objects for the restaurant
        """
        pass

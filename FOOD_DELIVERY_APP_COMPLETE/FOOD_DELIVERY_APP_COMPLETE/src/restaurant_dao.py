from abc import ABC, abstractmethod
from typing import List
from restaurant import Restaurant


class RestaurantDAO(ABC):
    """Abstract interface for Restaurant data access operations"""
    
    @abstractmethod
    def add_restaurant(self, restaurant: Restaurant) -> None:
        """
        Add a new restaurant to the database
        
        Args:
            restaurant (Restaurant): Restaurant object to add
        """
        pass
    
    @abstractmethod
    def get_restaurant(self, restaurant_id: int) -> Restaurant:
        """
        Retrieve a restaurant by its ID
        
        Args:
            restaurant_id (int): ID of the restaurant
            
        Returns:
            Restaurant: Restaurant object if found, None otherwise
        """
        pass
    
    @abstractmethod
    def update_restaurant(self, restaurant: Restaurant) -> None:
        """
        Update an existing restaurant
        
        Args:
            restaurant (Restaurant): Restaurant object with updated data
        """
        pass
    
    @abstractmethod
    def delete_restaurant(self, restaurant_id: int) -> None:
        """
        Delete a restaurant by its ID
        
        Args:
            restaurant_id (int): ID of the restaurant to delete
        """
        pass
    
    @abstractmethod
    def get_all_restaurants(self) -> List[Restaurant]:
        """
        Retrieve all restaurants from the database
        
        Returns:
            List[Restaurant]: List of all Restaurant objects
        """
        pass

from abc import ABC, abstractmethod
from typing import List
from user import User


class UserDAO(ABC):
    """Abstract interface for User data access operations"""
    
    @abstractmethod
    def add_user(self, user: User) -> None:
        """
        Add a new user to the database
        
        Args:
            user (User): User object to add
        """
        pass
    
    @abstractmethod
    def get_user(self, user_id: int) -> User:
        """
        Retrieve a user by their ID
        
        Args:
            user_id (int): ID of the user
            
        Returns:
            User: User object if found, None otherwise
        """
        pass
    
    @abstractmethod
    def update_user(self, user: User) -> None:
        """
        Update an existing user
        
        Args:
            user (User): User object with updated data
        """
        pass
    
    @abstractmethod
    def delete_user(self, user_id: int) -> None:
        """
        Delete a user by their ID
        
        Args:
            user_id (int): ID of the user to delete
        """
        pass
    
    @abstractmethod
    def get_all_users(self) -> List[User]:
        """
        Retrieve all users from the database
        
        Returns:
            List[User]: List of all User objects
        """
        pass
    
    @abstractmethod
    def get_user_by_username(self, username: str) -> User:
        """
        Retrieve a user by their username
        
        Args:
            username (str): Username to search for
            
        Returns:
            User: User object if found, None otherwise
        """
        pass
    
    @abstractmethod
    def get_user_by_email(self, email: str) -> User:
        """
        Retrieve a user by their email address
        
        Args:
            email (str): Email address to search for
            
        Returns:
            User: User object if found, None otherwise
        """
        pass

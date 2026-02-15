import random
import time


class UserIDGenerator:
    """Utility class for generating unique user IDs"""
    
    @staticmethod
    def generate_user_id():
        """
        Generate a unique user ID
        
        Combines current timestamp (in milliseconds) with a random 3-digit number.
        Takes digits 5-13 from the combined string to create a 9-digit ID.
        This implementation matches the Java version.
        
        Returns:
            int: A unique user ID (9 digits)
            
        Example:
            >>> user_id = UserIDGenerator.generate_user_id()
            >>> 100000000 <= user_id <= 999999999
            True
        """
        try:
            # Get current time in milliseconds
            timestamp = int(time.time() * 1000)
            
            # Generate random 3-digit number (100-999)
            random_num = random.randint(100, 999)
            
            # Combine timestamp and random number as string
            id_str = str(timestamp) + str(random_num)
            
            # Extract 9 digits from position 4 to 13 (substring(4, 13) in Java)
            id_str = id_str[4:13]
            
            # Convert to integer
            return int(id_str)
        
        except Exception as e:
            print(f"Error generating user ID: {e}")
            return None
    
    @staticmethod
    def generate_order_id():
        """
        Generate a unique order ID
        
        Similar to generate_user_id(), combines timestamp and random number.
        
        Returns:
            int: A unique order ID (9 digits)
            
        Example:
            >>> order_id = UserIDGenerator.generate_order_id()
            >>> 100000000 <= order_id <= 999999999
            True
        """
        try:
            # Get current time in milliseconds
            timestamp = int(time.time() * 1000)
            
            # Generate random 3-digit number (100-999)
            random_num = random.randint(100, 999)
            
            # Combine timestamp and random number as string
            id_str = str(timestamp) + str(random_num)
            
            # Extract 9 digits from position 4 to 13
            id_str = id_str[4:13]
            
            # Convert to integer
            return int(id_str)
        
        except Exception as e:
            print(f"Error generating order ID: {e}")
            return None

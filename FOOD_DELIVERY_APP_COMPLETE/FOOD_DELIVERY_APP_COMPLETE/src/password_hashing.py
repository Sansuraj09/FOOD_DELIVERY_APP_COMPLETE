import hashlib


class PasswordHashing:
    """Utility class for password hashing"""
    
    @staticmethod
    def hash_password(password):
        """
        Hash a password using SHA-256
        
        Converts the password to a SHA-256 hash and returns it as a hexadecimal string.
        This implementation matches the Java version.
        
        Args:
            password (str): Plain text password to hash
            
        Returns:
            str: SHA-256 hashed password as hexadecimal string
            
        Example:
            >>> hashed = PasswordHashing.hash_password("mypassword")
            >>> len(hashed)
            64
        """
        try:
            # Create SHA-256 hash object
            sha256_hash = hashlib.sha256()
            
            # Update hash with password bytes
            sha256_hash.update(password.encode('utf-8'))
            
            # Get the hexadecimal digest
            return sha256_hash.hexdigest()
        
        except Exception as e:
            print(f"Error hashing password: {e}")
            return None
    
    @staticmethod
    def verify_password(plain_password, hashed_password):
        """
        Verify a plain text password against a hashed password
        
        Args:
            plain_password (str): Plain text password to verify
            hashed_password (str): Previously hashed password
            
        Returns:
            bool: True if password matches the hash, False otherwise
            
        Example:
            >>> hashed = PasswordHashing.hash_password("mypassword")
            >>> PasswordHashing.verify_password("mypassword", hashed)
            True
            >>> PasswordHashing.verify_password("wrongpassword", hashed)
            False
        """
        if not hashed_password:
            return False
        
        try:
            # Hash the provided password and compare with stored hash
            new_hash = PasswordHashing.hash_password(plain_password)
            return new_hash == hashed_password
        except Exception:
            return False

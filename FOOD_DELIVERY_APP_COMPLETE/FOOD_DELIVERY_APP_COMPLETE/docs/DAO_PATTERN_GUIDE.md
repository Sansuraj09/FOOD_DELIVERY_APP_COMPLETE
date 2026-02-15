# DAO Pattern - Java to Python Conversion

## Overview

The DAO (Data Access Object) pattern is a structural pattern that abstracts and encapsulates all access to the data source. This document explains the conversion of Java DAO interfaces to Python abstract base classes.

## What is DAO Pattern?

The DAO pattern provides an abstract interface to some type of database or other persistence mechanism. By mapping application calls to the persistence layer, DAO provides data query/update operations without exposing the underlying database implementation details.

### Benefits
- **Separation of Concerns**: Business logic is separated from data access logic
- **Reusability**: DAO interfaces can be reused across the application
- **Testability**: Easy to mock DAO objects for unit testing
- **Flexibility**: Can switch database implementations without changing business logic

## Java to Python Conversion

### Java Interface Example
```java
public interface UserDAO {
    void addUser(User user);
    User getUser(int userId);
    List<User> getAllUsers();
}
```

### Python ABC Equivalent
```python
from abc import ABC, abstractmethod
from typing import List

class UserDAO(ABC):
    @abstractmethod
    def add_user(self, user: User) -> None:
        pass
    
    @abstractmethod
    def get_user(self, user_id: int) -> User:
        pass
    
    @abstractmethod
    def get_all_users(self) -> List[User]:
        pass
```

## DAO Interfaces Converted

### 1. **MenuDAO** (`menu_dao.py`)
Manages menu item data operations

**Methods:**
- `add_menu(menu)` - Add new menu item
- `get_menu(menu_id)` - Retrieve menu by ID
- `update_menu(menu)` - Update menu item
- `delete_menu(menu_id)` - Delete menu item
- `get_all_menu_by_restaurant(restaurant_id)` - Get all items for a restaurant

### 2. **OrderDAO** (`order_dao.py`)
Manages order data operations

**Methods:**
- `add_order(order)` - Add new order (returns generated ID)
- `add_order_items(order_id, items)` - Add items to order
- `get_order(order_id)` - Retrieve order by ID
- `update_order(order)` - Update order
- `delete_order(order_id)` - Delete order
- `get_all_orders_by_user(user_id)` - Get user's orders
- `get_all_orders()` - Get all orders

### 3. **OrderHistoryDAO** (`order_history_dao.py`)
Manages order history records

**Methods:**
- `add_order_history(order_history)` - Add history record
- `get_order_history(order_history_id)` - Retrieve history record
- `update_history(order_history)` - Update history
- `delete_order_history(order_history_id)` - Delete history
- `get_order_histories_by_user(user_id)` - Get user's history

### 4. **OrderItemDAO** (`order_item_dao.py`)
Manages order item data operations

**Methods:**
- `add_order_item(order_item)` - Add order item
- `get_order_item(order_item_id)` - Retrieve order item
- `update_order_item(order_item)` - Update order item
- `delete_order_item(order_item_id)` - Delete order item
- `get_order_items_by_order(order_id)` - Get items for an order

### 5. **RestaurantDAO** (`restaurant_dao.py`)
Manages restaurant data operations

**Methods:**
- `add_restaurant(restaurant)` - Add new restaurant
- `get_restaurant(restaurant_id)` - Retrieve restaurant
- `update_restaurant(restaurant)` - Update restaurant
- `delete_restaurant(restaurant_id)` - Delete restaurant
- `get_all_restaurants()` - Get all restaurants

### 6. **UserDAO** (`user_dao.py`)
Manages user data operations

**Methods:**
- `add_user(user)` - Add new user
- `get_user(user_id)` - Retrieve user by ID
- `update_user(user)` - Update user
- `delete_user(user_id)` - Delete user
- `get_all_users()` - Get all users
- `get_user_by_username(username)` - Retrieve by username
- `get_user_by_email(email)` - Retrieve by email

## Implementation Example

### Python DAO Implementation

```python
import sqlite3
from menu_dao import MenuDAO
from menu import Menu

class MenuDAOImpl(MenuDAO):
    """Concrete implementation of MenuDAO using SQLite"""
    
    def __init__(self, db_name='food_delivery.db'):
        self.db_name = db_name
    
    def add_menu(self, menu: Menu) -> None:
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO menu (menu_id, restaurant_id, item_name, description, price, is_available)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (menu.get_menu_id(), menu.get_restaurant_id(), menu.get_item_name(),
                 menu.get_description(), menu.get_price(), menu.is_available())
            )
            conn.commit()
        finally:
            conn.close()
    
    def get_menu(self, menu_id: int) -> Menu:
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM menu WHERE menu_id = ?", (menu_id,))
            row = cursor.fetchone()
            if row:
                # Convert database row to Menu object
                return Menu(row[0], row[1], row[2], row[3], row[4], bool(row[5]))
            return None
        finally:
            conn.close()
    
    def get_all_menu_by_restaurant(self, restaurant_id: int) -> List[Menu]:
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM menu WHERE restaurant_id = ?", (restaurant_id,))
            rows = cursor.fetchall()
            menus = []
            for row in rows:
                menus.append(Menu(row[0], row[1], row[2], row[3], row[4], bool(row[5])))
            return menus
        finally:
            conn.close()
```

## Python Type Hints

The converted DAO interfaces use Python type hints for better code clarity:

```python
from typing import List

@abstractmethod
def add_menu(self, menu: Menu) -> None:
    """menu is a Menu object, returns None"""
    pass

@abstractmethod
def get_all_menu_by_restaurant(self, restaurant_id: int) -> List[Menu]:
    """restaurant_id is an int, returns a List of Menu objects"""
    pass
```

## Naming Convention Changes

| Java | Python |
|------|--------|
| `addMenu()` | `add_menu()` |
| `getMenu()` | `get_menu()` |
| `getAllMenuByRestaurant()` | `get_all_menu_by_restaurant()` |
| `deleteMenu()` | `delete_menu()` |
| `updateMenu()` | `update_menu()` |

## Usage in Application

### Dependency Injection Pattern

```python
class MenuService:
    def __init__(self, menu_dao: MenuDAO):
        self.menu_dao = menu_dao
    
    def get_restaurant_menu(self, restaurant_id: int):
        return self.menu_dao.get_all_menu_by_restaurant(restaurant_id)

# In your application setup
menu_dao_impl = MenuDAOImpl()
menu_service = MenuService(menu_dao_impl)
```

### Switching Implementations

You can easily switch database implementations:

```python
# Switch from SQLite to PostgreSQL
class MenuDAOPostgres(MenuDAO):
    def __init__(self, connection_string):
        self.connection_string = connection_string
    
    # Implement abstract methods with PostgreSQL

# In application setup
if use_postgres:
    menu_dao = MenuDAOPostgres(postgres_conn)
else:
    menu_dao = MenuDAOImpl()  # SQLite

service = MenuService(menu_dao)
```

## Best Practices

1. **Separate Interface from Implementation**
   - Keep abstract DAO interfaces in separate files
   - Implement concrete classes in separate files (e.g., `menu_dao_impl.py`)

2. **Use Type Hints**
   - Always include type hints for parameters and return types
   - Makes code more readable and enables IDE autocomplete

3. **Consistent Naming**
   - Follow Python naming conventions (snake_case)
   - Method names should clearly indicate what they do

4. **Error Handling**
   - Handle database exceptions gracefully
   - Return None for not-found cases instead of raising exceptions

5. **Documentation**
   - Include docstrings for all abstract methods
   - Document parameters and return values

## Complete File List

```
dao_interfaces/
├── menu_dao.py              # MenuDAO abstract interface
├── order_dao.py             # OrderDAO abstract interface
├── order_history_dao.py     # OrderHistoryDAO abstract interface
├── order_item_dao.py        # OrderItemDAO abstract interface
├── restaurant_dao.py        # RestaurantDAO abstract interface
└── user_dao.py              # UserDAO abstract interface

dao_implementations/
└── dao_impl.py              # All concrete implementations
```

## Integration with Flask Application

The DAO interfaces are used in Flask route handlers:

```python
from flask import Blueprint
from menu_dao import MenuDAO
from dao_impl import MenuDAOImpl

menu_bp = Blueprint('menu', __name__)
menu_dao = MenuDAOImpl()

@menu_bp.route('/menu')
def view_menu():
    restaurant_id = request.args.get('restaurantId')
    menu_list = menu_dao.get_all_menu_by_restaurant(int(restaurant_id))
    return render_template('menu.html', menu_list=menu_list)
```

## Testing with Mock DAOs

```python
from unittest.mock import Mock
from menu_dao import MenuDAO

# Create a mock DAO for testing
mock_menu_dao = Mock(spec=MenuDAO)
mock_menu_dao.get_menu.return_value = Menu(1, 1, "Pizza", "Cheesy pizza", 10.99, True)

# Use in tests
menu_service = MenuService(mock_menu_dao)
result = menu_service.get_menu(1)
assert result.get_item_name() == "Pizza"
```

## Conclusion

The DAO pattern in Python provides the same benefits as in Java:
- Clear separation between business and persistence logic
- Easier testing and maintenance
- Flexibility to change database implementations
- Consistent interface across the application

By using abstract base classes (ABC) and type hints, Python DAOs are just as structured and maintainable as their Java counterparts.

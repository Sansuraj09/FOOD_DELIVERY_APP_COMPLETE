class Menu:
    def __init__(self, menu_id=None, restaurant_id=None, item_name=None, description=None, price=None, is_available=None):
        self.menu_id = menu_id
        self.restaurant_id = restaurant_id
        self.item_name = item_name
        self.description = description
        self.price = price
        self._is_available = is_available

    def get_menu_id(self):
        return self.menu_id

    def set_menu_id(self, menu_id):
        self.menu_id = menu_id

    def get_restaurant_id(self):
        return self.restaurant_id

    def set_restaurant_id(self, restaurant_id):
        self.restaurant_id = restaurant_id

    def get_item_name(self):
        return self.item_name

    def set_item_name(self, item_name):
        self.item_name = item_name

    def get_description(self):
        return self.description

    def set_description(self, description):
        self.description = description

    def get_price(self):
        return self.price

    def set_price(self, price):
        self.price = price

    def is_available(self):
        return self._is_available

    def set_available(self, is_available):
        self._is_available = is_available

    def __str__(self):
        return f"Menu [menu_id={self.menu_id}, restaurant_id={self.restaurant_id}, item_name={self.item_name}, description={self.description}, price={self.price}, is_available={self._is_available}]"

    def __repr__(self):
        return self.__str__()

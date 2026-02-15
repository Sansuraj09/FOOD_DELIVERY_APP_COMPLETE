class CartItem:
    def __init__(self, item_id=None, restaurant_id=None, name=None, quantity=None, price=None):
        self.item_id = item_id
        self.restaurant_id = restaurant_id
        self.name = name
        self.quantity = quantity
        self.price = price

    def get_restaurant_id(self):
        return self.restaurant_id

    def set_restaurant_id(self, restaurant_id):
        self.restaurant_id = restaurant_id

    def get_name(self):
        return self.name

    def set_name(self, name):
        self.name = name

    def get_quantity(self):
        return self.quantity

    def set_quantity(self, quantity):
        self.quantity = quantity

    def get_price(self):
        return self.price

    def set_price(self, price):
        self.price = price

    def get_item_id(self):
        return self.item_id

    def __str__(self):
        return f"CartItem [item_id={self.item_id}, restaurant_id={self.restaurant_id}, name={self.name}, quantity={self.quantity}, price={self.price}]"

    def __repr__(self):
        return self.__str__()

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'restaurant_id': self.restaurant_id,
            'name': self.name,
            'quantity': self.quantity,
            'price': self.price
        }

    @staticmethod
    def from_dict(d):
        if not d:
            return None
        return CartItem(
            item_id=d.get('item_id'),
            restaurant_id=d.get('restaurant_id'),
            name=d.get('name'),
            quantity=d.get('quantity'),
            price=d.get('price')
        )

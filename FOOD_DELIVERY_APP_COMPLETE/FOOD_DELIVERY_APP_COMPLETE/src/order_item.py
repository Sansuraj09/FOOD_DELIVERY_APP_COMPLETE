class OrderItem:
    def __init__(self, order_item_id=None, order_id=None, menu_id=None, quantity=None, item_total=None):
        self.order_item_id = order_item_id
        self.order_id = order_id
        self.menu_id = menu_id
        self.quantity = quantity
        self.item_total = item_total

    def get_order_item_id(self):
        return self.order_item_id

    def set_order_item_id(self, order_item_id):
        self.order_item_id = order_item_id

    def get_order_id(self):
        return self.order_id

    def set_order_id(self, order_id):
        self.order_id = order_id

    def get_menu_id(self):
        return self.menu_id

    def set_menu_id(self, menu_id):
        self.menu_id = menu_id

    def get_quantity(self):
        return self.quantity

    def set_quantity(self, quantity):
        self.quantity = quantity

    def get_item_total(self):
        return self.item_total

    def set_item_total(self, item_total):
        self.item_total = item_total

    def __str__(self):
        return f"OrderItem [order_item_id={self.order_item_id}, order_id={self.order_id}, menu_id={self.menu_id}, quantity={self.quantity}, item_total={self.item_total}]"

    def __repr__(self):
        return self.__str__()

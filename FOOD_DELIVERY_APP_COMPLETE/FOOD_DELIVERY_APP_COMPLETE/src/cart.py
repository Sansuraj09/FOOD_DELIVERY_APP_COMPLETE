class Cart:
    def __init__(self):
        self.items = {}

    def add_item(self, new_item):
        """Add or update an item in the cart"""
        item_id = new_item.get_item_id()
        if item_id in self.items:
            existing_item = self.items[item_id]
            existing_item.set_quantity(existing_item.get_quantity() + new_item.get_quantity())
        else:
            self.items[item_id] = new_item

    def update_item(self, item_id, quantity):
        """Update the quantity of an item in the cart"""
        if item_id in self.items:
            if quantity <= 0:
                del self.items[item_id]
            else:
                self.items[item_id].set_quantity(quantity)

    def remove_item(self, item_id):
        """Remove an item from the cart"""
        if item_id in self.items:
            del self.items[item_id]

    def get_items(self):
        """Get all items in the cart"""
        return self.items

    def clear(self):
        """Clear all items from the cart"""
        self.items.clear()

    def to_dict(self):
        """Serialize cart to a JSON-serializable dict"""
        return {str(item_id): item.to_dict() for item_id, item in self.items.items()}

    @staticmethod
    def from_dict(d):
        """Reconstruct Cart from dict stored in session"""
        cart = Cart()
        if not d:
            return cart
        from cart_item import CartItem
        for item_id, item_data in d.items():
            ci = CartItem.from_dict(item_data)
            if ci:
                cart.items[int(item_id)] = ci
        return cart

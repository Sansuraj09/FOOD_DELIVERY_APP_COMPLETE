from datetime import datetime

class Order:
    def __init__(self, order_id=None, user_id=None, restaurant_id=None, order_date=None, total_amount=None, status=None, payment_method=None):
        self.order_id = order_id
        self.user_id = user_id
        self.restaurant_id = restaurant_id
        self.order_date = order_date
        self.total_amount = total_amount
        self.status = status
        self.payment_method = payment_method

    def get_order_id(self):
        return self.order_id

    def set_order_id(self, order_id):
        self.order_id = order_id

    def get_user_id(self):
        return self.user_id

    def set_user_id(self, user_id):
        self.user_id = user_id

    def get_restaurant_id(self):
        return self.restaurant_id

    def set_restaurant_id(self, restaurant_id):
        self.restaurant_id = restaurant_id

    def get_order_date(self):
        return self.order_date

    def set_order_date(self, order_date):
        self.order_date = order_date

    def get_total_amount(self):
        return self.total_amount

    def set_total_amount(self, total_amount):
        self.total_amount = total_amount

    def get_status(self):
        return self.status

    def set_status(self, status):
        self.status = status

    def get_payment_method(self):
        return self.payment_method

    def set_payment_method(self, payment_method):
        self.payment_method = payment_method

    def __str__(self):
        return f"Order [order_id={self.order_id}, user_id={self.user_id}, restaurant_id={self.restaurant_id}, order_date={self.order_date}, total_amount={self.total_amount}, status={self.status}, payment_method={self.payment_method}]"

    def __repr__(self):
        return self.__str__()

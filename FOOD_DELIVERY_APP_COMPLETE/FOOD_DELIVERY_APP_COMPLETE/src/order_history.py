from datetime import datetime

class OrderHistory:
    def __init__(self, order_history_id=None, user_id=None, order_id=None, order_date=None, total_amount=None, status=None):
        self.order_history_id = order_history_id
        self.user_id = user_id
        self.order_id = order_id
        self.order_date = order_date
        self.total_amount = total_amount
        self.status = status

    def get_order_history_id(self):
        return self.order_history_id

    def set_order_history_id(self, order_history_id):
        self.order_history_id = order_history_id

    def get_user_id(self):
        return self.user_id

    def set_user_id(self, user_id):
        self.user_id = user_id

    def get_order_id(self):
        return self.order_id

    def set_order_id(self, order_id):
        self.order_id = order_id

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

    def __str__(self):
        return f"OrderHistory [order_history_id={self.order_history_id}, user_id={self.user_id}, order_id={self.order_id}, order_date={self.order_date}, total_amount={self.total_amount}, status={self.status}]"

    def __repr__(self):
        return self.__str__()

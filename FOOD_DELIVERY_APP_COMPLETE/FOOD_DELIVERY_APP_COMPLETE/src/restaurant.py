class Restaurant:
    def __init__(self, restaurant_id=None, name=None, cuisine_type=None, delivery_time=None, address=None, admin_user_id=None, rating=None, is_active=None, image_path=None):
        self.restaurant_id = restaurant_id
        self.name = name
        self.cuisine_type = cuisine_type
        self.delivery_time = delivery_time
        self.address = address
        self.admin_user_id = admin_user_id
        self.rating = rating
        self.is_active = is_active
        self.image_path = image_path

    def get_restaurant_id(self):
        return self.restaurant_id

    def set_restaurant_id(self, restaurant_id):
        self.restaurant_id = restaurant_id

    def get_name(self):
        return self.name

    def set_name(self, name):
        self.name = name

    def get_cuisine_type(self):
        return self.cuisine_type

    def set_cuisine_type(self, cuisine_type):
        self.cuisine_type = cuisine_type

    def get_delivery_time(self):
        return self.delivery_time

    def set_delivery_time(self, delivery_time):
        self.delivery_time = delivery_time

    def get_address(self):
        return self.address

    def set_address(self, address):
        self.address = address

    def get_admin_user_id(self):
        return self.admin_user_id

    def set_admin_user_id(self, admin_user_id):
        self.admin_user_id = admin_user_id

    def get_rating(self):
        return self.rating

    def set_rating(self, rating):
        self.rating = rating

    def is_active(self):
        return self.is_active

    def set_active(self, is_active):
        self.is_active = is_active

    def get_image_path(self):
        return self.image_path

    def set_image_path(self, image_path):
        self.image_path = image_path

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Restaurant [restaurant_id={self.restaurant_id}, name={self.name}, cuisine_type={self.cuisine_type}, delivery_time={self.delivery_time}, address={self.address}, admin_user_id={self.admin_user_id}, rating={self.rating}, is_active={self.is_active}, image_path={self.image_path}]"

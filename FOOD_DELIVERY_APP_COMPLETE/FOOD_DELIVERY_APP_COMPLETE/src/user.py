class User:
    def __init__(self, user_id=None, user_name=None, password=None, email=None, address=None, role=None):
        self.user_id = user_id
        self.user_name = user_name
        self.password = password
        self.email = email
        self.address = address
        self.role = role

    def get_user_name(self):
        return self.user_name

    def set_user_name(self, user_name):
        self.user_name = user_name

    def set_user_id(self, user_id):
        self.user_id = user_id

    def get_password(self):
        return self.password

    def set_password(self, password):
        self.password = password

    def get_email(self):
        return self.email

    def set_email(self, email):
        self.email = email

    def get_address(self):
        return self.address

    def set_address(self, address):
        self.address = address

    def get_role(self):
        return self.role

    def set_role(self, role):
        self.role = role

    def get_user_id(self):
        return self.user_id

    def __str__(self):
        return f"User [user_id={self.user_id}, user_name={self.user_name}, password={self.password}, email={self.email}, address={self.address}, role={self.role}]"

    def __repr__(self):
        return self.__str__()

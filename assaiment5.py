class UserAccount:
    def __init__(self, username, password, email):
        self.username = username      # public
        self.email = email            # public
        self.__password = password    # private
        self.active = True            # default True

    def check_password(self, password):
        return self.__password == password

    def change_password(self, old, new):
        if self.__password == old:
            self.__password = new
            return "Password changed successfully"
        else:
            return "Incorrect old password"

    def activate(self):
        self.active = True
        return "Account activated"

    def deactivate(self):
        self.active = False
        return "Account deactivated"

    def get_info(self):
        return {
            "username": self.username,
            "email": self.email,
            "active": self.active
        }
user = UserAccount("ali", "1234", "ali@email.com")

print(user.check_password("1234"))     # True
print(user.change_password("1234", "abcd"))
print(user.deactivate())
print(user.get_info())

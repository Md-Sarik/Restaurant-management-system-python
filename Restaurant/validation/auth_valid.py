from ..log.log import log_error
class Auth_valid:
    def validation_email(self,dict):
        try:
            while True:
                    self.name = input("enter your name: ")
                    if len(self.name) >=2 and self.name.isalpha():
                        dict["name"] = self.name
                        break
                    else:
                        print("invalid name")
            
            while True:
                self.email = input("enter your email: ")
                if '@' in self.email and 'gmail.com' in self.email:
                    dict["email"] = self.email
                    break
                else:
                    print("invalid email try again")

            while True:
                self.password = input("enter your password: ")
                if len(self.password) >= 6:
                    dict["password"] = self.password
                    break
                else:
                    print("invalid password")
            while True:
                self.mobile = input("Enter mobile number: ")

                if self.mobile.isdigit() and len(self.mobile) == 10:
                    dict["mobile"] = self.mobile
                    break
                else:
                    print("Please enter a valid 10 digit mobile number") 
        except Exception as e:
            log_error(e)
            print("try again")
                   
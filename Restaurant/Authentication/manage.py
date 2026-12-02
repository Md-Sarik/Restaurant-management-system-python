from Restaurant.Authentication.login import Login
from Restaurant.source.admin.admin_menu import admin
from Restaurant.Authentication.singup import Signup_Staf
from Restaurant.log.log import log_error
# from Restaurant.source.manu.manu import Manu
from Restaurant.source.satf.staf import Staff
class Authentication_manage:
    def auth_manu(self):
        try:    
            while True:
                print("1.login")
                print("2.staff signup")
                print("3.exit")
                ch = input("enter your choice: ")
                if ch=="1":
                    role = Login().login()
                    if role == "admin":
                        admin().admin()
                    elif role == "staff":
                        Staff().staff_menu()
                elif ch=="2":
                    Signup_Staf()
                    Staff()
                elif ch=="3":
                    break
                else:
                    print("Invalid choice. Please try again.")
        except Exception as e:
            log_error(e)
            print("try again")
                                


     
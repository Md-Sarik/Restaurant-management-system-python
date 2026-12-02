from ..filehandling.path import *
from ..filehandling.filehandl import *
import json


class Login:

    def login(self):
        ob=file_manage()
        print("\n1. Admin login")
        print("2. Staff login")

        choice = input("Enter your choice: ")

        if choice == "1":
            users = ob.open_file(path.path_admin)
            role = "admin"
        
        elif choice == "2":
            users = ob.open_file(path.path_staff)
            role = "staff"

        else:
            print("Invalid Choice!")
            return None

        email = input("Enter email: ")
        password = input("Enter password: ")

        for user in users:

            if user["email"] == email:

                if user["password"] == password:
                    print(f"\n{role.title()} login successful!")
                    return role

                else:
                    print("\nInvalid Password!")
                    return None

        print("\nInvalid Email!")
        return None


# obj = admin()
# obj.admin()
    
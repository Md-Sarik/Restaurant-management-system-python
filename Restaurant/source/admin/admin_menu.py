
from Restaurant.source.manu.manu import Manu
from Restaurant.report.report import Report


class admin:
    def admin(self):

        while True:

            print("\n===== ADMIN PANEL =====")
            print("1. Menu Management")
            print("2. Report")
            print("3. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.menu_management()

            elif choice == "2":
                Report().show()

            elif choice == "3":
                print("Thank You!")
                break

            else:
                print("Wrong Choice!")

    def menu_management(self):

        menu = Manu()

        while True:

            print("\n===== MENU MANAGEMENT =====")
            print("1. View Menu")
            print("2. Add Item")
            print("3. Remove Item")
            print("4. Update Item")
            print("5. Back")

            choice = input("Enter choice: ")

            if choice == "1":
                menu.manu()

            elif choice == "2":
                menu.add_item()

            elif choice == "3":
                menu.remove_item()

            elif choice == "4":
                menu.update_item()

            elif choice == "5":
                break

            else:
                print("Wrong Choice!")


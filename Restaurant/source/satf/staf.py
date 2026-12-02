from Restaurant.source.manu.manu import Manu
from Restaurant.source.order.order import order
from Restaurant.source.booking.booking import Booking
from Restaurant.source.biling.biling import Billing


class Staff:
    def __init__(self):
        self.menu = Manu()
        self.orders = order()
        self.booking = Booking()
        self.billing = Billing()

    def staff_menu(self):
        while True:
            print("\n===== STAFF PANEL =====")
            print("1. View Menu")
            print("2. Create Order")
            print("3. View Orders")
            print("4. Cancel Order")
            print("5. Booking Management")
            print("6. Billing")
            print("7. Exit")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                self.menu.manu()
            elif choice == "2":
                self.orders.add_order()
            elif choice == "3":
                self.orders.view_order()
            elif choice == "4":
                self.orders.cancel_order()
            elif choice == "5":
                self.booking.booking_menu()
            elif choice == "6":
                self.billing.billing_menu()
            elif choice == "7":
                break
            else:
                print("Invalid choice")
import datetime
from uuid import uuid4

from Restaurant.filehandling.filehandl import file_manage
from Restaurant.filehandling.path import path
from Restaurant.log.log import log_error


class order:
    GST_RATE = 0.05

    def __init__(self):
        self.p = path()
        self.file = file_manage()

    # CREATE ORDER
    def add_order(self):
        try:
            data = self.file.open_file(self.p.path_order)
            menu = self.file.open_file(self.p.path_menu)
            if not isinstance(data, dict):
                data = {}
            if "orders" not in data:
                data["orders"] = []
            if not isinstance(menu, list):
                menu = []
            if not menu:
                print("Menu is empty. Please add items first.")
                return

            customer = input("Enter customer name: ").strip()
            if not customer:
                print("Customer name cannot be empty")
                return

            items = []
            subtotal = 0

            while True:
                for restaurant in menu:
                    for foods in restaurant["menu"].values():
                        for food in foods:
                            print(food["id"], food["name"])

                item_id = input("Enter food ID: ").strip()
                selected_food = None

                for restaurant in menu:
                    for foods in restaurant["menu"].values():
                        for food in foods:
                            if food["id"].strip() == item_id:
                                selected_food = food
                                break
                        if selected_food:
                            break
                    if selected_food:
                        break

                if selected_food is None:
                    print("Item not found")
                else:
                    print("1. Half")
                    print("2. Full")
                    choice = input("Enter choice: ")

                    if choice == "1":
                        size = "Half"
                    elif choice == "2":
                        size = "Full"
                    else:
                        size = None
                        print("Invalid choice")

                    if size is not None:
                        try:
                            quantity = int(input("Enter quantity: "))
                            if quantity <= 0:
                                print("Quantity must be greater than zero")
                                quantity = None
                        except ValueError:
                            print("Please enter a valid quantity")
                            quantity = None

                        if quantity is not None:
                            price = selected_food["sizes"][size]
                            amount = price * quantity
                            subtotal += amount
                            items.append({
                                "name": selected_food["name"],
                                "size": size,
                                "quantity": quantity,
                                "price": price,
                                "amount": amount
                            })
                            print("Item added")

                more = input("Add more item? yes/no: ").strip().lower()
                if more != "yes":
                    break

            if not items:
                print("No item selected")
                return

            gst = round(subtotal * self.GST_RATE, 2)
            total = subtotal + gst
            order_data = {
                "order_id": f"ORD-{uuid4().hex[:8].upper()}",
                "customer": customer,
                "items": items,
                "subtotal": subtotal,
                "gst": gst,
                "total": total,
                "status": "active",
                "created_at": datetime.date.today().isoformat()
            }

            data["orders"].append(order_data)
            self.file.write_file(self.p.path_order, data)

            print("Order created successfully")
            print("Subtotal: Rs. {:.2f}".format(subtotal))
            print("GST ({:.0%}): Rs. {:.2f}".format(self.GST_RATE, gst))
            print("Total Bill: Rs. {:.2f}".format(total))

        except Exception as error:
            log_error(error)
            print("Order could not be created.")

    # VIEW ORDER
    def view_order(self):
        data = self.file.open_file(self.p.path_order)
        if not isinstance(data, dict):
            data = {}
        orders = data.get("orders", [])

        if not orders:
            print("No orders found")
            return

        for order_data in orders:
            print("\nCustomer:", order_data["customer"])

            for item in order_data["items"]:
                print(
                    item["name"],
                    item["size"],
                    item["quantity"],
                    item["amount"]
                )

            if "subtotal" in order_data and "gst" in order_data:
                print("Subtotal: Rs. {:.2f}".format(order_data["subtotal"]))
                print("GST ({:.0%}): Rs. {:.2f}".format(
                    self.GST_RATE, order_data["gst"]
                ))
                print("Total Bill: Rs. {:.2f}".format(order_data["total"]))
            else:
                print("Total:", order_data["total"])
            print("Status:", order_data["status"])

    # DELETE ORDER
    def delete_order(self):
        data = self.file.open_file(self.p.path_order)
        if not isinstance(data, dict):
            data = {}
        customer = input("Enter customer name: ").strip()

        for order_data in data.get("orders", []):
            if order_data["customer"].casefold() == customer.casefold():
                data["orders"].remove(order_data)
                self.file.write_file(self.p.path_order, data)
                print("Order deleted")
                return

        print("Order not found")

    # CANCEL ORDER
    def cancel_order(self):
        data = self.file.open_file(self.p.path_order)
        if not isinstance(data, dict):
            data = {}
        customer = input("Enter customer name: ").strip()

        for order_data in reversed(data.get("orders", [])):
            if order_data["customer"].casefold() == customer.casefold():
                if order_data.get("status") == "cancelled":
                    print("Order is already cancelled")
                    return
                order_data["status"] = "cancelled"
                self.file.write_file(self.p.path_order, data)
                print("Order cancelled")
                return

        print("Order not found")

    # MAIN MENU
    def order(self):
        while True:
            print("\n1. Create Order")
            print("2. View Order")
            print("3. Delete Order")
            print("4. Cancel Order")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_order()
            elif choice == "2":
                self.view_order()
            elif choice == "3":
                self.delete_order()
            elif choice == "4":
                self.cancel_order()
            elif choice == "5":
                break
            else:
                print("Invalid choice")

from datetime import datetime
from uuid import uuid4

from Restaurant.filehandling.filehandl import file_manage
from Restaurant.filehandling.path import path
from Restaurant.log.log import log_error


class Billing:
    def __init__(self):
        self.p = path()
        self.file = file_manage()

    def sync_paid_orders(self):
        order_file = self.file.open_file(self.p.path_order)
        bill_file = self.file.open_file(self.p.path_biling)

        if not isinstance(order_file, dict) or not isinstance(bill_file, dict):
            return

        orders = order_file.get("orders", [])
        paid_bills = [
            bill for bill in bill_file.get("bills", [])
            if bill.get("status") == "paid"
        ]

        for existing_order in orders:
            order_id = existing_order.get("order_id")
            for bill in paid_bills:
                if order_id and bill.get("order_id") == order_id:
                    existing_order["status"] = "billed"
                    break
                if not order_id:
                    same_customer = (
                        existing_order.get("customer", "").casefold()
                        == bill.get("customer", "").casefold()
                    )
                    same_items = existing_order.get("items") == bill.get("items")
                    if same_customer and same_items:
                        existing_order["status"] = "billed"
                        break

        self.file.write_file(self.p.path_order, order_file)

    def generate_bill(self, order_data):
        try:
            if order_data.get("status") != "active":
                print("This order is not active.")
                return

            bill_file = self.file.open_file(self.p.path_biling)
            if isinstance(bill_file, dict):
                for bill in bill_file.get("bills", []):
                    if bill.get("status") != "paid":
                        continue
                    order_id = order_data.get("order_id")
                    if order_id and bill.get("order_id") == order_id:
                        print("Bill is already generated for this order.")
                        return
                    if (
                        not order_id
                        and bill.get("customer", "").casefold() == order_data["customer"].casefold()
                        and bill.get("items") == order_data["items"]
                    ):
                        print("Bill is already generated for this order.")
                        return

            if "subtotal" in order_data:
                subtotal = float(order_data["subtotal"])
                gst = round(subtotal * 5 / 100, 2)
                grand_total = round(subtotal + gst, 2)
            else:
                # Supports older order records where only the final total was saved.
                grand_total = float(order_data["total"])
                subtotal = round(grand_total / 1.05, 2)
                gst = round(grand_total - subtotal, 2)

            print("\nPayment method:")
            print("1. Cash")
            print("2. UPI")

            while True:
                choice = input("Choose payment method: ").strip()
                if choice == "1":
                    payment_method = "Cash"
                    break
                elif choice == "2":
                    payment_method = "UPI"
                    break
                print("Invalid choice. Enter 1 or 2.")

            bill_data = {
                "bill_no": f"BILL-{datetime.now().strftime('%Y%m%d')}-{uuid4().hex[:6].upper()}",
                "order_id": order_data.get("order_id"),
                "customer": order_data["customer"],
                "date": order_data.get("date", order_data.get("created_at", datetime.now().date().isoformat())),
                "items": order_data["items"],
                "subtotal": subtotal,
                "gst": gst,
                "grand_total": grand_total,
                "payment_method": payment_method,
                "status": "paid"
            }

            data = self.file.open_file(self.p.path_biling)
            if not isinstance(data, dict):
                data = {}
            if "bills" not in data:
                data["bills"] = []
            data["bills"].append(bill_data)
            self.file.write_file(self.p.path_biling, data)

            order_file = self.file.open_file(self.p.path_order)
            if isinstance(order_file, dict):
                for existing_order in order_file.get("orders", []):
                    if existing_order.get("order_id") and existing_order.get("order_id") == order_data.get("order_id"):
                        existing_order["status"] = "billed"
                        break
                    if not existing_order.get("order_id"):
                        same_customer = existing_order.get("customer", "").casefold() == order_data.get("customer", "").casefold()
                        same_total = existing_order.get("total") == order_data.get("total")
                        same_items = existing_order.get("items") == order_data.get("items")
                        if same_customer and same_total and same_items:
                            existing_order["status"] = "billed"
                            break
                self.file.write_file(self.p.path_order, order_file)

            print("\n========== ROYAL TASTE ==========")
            print("Bill No:", bill_data["bill_no"])
            print("Customer:", bill_data["customer"])
            print("Date:", bill_data["date"])
            print("Payment:", bill_data["payment_method"])
            print("--------------------------------")
            print(f"{'Item':<18}{'Qty':>5}{'Amount':>10}")

            for item in bill_data["items"]:
                print(f"{item['name']:<18}{item['quantity']:>5}{item['amount']:>10}")

            print("--------------------------------")
            print(f"{'Subtotal':<23}{subtotal:>10}")
            print(f"{'GST (5%)':<23}{gst:>10}")
            print(f"{'Grand Total':<23}{grand_total:>10}")
            print("================================")
        except Exception as e:
            log_error(e)
            print("Bill could not be created:", e)

    def view_bills(self):
        try:
            data = self.file.open_file(self.p.path_biling)
            if not isinstance(data, dict):
                data = {}
            bills = data.get("bills", [])

            if len(bills) == 0:
                print("No bill found")
                return

            for bill_data in bills:
                print("\nBill No:", bill_data["bill_no"])
                print("Customer:", bill_data["customer"])
                print("Date:", bill_data["date"])
                print("Subtotal:", bill_data["subtotal"])
                print("GST:", bill_data["gst"])
                print("Grand Total:", bill_data["grand_total"])
                print("Payment:", bill_data.get("payment_method", "Not recorded"))
                print("Status:", bill_data["status"])
        except Exception as e:
            log_error(e)
            print("Bills could not be displayed:", e)

    def cancel_bill(self, customer):
        try:
            data = self.file.open_file(self.p.path_biling)
            if not isinstance(data, dict):
                data = {}
            bills = data.get("bills", [])

            for bill_data in reversed(bills):
                if bill_data["customer"].casefold() == customer.casefold():
                    bill_data["status"] = "cancelled"
                    self.file.write_file(self.p.path_biling, data)

                    order_file = self.file.open_file(self.p.path_order)
                    if isinstance(order_file, dict):
                        order_id = bill_data.get("order_id")
                        for existing_order in reversed(order_file.get("orders", [])):
                            if (order_id and existing_order.get("order_id") == order_id) or (
                                not order_id
                                and existing_order["customer"].casefold() == customer.casefold()
                            ):
                                if existing_order.get("status") == "billed":
                                    existing_order["status"] = "active"
                                break
                        self.file.write_file(self.p.path_order, order_file)
                    print("Bill cancelled")
                    return

            print("Bill not found")
        except Exception as e:
            log_error(e)
            print("Bill could not be cancelled:", e)

    def billing_menu(self):
        self.sync_paid_orders()
        while True:
            print("\n1. Generate Bill")
            print("2. View Bills")
            print("3. Cancel Bill")
            print("4. Exit")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                customer = input("Enter customer name: ").strip()
                data = self.file.open_file(self.p.path_order)

                order_data = None
                if isinstance(data, dict):
                    for existing_order in reversed(data.get("orders", [])):
                        if (
                            existing_order["customer"].casefold() == customer.casefold()
                            and existing_order.get("status") == "active"
                        ):
                            order_data = existing_order
                            break

                if order_data is None:
                    print("Active order not found")
                else:
                    self.generate_bill(order_data)

            elif choice == "2":
                self.view_bills()
            elif choice == "3":
                customer = input("Enter customer name: ").strip()
                self.cancel_bill(customer)
            elif choice == "4":
                break
            else:
                print("Invalid choice")
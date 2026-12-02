from datetime import date, timedelta

from Restaurant.filehandling.filehandl import file_manage
from Restaurant.filehandling.path import path


class Report:
    def __init__(self):
        self.p = path()
        self.file = file_manage()

    def show(self):
        self.generate_report()

    def generate_report(self):
        print("\n1. Daily Report")
        print("2. Weekly Report")
        print("3. Yearly Report")
        choice = input("Choose report (1/2/3): ")

        today = date.today()
        if choice == "1":
            start_date = today
            title = "DAILY REPORT"
        elif choice == "2":
            start_date = today - timedelta(days=6)
            title = "WEEKLY REPORT"
        elif choice == "3":
            start_date = date(today.year, 1, 1)
            title = "YEARLY REPORT"
        else:
            print("Invalid choice.")
            return

        order_data = self.file.open_file(self.p.path_order)
        total = 0
        found = False
        orders = order_data.get("orders", []) if isinstance(order_data, dict) else []

        print("             \n-----", title, "-----   ")
        print(f"{'Item':<20} | {'Price':>8} | {'Qty':>5} | {'Amount':>10}")

        for order in orders:
            if order.get("status") != "active":
                continue

            try:
                order_date = date.fromisoformat(order["created_at"])
            except (KeyError, ValueError, TypeError):
                continue

            if order_date < start_date or order_date > today:
                continue

            for item in order["items"]:
                amount = item["price"] * item["quantity"]
                total += amount
                found = True
                print(
                    f"{item['name']:<20} | {item['price']:>8} | "
                    f"{item['quantity']:>5} | {amount:>10}"
                )

        if not found:
            print("No sales found for this period.")
            return

        gst = total * 5 / 100
        print("-" * 52)
        print(f"{'Total':<20} | {'':>8} | {'':>5} | {total:>10}")
        print(f"{'GST (5%)':<20} | {'':>8} | {'':>5} | {gst:>10}")
        print(f"{'Grand Total':<20} | {'':>8} | {'':>5} | {total + gst:>10}")


# if __name__ == "__main__":
#     Report().generate_report()
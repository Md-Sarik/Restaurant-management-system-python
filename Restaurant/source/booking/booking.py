import uuid

from Restaurant.filehandling.filehandl import file_manage
from Restaurant.filehandling.path import path
from Restaurant.log.log import log_error


class Booking:
    def __init__(self):
        self.path = path()
        self.file = file_manage()

    def add_booking(self):
        try:
            data = self.file.open_file(self.path.path_booking)

            customer = input("Enter customer name: ").strip()
            mobile = input("Enter mobile number: ").strip()
            date = input("Enter booking date (DD/MM/YYYY): ").strip()
            time = input("Enter booking time (HH:MM): ").strip()

            if not customer or not mobile or not date or not time:
                print("All booking details are required")
                return

            if not mobile.isdigit() or len(mobile) != 10:
                print("Please enter a valid 10 digit mobile number")
                return

            try:
                guests = int(input("Enter number of guests: ").strip())
                if guests <= 0:
                    print("Number of guests must be greater than zero")
                    return
            except ValueError:
                print("Please enter a valid number of guests")
                return

            print("\nAvailable tables: 1 to 10")
            try:
                table = int(input("Enter table number: ").strip())
                if table < 1 or table > 10:
                    print("Table number must be between 1 and 10")
                    return
            except ValueError:
                print("Please enter a valid table number")
                return

            for existing in data.get("bookings", []):
                if (
                    existing.get("status") == "active"
                    and existing.get("date") == date
                    and existing.get("time") == time
                    and existing.get("table") == table
                ):
                    print("This table is already booked at that date and time")
                    return

            booking = {
                "id": uuid.uuid4().hex[:6].upper(),
                "customer": customer,
                "mobile": mobile,
                "date": date,
                "time": time,
                "guests": guests,
                "table": table,
                "status": "active"
            }

            data.setdefault("bookings", []).append(booking)
            self.file.write_file(self.path.path_booking, data)
            print("Booking created successfully")
            print("Booking ID:", booking["id"])

        except Exception as error:
            log_error(error)
            print("Booking create nahi hua")

    def view_booking(self):
        try:
            data = self.file.open_file(self.path.path_booking)
            bookings = data.get("bookings", [])

            if not bookings:
                print("No bookings found")
                return

            for booking in bookings:
                print("\nBooking ID:", booking["id"])
                print("Customer:", booking.get("customer", "N/A"))
                print("Mobile:", booking.get("mobile", "N/A"))
                print("Date:", booking.get("date", "N/A"))
                print("Time:", booking.get("time", "N/A"))
                print("Guests:", booking.get("guests", "N/A"))
                print("Table:", booking.get("table", "N/A"))
                print("Status:", booking.get("status", "N/A"))

        except Exception as error:
            log_error(error)
            print("Bookings load nahi hui")

    def cancel_booking(self):
        try:
            data = self.file.open_file(self.path.path_booking)
            booking_id = input("Enter booking ID: ").strip().upper()

            for booking in data.get("bookings", []):
                if booking["id"].upper() == booking_id:
                    if booking["status"] == "cancelled":
                        print("Booking is already cancelled")
                        return

                    booking["status"] = "cancelled"
                    self.file.write_file(self.path.path_booking, data)
                    print("Booking cancelled successfully")
                    return

            print("Booking not found")

        except Exception as error:
            log_error(error)
            print("Booking cancel nahi hui")

    def booking_menu(self):
        while True:
            print("\n===== BOOKING MANAGEMENT =====")
            print("1. Create Booking")
            print("2. View Bookings")
            print("3. Cancel Booking")
            print("4. Back")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                self.add_booking()
            elif choice == "2":
                self.view_booking()
            elif choice == "3":
                self.cancel_booking()
            elif choice == "4":
                break
            else:
                print("Invalid choice")
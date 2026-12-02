
from Restaurant.filehandling.filehandl import file_manage
from Restaurant.filehandling.path import path


class Manu:
    def __init__(self):
        self.path = path()
        self.file = file_manage()

    # Read JSON file
    def read(self):
        return self.file.open_file(self.path.path_menu)

    # Write JSON file
    def write(self, data):
        self.file.write_file(self.path.path_menu, data)

    # View Menu
    def manu(self):

        data = self.read()

        print("\n========== RESTAURANT MENU ==========")

        print(f"{'ID':<10}{'NAME':<25}{'HALF':<15}{'FULL':<15}")

        for restaurant in data:
            for items in restaurant["menu"].values():
                for item in items:

                    print(
                        f"{item['id']:<10}"
                        f"{item['name']:<25}"
                        f"Rs.{item['sizes']['Half']:<12}"
                        f"Rs.{item['sizes']['Full']:<12}"
                    )

        print("====================================")

    # Add Item
    def add_item(self):

        data = self.read()

        categories = list(data[0]["menu"].keys())

        print("\nCategories:")

        for i, category in enumerate(categories, start=1):
            print(i, category)

        try:
            choice = int(input("Select category: "))

            if choice < 1 or choice > len(categories):
                print("Wrong category!")
                return

            category = categories[choice - 1]

            item_id = input("Enter item ID: ")
            name = input("Enter item name: ")

            # Check duplicate ID
            for restaurant in data:
                for items in restaurant["menu"].values():
                    for item in items:
                        if item["id"] == item_id:
                            print("Item ID already exists!")
                            return

            half = int(input("Enter Half price: "))
            full = int(input("Enter Full price: "))

            if half < 0 or full < 0:
                print("Price cannot be negative!")
                return

            new_item = {
                "id": item_id,
                "name": name,
                "sizes": {
                    "Half": half,
                    "Full": full
                }
            }

            data[0]["menu"][category].append(new_item)

            self.write(data)

            print("Item Added Successfully!")

        except ValueError:
            print("Please enter valid number!")

    # Remove Item
    def remove_item(self):

        data = self.read()

        item_id = input("Enter item ID to remove: ")

        for restaurant in data:
            for items in restaurant["menu"].values():
                for item in items:

                    if item["id"] == item_id:

                        items.remove(item)

                        self.write(data)

                        print("Item Removed Successfully!")
                        return

        print("Item Not Found!")

    # Update Item
    def update_item(self):

        data = self.read()

        item_id = input("Enter item ID to update: ")

        for restaurant in data:
            for items in restaurant["menu"].values():
                for item in items:

                    if item["id"] == item_id:

                        print("\nCurrent Item:", item["name"])

                        name = input("Enter new name: ")
                        half = input("Enter new Half price: ")
                        full = input("Enter new Full price: ")

                        try:
                            if name:
                                item["name"] = name

                            if half:
                                price = int(half)
                                if price < 0:
                                    print("Invalid price!")
                                    return
                                item["sizes"]["Half"] = price

                            if full:
                                price = int(full)
                                if price < 0:
                                    print("Invalid price!")
                                    return
                                item["sizes"]["Full"] = price

                        except ValueError:
                            print("Please enter valid price!")
                            return

                        self.write(data)

                        print("Item Updated Successfully!")
                        return

        print("Item Not Found!")

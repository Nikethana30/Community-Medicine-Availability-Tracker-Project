# Community Medicine Availability Tracker

class Medicine:
    def __init__(self):
        self.name = ""
        self.stock = 0

    def add_medicine(self):
        self.name = input("Enter Medicine Name: ")
        self.stock = int(input("Enter Stock: "))

    def display(self):
        print("\nMedicine:", self.name)
        print("Stock:", self.stock)


class Pharmacy:
    def __init__(self):
        self.name = ""
        self.location = ""

    def add_pharmacy(self):
        self.name = input("Enter Pharmacy Name: ")
        self.location = input("Enter Location: ")

    def display(self):
        print("\nPharmacy:", self.name)
        print("Location:", self.location)


class User:
    def __init__(self):
        self.name = ""

    def register(self):
        self.name = input("Enter User Name: ")

    def display(self):
        print("\nUser:", self.name)


class Reservation:
    def __init__(self):
        self.medicine = ""

    def reserve(self):
        self.medicine = input("Enter Medicine to Reserve: ")

    def display(self):
        print("\nReserved Medicine:", self.medicine)


medicine = Medicine()
pharmacy = Pharmacy()
user = User()
reservation = Reservation()

while True:
    print("\n===== COMMUNITY MEDICINE AVAILABILITY TRACKER =====")
    print("1. Add Medicine")
    print("2. Add Pharmacy")
    print("3. Register User")
    print("4. Reserve Medicine")
    print("5. View Details")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        medicine.add_medicine()

    elif choice == "2":
        pharmacy.add_pharmacy()

    elif choice == "3":
        user.register()

    elif choice == "4":
        reservation.reserve()

    elif choice == "5":
        medicine.display()
        pharmacy.display()
        user.display()
        reservation.display()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

class Guest:

    def __init__(self, guest_id, name, phone, room_number, days):
        self.guest_id = guest_id
        self.name = name
        self.phone = phone
        self.room_number = room_number
        self.days = days

    def display_details(self):
        print("\nGuest ID:", self.guest_id)
        print("Guest Name:", self.name)
        print("Phone Number:", self.phone)
        print("Room Number:", self.room_number)
        print("Number of Days:", self.days)


class HotelManagementSystem:

    def __init__(self):
        self.guests = []
        self.total_rooms = 10
        self.room_rate = 1500

    # 1. Add Guest
    def add_guest(self):

        print("\n---------- ADD GUEST ----------")

        guest_id = input("Enter Guest ID: ").strip()

        if guest_id == "":
            print("Guest ID cannot be empty!")
            return

        for guest in self.guests:
            if guest.guest_id.lower() == guest_id.lower():
                print("Guest ID already exists!")
                return

        name = input("Enter Guest Name: ").strip()

        if name == "":
            print("Guest name cannot be empty!")
            return

        phone = input("Enter Phone Number: ").strip()

        if not phone.isdigit() or len(phone) != 10:
            print("Please enter a valid 10-digit phone number!")
            return

        try:
            room_number = int(input("Enter Room Number (1-10): "))

            if room_number < 1 or room_number > self.total_rooms:
                print("Invalid room number!")
                return

        except ValueError:
            print("Please enter a valid room number!")
            return

        for guest in self.guests:
            if guest.room_number == room_number:
                print("Room is already occupied!")
                return

        try:
            days = int(input("Enter Number of Days: "))

            if days <= 0:
                print("Days must be greater than zero!")
                return

        except ValueError:
            print("Please enter a valid number of days!")
            return

        new_guest = Guest(guest_id, name, phone, room_number, days)

        self.guests.append(new_guest)

        print("\nGuest added successfully!")

    # 2. View All Guests
    def view_all_guests(self):

        print("\n---------- ALL GUESTS ----------")

        if len(self.guests) == 0:
            print("No guests found!")
            return

        for guest in self.guests:
            guest.display_details()
            print("--------------------------------")

    # 3. Search Guest
    def search_guest(self):

        print("\n---------- SEARCH GUEST ----------")

        search_id = input("Enter Guest ID to search: ").strip()

        for guest in self.guests:

            if guest.guest_id.lower() == search_id.lower():

                print("\nGuest Found!")
                guest.display_details()
                return

        print("Guest not found!")

    # 4. Book a Room
    def book_room(self):

        print("\n---------- BOOK A ROOM ----------")

        guest_id = input("Enter Guest ID: ").strip()

        selected_guest = None

        for guest in self.guests:
            if guest.guest_id.lower() == guest_id.lower():
                selected_guest = guest
                break

        if selected_guest is None:
            print("Guest not found!")
            return

        print("Current Room Number:", selected_guest.room_number)

        try:
            new_room = int(input("Enter New Room Number (1-10): "))

            if new_room < 1 or new_room > self.total_rooms:
                print("Invalid room number!")
                return

        except ValueError:
            print("Please enter a valid room number!")
            return

        if new_room == selected_guest.room_number:
            print("Guest is already staying in this room!")
            return

        for guest in self.guests:
            if guest.room_number == new_room:
                print("Sorry! This room is already occupied.")
                return

        selected_guest.room_number = new_room

        print("Room booked successfully!")
        print("New Room Number:", new_room)

    # 5. View Available Rooms
    def view_available_rooms(self):

        print("\n---------- AVAILABLE ROOMS ----------")

        occupied_rooms = []

        for guest in self.guests:
            occupied_rooms.append(guest.room_number)

        available_count = 0

        for room in range(1, self.total_rooms + 1):

            if room not in occupied_rooms:
                print("Room", room, "- Available")
                available_count += 1

        if available_count == 0:
            print("No rooms are available!")

        print("\nTotal Available Rooms:", available_count)

    # 6. Checkout Guest
    def checkout_guest(self):

        print("\n---------- CHECKOUT GUEST ----------")

        guest_id = input("Enter Guest ID: ").strip()

        for guest in self.guests:

            if guest.guest_id.lower() == guest_id.lower():

                guest.display_details()

                confirm = input("\nConfirm checkout? (yes/no): ").strip().lower()

                if confirm == "yes":
                    self.guests.remove(guest)
                    print("\nCheckout successful!")
                    print("Room", guest.room_number, "is now available.")
                else:
                    print("Checkout cancelled!")

                return

        print("Guest not found!")

    # 7. Calculate Room Bill
    def calculate_room_bill(self):

        print("\n---------- ROOM BILL ----------")

        guest_id = input("Enter Guest ID: ").strip()

        for guest in self.guests:

            if guest.guest_id.lower() == guest_id.lower():

                total_bill = guest.days * self.room_rate

                print("\nGuest Name:", guest.name)
                print("Room Number:", guest.room_number)
                print("Number of Days:", guest.days)
                print("Room Rate per Day: Rs.", self.room_rate)
                print("--------------------------------")
                print("Total Bill: Rs.", total_bill)

                return

        print("Guest not found!")

    # 8. Guest Count
    def guest_count(self):

        print("\n---------- GUEST COUNT ----------")

        total_guests = len(self.guests)

        print("Total Registered Guests:", total_guests)

        occupied_rooms = len(self.guests)
        available_rooms = self.total_rooms - occupied_rooms

        print("Occupied Rooms:", occupied_rooms)
        print("Available Rooms:", available_rooms)

    # Main Menu
    def menu(self):

        while True:

            print("\n================================")
            print("     HOTEL MANAGEMENT SYSTEM")
            print("================================")
            print("1. Add Guest")
            print("2. View All Guests")
            print("3. Search Guest")
            print("4. Book a Room")
            print("5. View Available Rooms")
            print("6. Checkout Guest")
            print("7. Calculate Room Bill")
            print("8. Guest Count")
            print("9. Exit")
            print("================================")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_guest()

            elif choice == "2":
                self.view_all_guests()

            elif choice == "3":
                self.search_guest()

            elif choice == "4":
                self.book_room()

            elif choice == "5":
                self.view_available_rooms()

            elif choice == "6":
                self.checkout_guest()

            elif choice == "7":
                self.calculate_room_bill()

            elif choice == "8":
                self.guest_count()

            elif choice == "9":
                print("\nThank you for using Hotel Management System!")
                break

            else:
                print("Invalid choice! Please select 1-9.")


# Create object and start program

hotel = HotelManagementSystem()
hotel.menu()

from booking import *

# Create Database
create_table()


# Main Menu
while True:

    print("\n===== COURIER BOOKING SYSTEM =====")
    print("1. Show Available Slots")
    print("2. Book Pickup Slot")
    print("3. View My Bookings")
    print("4. Track Parcel")
    print("5. Update Parcel Status")
    print("6. Exit")

    choice = input("Enter Choice: ")

    # 1. Available Slots
    if choice == "1":

        date = input("Enter Date (YYYY-MM-DD): ")

        free = available_slots(date)

        print("\nAvailable Slots:")

        for slot in free:
            print(slot)

        if not free:
            print("No Slots Available")


    # 2. Book Pickup
    elif choice == "2":

        try:
            name = input("Enter Name: ")
            phone = input("Enter Phone: ")
            date = input("Enter Date (YYYY-MM-DD): ")

            free = available_slots(date)

            if not free:
                print("No Slots Available!")
                continue

            print("\nAvailable Slots:")

            for slot in free:
                print(slot)

            slot = input("Select Slot: ")

            if slot not in free:
                print("Invalid or Already Booked Slot!")
                continue

            weight = float(input("Enter Weight (kg): "))
            distance = float(input("Enter Distance (km): "))

            tracking, charge = book_slot(
                name, phone, date,
                slot, weight, distance
            )

            print("\nBooking Successful!")
            print("Tracking Number:", tracking)
            print("Courier Charge: Rs.", charge)

        except Exception as e:
            print("Error:", e)


    # 3. View My Bookings
    elif choice == "3":

        phone = input("Enter Phone Number: ")

        records = my_bookings(phone)

        if records:
            for row in records:
                print("\nDate:", row[0])
                print("Slot:", row[1])
                print("Charge: Rs.", row[2])
                print("Tracking:", row[3])
                print("Status:", row[4])
        else:
            print("No Bookings Found!")


    # 4. Track Parcel
    elif choice == "4":

        tracking = input("Enter Tracking Number: ")

        record = track_parcel(tracking)

        if record:
            print("\nCustomer:", record[0])
            print("Date:", record[1])
            print("Slot:", record[2])
            print("Status:", record[3])
        else:
            print("Tracking Number Not Found!")


    # 5. Update Status
    elif choice == "5":

        tracking = input("Enter Tracking Number: ")

        print("\n1. Booked")
        print("2. Parcel Picked Up")
        print("3. In Transit")
        print("4. Out for Delivery")
        print("5. Delivered")

        status_choice = input("Select Status: ")

        statuses = [
            "Booked",
            "Parcel Picked Up",
            "In Transit",
            "Out for Delivery",
            "Delivered"
        ]

        try:
            status = statuses[int(status_choice) - 1]

            result = update_status(tracking, status)

            if result:
                print("Status Updated Successfully!")
            else:
                print("Tracking Number Not Found!")

        except (ValueError, IndexError):
            print("Invalid Status Choice!")


    # 6. Exit
    elif choice == "6":

        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
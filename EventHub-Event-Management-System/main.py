
from event_manager import EventManager
from report import Report


def show_menu():
    print("\nXXXXXXXX EVENTHUB XXXXXXXX")
    print("1. Create event")
    print("2. Show events")
    print("3. Register participant")
    print("4. Show participants")
    print("5. Book a ticket")
    print("6. Cancel a booking")
    print("7. Show bookings")
    print("8. Show report")
    print("0. Exit")


def main():
    manager = EventManager()
    report = Report(manager)

    while True:
        show_menu()
        choice = input("Choose: ")

        if choice == "1":
            name = input("Event name: ")
            date = input("Event date: ")
            venue = input("Venue: ")

            try:
                capacity = int(input("Ticket capacity: "))
                price = float(input("Ticket price: "))
                event = manager.create_event(
                    name, date, venue, capacity, price
                )
                print("Event created. ID:", event.event_id)
            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            manager.show_events()

        elif choice == "3":
            name = input("Participant name: ")
            email = input("Participant email: ")

            try:
                participant = manager.register_participant(name, email)
                print(
                    "Participant registered. ID:",
                    participant.participant_id
                )
            except ValueError as error:
                print("Error:", error)

        elif choice == "4":
            manager.show_participants()

        elif choice == "5":
            event_id = input("Event ID: ")
            participant_id = input("Participant ID: ")

            try:
                booking = manager.book_ticket(event_id, participant_id)
                print("Booking created. ID:", booking.booking_id)
                print("Price: €", booking.price)
            except ValueError as error:
                print("Error:", error)

        elif choice == "6":
            booking_id = input("Booking ID: ")

            if manager.cancel_booking(booking_id):
                print("Booking cancelled.")
            else:
                print("Booking was not found or is already cancelled.")

        elif choice == "7":
            manager.show_bookings()

        elif choice == "8":
            report.show_report()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Please choose a number from the menu.")


if __name__ == "__main__":
    main()

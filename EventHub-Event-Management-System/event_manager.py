
import csv
import os

from event import Event
from participant import Participant
from booking import Booking


class EventManager:
    def __init__(self):
        self.events = []
        self.participants = []
        self.bookings = []
        self.data_folder = "data"

        if not os.path.exists(self.data_folder):
            os.mkdir(self.data_folder)

        self.load_data()

    def create_event(self, name, date, venue, capacity, price):
        if name.strip() == "" or date.strip() == "" or venue.strip() == "":
            raise ValueError("Please enter all event details.")

        if capacity <= 0 or price < 0:
            raise ValueError(
                "Capacity must be above zero and price cannot be negative."
            )

        event_id = str(len(self.events) + 1)
        event = Event(event_id, name, date, venue, capacity, price)
        self.events.append(event)
        self.save_data()
        return event

    def show_events(self):
        if len(self.events) == 0:
            print("There are no events.")
        else:
            for event in self.events:
                event.show_details()

    def register_participant(self, name, email):
        if name.strip() == "":
            raise ValueError("Please enter a participant name.")

        if "@" not in email or "." not in email:
            raise ValueError("Please enter a valid email.")

        participant_id = str(len(self.participants) + 1)
        participant = Participant(participant_id, name, email)
        self.participants.append(participant)
        self.save_data()
        return participant

    def show_participants(self):
        if len(self.participants) == 0:
            print("There are no participants.")
        else:
            for participant in self.participants:
                participant.show_details()

    def book_ticket(self, event_id, participant_id):
        selected_event = None
        selected_participant = None

        for event in self.events:
            if event.event_id == event_id:
                selected_event = event

        for participant in self.participants:
            if participant.participant_id == participant_id:
                selected_participant = participant

        if selected_event is None:
            raise ValueError("Event ID does not exist.")

        if selected_participant is None:
            raise ValueError("Participant ID does not exist.")

        if not selected_event.book_ticket():
            raise ValueError("This event is full.")

        booking_id = str(len(self.bookings) + 1)
        booking = Booking(
            booking_id, event_id, participant_id, selected_event.price
        )
        self.bookings.append(booking)
        self.save_data()
        return booking

    def cancel_booking(self, booking_id):
        for booking in self.bookings:
            if booking.booking_id == booking_id and booking.is_active():
                booking.cancel()

                for event in self.events:
                    if event.event_id == booking.event_id:
                        event.cancel_ticket()

                self.save_data()
                return True

        return False

    def show_bookings(self):
        if len(self.bookings) == 0:
            print("There are no bookings.")
        else:
            for booking in self.bookings:
                booking.show_details()

    def save_data(self):
        with open("data/events.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "id", "name", "date", "venue", "capacity",
                "price", "booked_tickets"
            ])

            for event in self.events:
                writer.writerow([
                    event.event_id, event.name, event.date, event.venue,
                    event.capacity, event.price, event.booked_tickets
                ])

        with open("data/participants.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["id", "name", "email"])

            for participant in self.participants:
                writer.writerow(participant.get_data())

        with open("data/bookings.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "id", "event_id", "participant_id", "price", "status"
            ])

            for booking in self.bookings:
                writer.writerow(booking.get_data())

    def load_data(self):
        if os.path.exists("data/events.csv"):
            with open("data/events.csv", "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)

                for row in reader:
                    event = Event(
                        row[0], row[1], row[2], row[3],
                        int(row[4]), float(row[5])
                    )
                    event.booked_tickets = int(row[6])
                    self.events.append(event)

        if os.path.exists("data/participants.csv"):
            with open("data/participants.csv", "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)

                for row in reader:
                    participant = Participant(row[0], row[1], row[2])
                    self.participants.append(participant)

        if os.path.exists("data/bookings.csv"):
            with open("data/bookings.csv", "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)

                for row in reader:
                    booking = Booking(
                        row[0], row[1], row[2], float(row[3])
                    )
                    booking.status = row[4]
                    self.bookings.append(booking)

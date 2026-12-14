
class Booking:
    def __init__(self, booking_id, event_id, participant_id, price):
        self.booking_id = booking_id
        self.event_id = event_id
        self.participant_id = participant_id
        self.price = price
        self.status = "Confirmed"

    def cancel(self):
        if self.status == "Confirmed":
            self.status = "Cancelled"
            return True
        return False

    def is_active(self):
        return self.status == "Confirmed"

    def show_details(self):
        print("Booking ID: ", self.booking_id)
        print("Event ID: ", self.event_id)
        print("Participant ID: ", self.participant_id)
        print("Price: ", self.price)
        print("Status: ", self.status)

    def get_data(self):
        return [
            self.booking_id,
            self.event_id,
            self.participant_id,
            self.price,
            self.status
        ]


class Event:
    def __init__(self, event_id, name, date, venue, capacity, price):
        self.event_id = event_id
        self.name = name
        self.date = date
        self.venue = venue
        self.capacity = capacity
        self.price = price
        self.booked_tickets = 0

    def has_space(self):
        return self.booked_tickets < self.capacity

    def book_ticket(self):
        if self.has_space():
            self.booked_tickets += 1
            return True
        return False

    def cancel_ticket(self):
        if self.booked_tickets > 0:
            self.booked_tickets -= 1

    def show_details(self):
        available = self.capacity - self.booked_tickets
        print(
            self.event_id, self.name, self.date, self.venue,
            "Available:", available, "Price: €", self.price
        )

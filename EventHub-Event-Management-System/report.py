
class Report:
    def __init__(self, manager):
        self.manager = manager

    def count_events(self):
        return len(self.manager.events)

    def count_participants(self):
        return len(self.manager.participants)

    def count_bookings(self):
        total = 0

        for booking in self.manager.bookings:
            if booking.is_active():
                total += 1

        return total

    def calculate_revenue(self):
        total = 0

        for booking in self.manager.bookings:
            if booking.is_active():
                total += booking.price

        return total

    def show_report(self):
        print("\nXXXXXX EVENT REPORT XXXXXX")
        print("Events:", self.count_events())
        print("Participants:", self.count_participants())
        print("Active bookings:", self.count_bookings())
        print("Revenue: €", self.calculate_revenue())

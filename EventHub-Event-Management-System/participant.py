
class Participant:
    def __init__(self, participant_id, name, email):
        self.participant_id = participant_id
        self.name = name
        self.email = email

    def change_name(self, new_name):
        if new_name.strip() == "":
            return False
        self.name = new_name
        return True

    def change_email(self, new_email):
        if "@" not in new_email or "." not in new_email:
            return False
        self.email = new_email
        return True

    def show_details(self):
        print(self.participant_id, self.name, self.email)

    def get_data(self):
        return [self.participant_id, self.name, self.email]

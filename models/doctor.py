"""Doctor model: another Person subclass for hierarchical inheritance."""
from models.person import Person


class Doctor(Person):
    def __init__(self, first_name, last_name, specialty):
        super().__init__(first_name, last_name)
        self.specialty = specialty

    def get_role(self):
        return "Doctor"

    def get_summary(self):
        return f"Dr. {self.full_name} — {self.specialty}"

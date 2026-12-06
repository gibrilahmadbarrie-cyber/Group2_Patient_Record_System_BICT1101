"""Simple appointment model used to demonstrate a domain object."""
class Appointment:
    appointment_count = 0

    def __init__(self, patient_name, doctor_name, appointment_date, reason):
        self.patient_name = patient_name
        self.doctor_name = doctor_name
        self.appointment_date = appointment_date
        self.reason = reason
        Appointment.appointment_count += 1

    def description(self):
        return (f"{self.appointment_date}: {self.patient_name} with "
                f"{self.doctor_name} ({self.reason})")

    @classmethod
    def total_created(cls):
        return cls.appointment_count

    @staticmethod
    def is_valid_reason(reason):
        return bool(reason and reason.strip())

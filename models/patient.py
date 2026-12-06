"""Patient model demonstrating inheritance and encapsulation."""
from models.person import Person


class Patient(Person):
    def __init__(self, first_name, last_name, gender, date_of_birth,
                 phone="", address="", medical_condition=""):
        super().__init__(first_name, last_name)
        self.__gender = gender
        self.__date_of_birth = date_of_birth
        self.__phone = phone.strip()
        self.__address = address.strip()
        self.__medical_condition = medical_condition.strip()

    @property
    def gender(self):
        return self.__gender

    @gender.setter
    def gender(self, value):
        if value not in ("Male", "Female", "Other"):
            raise ValueError("Select Male, Female or Other.")
        self.__gender = value

    @property
    def date_of_birth(self):
        return self.__date_of_birth

    @property
    def phone(self):
        return self.__phone

    @property
    def address(self):
        return self.__address

    @property
    def medical_condition(self):
        return self.__medical_condition

    def get_role(self):
        return "Patient"

    def get_summary(self):
        return f"{self.full_name} — {self.gender}, DOB: {self.date_of_birth}"

"""Abstract base class shared by people in the system."""
from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, first_name, last_name):
        self.__first_name = first_name.strip()
        self.__last_name = last_name.strip()

    @property
    def first_name(self):
        return self.__first_name

    @first_name.setter
    def first_name(self, value):
        if not value or not value.strip():
            raise ValueError("First name cannot be empty.")
        self.__first_name = value.strip()

    @property
    def last_name(self):
        return self.__last_name

    @last_name.setter
    def last_name(self, value):
        if not value or not value.strip():
            raise ValueError("Last name cannot be empty.")
        self.__last_name = value.strip()

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @abstractmethod
    def get_role(self):
        """Return the type of person represented by the object."""
        raise NotImplementedError

    @abstractmethod
    def get_summary(self):
        """Return a short description of the person."""
        raise NotImplementedError

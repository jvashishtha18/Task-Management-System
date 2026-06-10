from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self,person_id, name, phone):
        self.__person_id = person_id
        self.__name = name
        self.__phone = phone
    
    @property
    def name(self):
        return self.__name

    @property
    def person_id(self):
        return self.__person_id
    
    @property
    def phone(self):
        return self._phone

    # @abstractmethod
    # def display(self):
    #     pass
    @abstractmethod
    def to_dict(self):
        pass


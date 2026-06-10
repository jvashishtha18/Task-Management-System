from abc import ABC, abstractmethod

class Repository(ABC):

    @abstractmethod
    def add(self, obj):
        pass

    @abstractmethod
    def get_by_id(self, id):
        pass
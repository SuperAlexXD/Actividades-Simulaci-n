from abc import ABC, abstractmethod

class StatTest(ABC):
    @abstractmethod
    def compare(self, data_py, data_java):
        pass
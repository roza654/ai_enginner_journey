from abc import abstractmethod, ABC

class vehicle(ABC):
    @abstractmethod
    def engine(self):
        pass
class car(vehicle):
    def engine(self):
        print("how car engine works")
class bike(vehicle):
    def engine(self):
        print("how bike engine works")
c1=vehicle()
c1.engine() 
b1=bike()
b1.engine() 

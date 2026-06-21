from abc import ABC,abstractmethod
class abs_class(ABC):
    def print(self,x):
        print("pass value", x)

    @abstractmethod
    def task(self):
        print("WE ARE AN ABSTRACT CLASSXXXXXXXX")

class test_class(abs_class):
    def task(self):
        print("WE ARE IN TEST CLASSXXXXXXX")
    
obj_ayke = test_class()
obj_ayke.task()
obj_ayke.print(100)

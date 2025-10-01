from abc import ABC,abstractmethod
class abcclass(ABC):
    def num(self,x):
        print("passed value:",x)
    @abstractmethod
    def task(self):
        print("we are inside abc class task")
class test__classabc(abcclass):
    def task(self):
        print("we are inside test_class task")
test_obj = test__classabc()
test_obj.task() 
test_obj.num(100)
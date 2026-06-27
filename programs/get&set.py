# annotation programming is a programming paradigm that uses annotations to provide additional information about the code.
class profile:
    def __init__(self,name,__marks):
        self.name=name
        self.__marks=__marks
    @property
    def marks(self):
        return self.__marks
    @marks.setter
    def marks(self,new_marks):
        if new_marks<0 or new_marks>100:
            print("invalid marks")
        else:
            self.__marks=new_marks
p1=profile("roza",90)
print(p1.marks)
p1.marks=10000
print(p1.marks)
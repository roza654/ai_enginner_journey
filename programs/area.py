class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width
    def perimeter(self):
        return 2*(self.length+self.width)
    def display(self):
        print(f"area:{self.area()},perimeter:{self.perimeter()}")
r1=Rectangle(5,10)
r2=Rectangle(1,2)
r1.display()
r2.display()


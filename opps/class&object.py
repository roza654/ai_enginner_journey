# class Car:
#     # variable
#     wheels=4
#     def __init__(self,model,color):
#         self.model=model
#         self.color=color
#     def display(self):
#         print("model:",self.model)
#         print("color:",self.color)
# car1=Car("BMW","Black")   
# car1.display()
class person:
    # variable
    legs=2
    eyes=2
    def __init__(self,name,gender,age):
        self.name=name
        self.gender=gender
        self.age=age
    def display(self):
        print(f"name:{self.name},gender:{self.gender},age:{self.age}")

    # def work(self):
    #     print("software engineer")
person1=person("roza","f",22)
person1.display()
# person1.work()

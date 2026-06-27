# class BankAcount:
#     def __init__(self,number,balance):
#         self.number=number
#         self.__balance=balance 
#     def getbalance(self):
#         return self.__balance
#     def deposit(self,amount):
#         self.__balance+=amount
#     def withdraw(self,amount):
#         if amount>self.__balance:
#             print("insufficient balance")
#         else:
#             self.__balance-=amount
# acc1=BankAcount(123456,1000)
# acc1.deposit(500)
# print(acc1.getbalance())
# acc1.withdraw(200)
# print(acc1.getbalance())
class Profile:
    def __init__(self,name,password):
        self.__name=name
        self.__password=password
    def getname(self):
        return self.__name
    def setpassword(self,new_password):
        self.__password=new_password
        print("password updated successfully")
p1=Profile("roza","1234")
# name update not possible because name is private variable and there is no setter method for name to update name
name="shekhroja"
print(p1.getname())
# password update possible because password is private variable and there is setter method for password but cant be seen 
new_password="5678"
print(p1.setpassword(new_password))

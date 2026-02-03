# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.__age=age
#     def get_age(self):
#         return self.__age
#     def set_age(self,value):
#         if value<0 or value>120:
#             print('Вік некоректний')
#         else:
#             self.__age=value
# p=Person("dada",18)
# p.age=-100
# print(p.age)
# p._age=-100
# print(p._age)
# p.__age=-100
# print(p.get_age())
# p.set_age(100)
# print(p.get_age())

# class Person:
#     def __init__(self,age):
#         self.__age=age
#     @property
#     def age(self):
#         return self.__age
#     @age.setter
#     def age(self,value):
#         if value<0 or value>120:
#             print('Вік некоректний')
#         else:
#             self.__age=value
# p=Person(25)
# print(p.age)
# p.age=111
# print(p.age)
# class BankAccount:
#     def __init__(self,owner,balance):
#         self.owner=owner
#         self.__balance=balance
#     @property
#     def balance(self):
#         return self.__balance
#     def deposit(self,amount):
#         if amount<=0:
#             raise ValueError("Сума внеску повинна бути додатньою")
#         self.__balance+=amount
#     def withdraw(self,amount):
#         if amount>self.__balance:
#             raise ValueError("Недостатньо коштив на рахунку")
#         self.__balance-=amount
# account=BankAccount("Ivan",1000)
# account.__balance=5000
# print(account.__balance)
# print(account.balance)
# print(account.balance)
# account.deposit(-500)
# print(account.balance)
# account.withdraw(2500)


# class User:
#     def __init__(self,balance):
#         self.__balance=balance
#     @property
#     def balance(self):
#         return self.__balance
#     @balance.setter
#     def balance(self,value):
#         if value<0:
#             raise ValueError('Лише більше нуля')
#         else:
#             self.__balance=value
# p=User(25)
# print(p.balance)
# p.balance=111
# print(p.balance)


# class Person:
#     def __init__(self,age):
#         self.__age=age
#     @property
#     def age(self):
#         return self.__age
#     @age.setter
#     def age(self,value):
#         if value<0 or value>120:
#             raise ValueError('Вік некоректний')
#         else:
#             self.__age=value
# p=Person(67)
# print(p.age)
# p.age=52
# print(p.age)

# class Thermometer:
#     def __init__(self,temperature):
#         self.__temperature=temperature
#     @property
#     def temperature(self):
#         return self.__temperature
#     @temperature.setter
#     def temperature(self,value):
#         if value<-50 or value>50:
#             raise ValueError('Температура некоректна')
#         else:
#             self.__temperature=value
# p=Thermometer(26)
# print(p.temperature)
# p.temperature=28
# print(p.temperature)



class Product:
    def __init__(self,price):
        self.__price=price
    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self,value):
        if value<0:
            raise ValueError('ціна не може бути від’ємною')
        else:
            self.__price=value
p=Product(26)
print(p.price)
p.price=12
print(p.price)

class Car:
    def __init__(self,speed):
        self.__speed=speed
    @property
    def speed(self):
        return self.__speed
    @speed.setter
    def speed(self,value):
        if value<=200:
            raise ValueError('Завелика швидкість')
        else:
            self.__speed=value
p=Car(110)
print(p.speed)

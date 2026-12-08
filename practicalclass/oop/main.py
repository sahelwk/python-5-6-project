# class Car:
#     def __init__(self, name, model):
#         self.name = name
#         self.model = model
#         self.speed = 0
#     def accelerate(self):
#         self.speed += 5
#         print(f"Accelerating... {self.name} {self.model} Current speed: {self.speed} km/h")

#     def brake(self):
#         self.speed -= 5
#         self.speed = max(self.speed, 0)
#         print(f"Braking... {self.name} {self.model} Current speed: {self.speed} km/h")
# my_car1 = Car("Toyota", "Camry")
# my_car2 = Car("Honda", "Civic")
# my_car1.accelerate()
# my_car1.brake()
# my_car2.accelerate()
# my_car2.brake()


# oop four property : Encapsulation ,inheritance ,  polymorphism ,abstraction
# capsole :

# public : every where can access it , protected : only in that method and its child methods can access it  , private  : only in this method can be accessed

# encapsulation
# class BankAccount:
#     def __init__(self, initial_balance=0):
#         if initial_balance < 0:
#             raise ValueError("Initial balance cannot be negative")
#         self._balance = initial_balance

#     def deposit(self, amount):
#         if amount <= 0:
#             print("Deposit amount must be positive")
#             return
#         self._balance += amount

#     def withdraw(self, amount):
#         if amount <= 0:
#             print("Withdrawal amount must be positive")
#         elif amount > self._balance:
#             print("Insufficient balance")
#         else:
#             self._balance -= amount

#     @property
#     def balance(self):
#         return self._balance


# account = BankAccount(1000)
# account.deposit(500)
# print(account.balance)  # 1500
# account.withdraw(1500)
# print(account.balance)  # 0


# Accessing the balance attribute through a method


# inherithance
# class Person:
#     def show(self):
#         print("show")

# class Teacher(Person):
#     def show(self):
#         super().show()
#         print("Teacher")


# teacher = Teacher()


# teacher.show()
# class Dog:
#     def make_sound(self):
#         print("Woof! Woof!")


# class Cat:
#     def make_sound(self):
#         print("Meow! Meow!")


# class Cow:
#     def make_sound(self):
#         print("Moo! Moo!")


# dog = Dog()
# cat = Cat()
# cow = Cow()

# dog.make_sound()
# cat.make_sound()
# cow.make_sound()

# class Engine:

#     def start(self):
#         print("Engine started")
# class wheel:
#     def rotate(self):
#         print("wheel rotating")
# class Go:
#     def __init__(self):
#         self.wheel = wheel()
#     def go(self):
#         print("going ....")
# class Car:
#     def __init__(self):
#         self.engine = Engine()
#         self.go = Go()


# car = Car()
# car.engine.start()
# car.go.go()
# go = Go()
# go.wheel.rotate()


from abc import ABC, abstractmethod


class Animal(ABC):
    @absractmehtod
    def sound(self):
        pass


class Dog(Aminal):
    def sound(self):
        print("brack!")


class Cat(Animal):
    def sound(self):
        print("mow!")


dog = Dog()
dog.sound()

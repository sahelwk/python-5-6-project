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


class BankAccount:
    def __init__(self, initial_balance):
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
        else: 
            print("insufficient balance")

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)
account.deposit(500)
print(account.get_balance())
account.withdraw(1500)
print(account.get_balance())

# Accessing the balance attribute through a method

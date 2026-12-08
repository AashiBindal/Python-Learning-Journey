# abstraction 
  #Abstraction is an OOP concept that hides implementation details and shows only the essential features to the user.
  #In simple words: It tells us what an object does, not how it does it.



from abc import ABC , abstractmethod   # @abstractmethod = Makes a method compulsory for child classes.
class BankApp(ABC) :   # ABC = Abstract Base Class
    def database(self):
        print("connected to database")

    @abstractmethod
    def security(self):
        pass   

    @abstractmethod
    def display(self):
            pass


class MobileApp(BankApp):

    def Mobile_login(self):
        print("login into mobile ")

    def security(self):
        print("mobile security")

    def display(self):
         print("display")    


mob = MobileApp()

print(mob.security())

# we can not create an object of abstract class 
  #Because an abstract class may contain incomplete methods.
  # Its child class must implement all inherited abstract methods before its object can be created.

 #  obj = BankApp() -> its not possible 

#-----------------------------------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------------------------------

#"Abstraction is an OOP concept that hides 
# implementation details and shows only essential 
# functionalities. For example, in an ATM system,
#  users can withdraw money and check their balance without 
# knowing the internal working of the banking system. In Python,
#  abstraction is implemented using ABC and abstract methods."
                      
from abc import ABC, abstractmethod

# Abstract class
class ATM(ABC):

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def check_balance(self):
        pass


# Child class
class SBI(ATM):

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful!")
            print("Remaining balance:", self.balance)
        else:
            print("Insufficient balance!")

    def check_balance(self):
        print("Your balance is:", self.balance)


# Creating object
atm = SBI(10000)

atm.check_balance()
atm.withdraw(2000)
atm.check_balance()














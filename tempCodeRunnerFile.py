# abstraction 

from abc import ABC , abstractmethod
class BankApp(ABC) :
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
obj = BankApp()



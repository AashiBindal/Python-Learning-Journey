class phone :
     def __init__(self,price,brand,camera):
          print("inside phone constructor")
          self.__price = price
          self.brand = brand 
          self.camera = camera 

     def buy(self):
          print("buying a phone")

class SmartPhone(phone):
     def buy(self):
          print("buying a smartphone") 

s = SmartPhone(20000, 'apple' , 123)
s.buy()       
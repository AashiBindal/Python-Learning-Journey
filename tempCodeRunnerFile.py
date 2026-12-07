class Phone :
     def __init__(self,price , brand , camera):
          print("inside phone constructor")
          self.__price = price 
          self.brand =   brand 
          self.camera =  camera

class SmartPhone (Phone):
     def __init__(self,price , brand , camera , os , ram):
          super().__init__(price , brand , camera )
          self.os = os
          self.ram = ram
          print("inside smartphone constructor")

s = SmartPhone(20000,'samsung ' , 12 , 'android ' , 2)

print(s.os)
print(s.brand )


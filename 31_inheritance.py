# class relationships                                                                             
  # aggregation                                                            
  # inheritance                                                
                                                                  
# aggregation -> has-a relationship             
# Rhombus/diamond Symbol can show aggregation between two tables                              
  # one class owns the other class       
  # ex :  The restaurant has a menu.                                                   
class Customer :                                                       
    def __init__(self,name , gender , address):                                                
        self.name = name                                                     
        self.gender = gender                                            
        self.address = address      
                                                                                                     
    def print_address(self):
         print(self.address.get_city() , self.address.pin , self.address.state )
                                                                                                                  
    def edit_profile(self,new_name , new_city , new_pin , new_state):
         self.name = new_name
         self.address.edit_address(new_city , new_pin , new_state)
                                                                                               
                                    
class Address :                                                
       def __init__( self, city , pin,state):                  
            self.__city = city                           
            self.pin = pin                                                  
            self.state = state          
                                                                                                     
       def  get_city(self):
            return self.__city  
                                                                                                   
       def edit_address(self,new_city,new_pin , new_state):
            self.__city = new_city
            self.pin = new_pin
            self.state = new_state                                                       
                                                                            
add1 = Address('indore', 452010 , 'madhya pradesh')                        
cust = Customer('aashi','female',add1)                      
                                                                                                                                            
cust.print_address()

cust.edit_profile('Ashi','mumbaii', 462001 , 'maharashtra')                                            
cust.print_address()                          
                               

#--------------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------------

                             
#  Inheritance  
# The triangle/arrow symbol can show inheritance between two tables. 
# Arrowhead shows parent class.                        

# parent
class User :
     def __init__(self):
          self.name = 'aashi'

     def login(self):
          print('user logged in')

# child 
class Student(User):
   #  def __init__(self):        # child class constructor will override the parent class constructor thats why we are not able to access the parent class attributes
    #      self.roll_no = 1004 

     def enroll(self):
          print("enroll into the courses")           

#class Teacher(User,Student):
#    pass 

u = User()      
s = Student()    
print(s.name)                  

s.login()       
s.enroll()   
 
#--------------------------------------------------------------------------------------------------

# whats gets inherited ?
  # constructor
  # non private aattributes
  # non private methods

# constructor example 1

class phone : 
     def __init__(self,price,brand,camera):
          print("inside phone constructor")
          self.price = price
          self.brand = brand
          self.camera= camera 

     def buy(self):
          print("buying a phone !!")

class SmartPhone(phone):
     pass 

s=SmartPhone(20000,'apple',13)
s.buy()


#--------------------------------------------------------------------------------------------------


# constructor example 2

class phone :
     def __init__(self,price,brand,camera):
          print("inside phone constructor")
          self.price = price
          self.brand = brand
          self.camera= camera 

     def buy(self):
          print("buying a phone !!")

class SmartPhone(phone): 
     def __init__(self,os,ram):  # khud ka constructor hai to parent ka consttructor call hoga hi naiii , parent ka constructor call hoga nai toh uske attributes bhi access nai honge 
          self.os = os
          self.ram = ram
          print("inside smartphone constructor")

     def buy(self):
          print("buying a smartphone !!")


s = SmartPhone('android', 2)
s.buy()

 # s.brand # ye access nai hoga kyuki parent ka constructor call nai hua hai , isliye parent ke attributes bhi access nai honge


#--------------------------------------------------------------------------------------------------

# child can't access private members of the parent class

class phone :
     def __init__(self,price,brand , camera):
          print("inside phone constructor")
          self.__price = price
          self.brand = brand
          self.camera= camera
     # getter 
     def show(self):
          print(self.__price)

class SmartPhone(phone):
     def check(self):
          print(self.__price) 

s = SmartPhone(20000,'apple',13)
print(s.brand)
#print(s.check()) # __price is private member of the parent class so child class can't access it
print(s.show())


#--------------------------------------------------------------------------------------------------


class Parent :

     def __init__(self,num):
          self.__num = num
     # getter method 
     def get_num(self):
          return self.__num     

class child(Parent):

     def show(self):
          print("this is in child class")

son = child(100)
print(son.get_num())
son.show()          


#--------------------------------------------------------------------------------------------------------

class Parent :

     def __init__(self,num):
          self.__num = num
     # getter method 
     def get_num(self):
          return self.__num     

class child(Parent):

     def __init__(self,val, num):
          self.__val = val 
        
     def get_val(self):
          return self.__val

son = child(100,10)
print("parent : Num " ,son.get_num())
print("child : Val  : " , son.get_val())
       
#--------------------------------------------------------------------------------------------------------


class A :
     def __init__(self):
          self.var1 = 100

     def display1(self , var1):   #  here var1 is not equal to self.var1
          print("class A :" , self.var1)

class B(A):
     def display2(self,var1):
          print("class B : " , self.var1)               

obj = B()
obj.display1(200)

# output : 100 

#--------------------------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------------------------
                                                                                          
                                                                
#  METHOD OVERRIDING                                             
                                                                      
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
                                                                            
                                                                               
#--------------------------------------------------------------------------------------------------------


# SUPER KEYWORD 

class Phone :
     def __init__(self,price , brand , camera):
          print("inside phone constructor")
          self.price = price
          self.brand = brand
          self.camera = camera 

     def buy(self):
          print ("buying a phone ")

class SmartPhone(Phone):
     def buy(self):
          print("buying a smartphone")
          super().buy()

s = SmartPhone(20000,'apple',14)

s.buy()


#---------------------------------------------------------------------------------


# super -> Constructor (jab dono constructor call krna ho )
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

#---------------------------------------------------------------------------------


# use super outside the class 

class Phone :
     def __init__(self,price , brand , camera):
          print("inside phone constructor")
          self.price = price
          self.brand = brand
          self.camera = camera 

     def buy(self):
          print ("buying a phone ")

class SmartPhone(Phone):
     def buy(self):
          print("buying a smartphone")
          

s = SmartPhone(20000,'apple',14)

 # super().buy()
# it will not work (child class ke ander hi super koo use krna haii )


#---------------------------------------------------------------------------------

# can super access parent class data ?


class Phone :
     def __init__(self,price , brand , camera):
          print("inside phone constructor")
          self.price = price
          self.brand = brand
          self.camera = camera 

     def buy(self):
          print ("buying a phone ")

class SmartPhone(Phone):
     def buy(self):
          print("buying a smartphone")
          print(super().brand)
          

s = SmartPhone(20000,'apple',14)


#------------------------------------------------------------------------------------------------------

# inheritence summary 

# A class can inherit from another class.
# Inheritance improves code reuse. 
# Constructor, attributes, and methods get inherited by the child class. 
# The parent has no access to the child class. 
# Private properties of a parent are not accessible directly in a child class. 
# A child class can override the attributes or methods. This is called method overriding. 
# `super()` is an inbuilt function which is used to invoke the parent class methods and constructor. 
 

#-------------------------------------------------------------------------------------------------------

# questions

class Parent:

    def __init__(self,num):
      self.__num=num

    def get_num(self):
      return self.__num

class Child(Parent):
  
    def __init__(self,num,val):
      super().__init__(num)
      self.__val=val

    def get_val(self):
      return self.__val
      
son=Child(100,200)
print(son.get_num())
print(son.get_val())

#------------------------------------------------------------------------------------

class Parent:
    def __init__(self):
        self.num=100

class Child(Parent):

    def __init__(self):
        super().__init__()
        self.var=200
        
    def show(self):
        print(self.num)
        print(self.var)

son=Child()
son.show()


#-----------------------------------------------------------------------------------


class Parent:
    def __init__(self):
        self.__num=100

    def show(self):
        print("Parent:",self.__num)

class Child(Parent):
    def __init__(self):
        super().__init__()
        self.__var=10

    def show(self):
        print("Child:",self.__var)

obj=Child()
obj.show()


#---------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------

#Types of Inheritance

     #Single Inheritance
     #Multilevel Inheritance
     #Hierarchical Inheritance
     #Multiple Inheritance(Diamond Problem)
     #Hybrid Inheritance


# single inheritance 

class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class SmartPhone(Phone):
    pass

SmartPhone(1000,"Apple","13px").buy()

#--------------------------------------------------

# Multilevel inheritance 

class Product :
     def review(self):
          print("product customer review")
class Phone(Product):
     def __init__(self,price,brand,camera):
          print("inside phone constructor")
          self.__price = price
          self.brand = brand 
          self.camera = camera
     def buy (self):
          print("buying a phone")
class SmartPhone(Phone):
     pass 

s = SmartPhone(200000,'apple' , 14 )
s.buy()
s.review()

#---------------------------------------------------

# Hierarchical Inheritance

class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class SmartPhone(Phone):
    pass

class FeaturePhone(Phone):
    pass

SmartPhone(1000,"Apple","13px").buy()
FeaturePhone(10,"Lava","1px").buy()

#--------------------------------------------------

# Multiple
class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class Product:
    def review(self):
        print ("Customer review")

class SmartPhone(Phone, Product):
    pass

s=SmartPhone(20000, "Apple", 12)

s.buy()
s.review()

#--------------------------------------------------

class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    def buy(self):
        print ("Buying a phone")

class Product:

    def buy(self):
             print ("product buy method")   

class SmartPhone( Product, Phone): #method resolution order(jiska name phle hai vo call ho jyga)
    pass

s=SmartPhone(20000, "Apple", 12)

s.buy()

#--------------------------------------------------------------------------------------------------------

class A :
     def m1(self):
          return 20
class B :
     def m1(self):
          return 30
     def m2(self):
          return 40

class c(B):
     def m2(self):
          return 20
obj1 = A()
obj2 = B()
obj3 = c()
print(obj1.m1() + obj3.m1 () + obj3.m2())               

#---------------------------------------------------------------------------

class A:
     def m1(self):
          return 20

class b(A):
     def m1(self):
          val = super().m1()+30
          return val

class c(b):
     def m1(self):
          val = self.m1()+20 # working like a infinite loop
          return val

obj = c()
print(obj.m1())        # recurssion (error show hojyga)        

#------------------------------------------------------------


































































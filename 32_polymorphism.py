# Polymorphism 

# Polymorphism means one name, many forms. It allows the same function, method, 
# or operator to behave differently depending on the object or arguments.

    # Method overriding,
    # method overloading, 
    # operator overloading 


# method overloading : "Method overloading means having multiple methods with the same name but different parameters. 
#                        Python does not support traditional method overloading,
#                        but we can achieve similar functionality using default arguments and *args."

#Method Overloading = Compile-time polymorphism (traditional OOP languages).

class Shape :
    def area(self,radius):
        return 3.14*radius*radius

    def area(self,l,b):
        return l*b

s = Shape
s.area(2)
s.area(2,3)     # shows error
# In Python, method overloading does not work directly. 

#--------------------------------
# another method to implementing method overloading 
class Shape :
    def area(self,a,b=0):
        if b==0:
            return 3.14*a*a
        else:
            return a*b

obj = Shape()
print(obj.area(1)) # here b==0
print(obj.area(3,2))       


#---------------------------------

# using default arguments
class Calculator:

    def add(self, a, b=0, c=0):
        return a + b + c

obj = Calculator()

print(obj.add(10, 20))
print(obj.add(10, 20, 30))
print(obj.add(10))

#---------------------------------

#using *args
class Calculator:

    def add(self, *args):
        return sum(args)

obj = Calculator()

print(obj.add(10, 20))
print(obj.add(10, 20, 30))
print(obj.add(5, 10, 15, 20))



#----------------------------------------------------------

# operator overloading

#concatenation 
print('hello' + 'world')
# Adition 
print(3+9)
# Merging 
print([1,2,3]+[4,5])

#Same operator, but depending on the input, the output will change. 

#Operator Overloading means giving a special meaning to an existing operator (+, -, *, /, etc.) when it is used with user-defined objects.
#In Python, operator overloading is achieved using special methods (Magic Methods / Dunder Methods).

#----------------------------------------


class Student:
    def __init__(self, marks):
        self.marks = marks

    def __add__(self, other):
        return self.marks + other.marks


s1 = Student(80)
s2 = Student(90)

print(s1 + s2)


#-----------------------------------------

# Common Magic Methods

#Operator	Magic Method
#  +	   __add__()
#  -	   __sub__()
#  *	   __mul__()
#  /	   __truediv__()
#  ==	   __eq__()
#  <	   __lt__()
#  >	   __gt__()


#-----------------------------------------


class Number:
    def __init__(self, value):
        self.value = value

    def __mul__(self, other):
        return self.value * other.value

n1 = Number(5)
n2 = Number(4)

print(n1 * n2)


#-----------------------------------------




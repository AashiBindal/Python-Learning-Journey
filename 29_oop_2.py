# how object access attributes 

class Person :

    def __init__(self,name_input,country_input):
        self.name = name_input
        self.country = country_input

    def greet(self):
        if self.country =='india':
            print('namastee ! ' , self.name)
        else :
            print('hello !!', self.name )  

p = Person('aashi' , 'india')
a =p.country
print(a)
b =p.greet()
print(b)
c =p.name              
print(c)

#Attribute creation from outside of the class 
p.gender = 'female'
print(p.gender)

#----------------------------------------------------------------
#----------------------------------------------------------------


#Reference variables 

## Reference variables hold the objects. 
## We can create objects without a reference variable as well. 
## An object can have multiple different variables. 
## Assigning a new reference variable to an existing object does not create a new object. 

# Object without a reference 
class Person :

    def __init__(self):
        self.name = 'aashi'
        self.country = 'india'

p = Person() #Here, `p` is a reference to an object, not an object. 
print(id(p))
q = p
print(id(q))

# Change the attribute value with the help of the second object. 

print(p.name)
print(q.name)
q.name = 'nitish'
print(q.name)
print(p.name)

# pass by refrence 

class Person :

    def __init__(self,name,gender):
        self.name = name
        self.gender = gender

# outside the class -> function
def greet(person):
    print('hii my name is ' , person.name , 'and i am a ', person.gender)
    p1 = Person('nitish','male')
    return p1

p = Person('aashi','female')     
x = greet(p)
print(x.name)
print(x.gender)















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
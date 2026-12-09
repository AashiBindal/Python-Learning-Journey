
class Person :

    def __init__(self,name,age):
        self.name = name 
        self.age  = age 

    def display_info(self):
        print('hi my name is ',self.name , 'and i am ',self.age,' years old')     


p = Person('aashi' , 21)


# pickel dump
import pickle
with open('person.pk1' , 'wb') as f :
    pickle.dump(p,f)


# pickle load 

import pickle 
with open('person.pkl' , 'rb') as f :
    p = pickle.load(f)

p.display_info()    



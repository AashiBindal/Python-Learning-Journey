# file handling 
  # File Handling in Python is the process 
  # of creating, opening, reading, writing,
  #  updating, and deleting files

# It allows us to store data permanently so that 
  # it can be accessed even after the program ends.



#Types of data used for I/O:

    #Text - '12345' as a sequence of unicode chars
    # Binary - 12345 as a sequence of bytes of its binary equivalent

# Hence there are 2 file types to deal with

     #Text files - All program files are text files
     #Binary Files - Images,music,video,exe files


#  How File I/O is done in most programming languages

        # open a file
        # read/write data
        # close the file 


#----------------------------------------------------------------------------

# case 1 - if the file is not present 
f = open('sample.txt' , 'w')
f.write('good afternoon everyone ! ')
f.close()
#f.write('a')  -> since file is closed hence this will not work

# write multiple strings 
f = open('sample1.txt' , 'w')
f.write('hello everyone !!')
f.write('\n my name is aashi bindal ')
f.close()

#----------------------------------------------------------------------------

#case 2 - if the file is already present 
f = open('sample1.txt','w')
f.write('i am pursuing b.tech from acropolis ')
f.write('\nhere is my linkdin profile -> www.linkedin.com/in/aashi-bindal-298a65329')
f.close
# old content will replace with new content 

#----------------------------------------------------------------------------

# problem with w mode 
# introducing append mode
f = open('sample1.txt' ,'a' )
f.write('\nhere is my insta id -> ashi__05_')
f.close()
# 'a' dont replace old code , it will continue with old code

#------------------------------------------------------------------------------

# write multiple linesss

L = ['\nhello\n' , 'how are you\n' , 'i am fine\n'  ]

f = open('sample.txt' , 'a' )
f.writelines(L)
f.close()

#------------------------------------------------------------------------------

# reading from files 
# -> using read()

f = open('sample1.txt' , 'r')
s = f.read()
print(s)
f.close()


# reading upto n chars
f = open('sample1.txt' , 'r')
s = f.read(20)
print(s)
f.close()

#------------------------------------------------------------------------------

# readline() -> to read line by line

f = open('sample1.txt' , 'r')
print(f.readline())
print(f.readline())
f.close()

#------------------------------------------------------------------------------

# reading entire file content using readline 
f = open('sample1.txt' , 'r')
while True :
    data = f.readline()

    if data == '':
        break 
    else :
        print(data,end='')
f.close()

#------------------------------------------------------------------------------

# using context manager (with)

# It's a good idea to close a file after usage, as it will free up the resources. 
# If we don't close it, the garbage collector would close it. 
# With keyword, closes the file as soon as the usage is over. 

with open('sample1.txt' , 'a') as f:
    f.write('\nMy contact number :- 7225910911')

#  using WITH -> f.read() 
with open('sample1.txt' , 'r') as f:
    print(f.read())


# moving within a file -> 10 char then 10 char 
with open('sample1.txt' , 'r') as f:
    print(f.read(30))
    print(f.read(40))

#---------------------------


    # benefit -> to load a big file in memory 

big_L = ['hello everyone !\n ' for i in range (1000)]
with open('BigFile.txt' , 'w') as f :
    f.writelines(big_L)    

#---------------

with open('BigFile.txt' , 'r') as f:

    chunk_size = 200

    while len(f.read(chunk_size)) >0:
        print(f.read(chunk_size))
        f.read(chunk_size)

#------------------------------------------------------------------------------


# seek and tell function 

with open('sample.txt' , 'r') as f :
    print(f.read(15))
    print(f.tell())  # The tell() function returns the current position of the file pointer.

with open('sample.txt' , 'r') as f :
    print(f.read(15))
    print(f.tell())
    f.seek(0)        # The seek() function moves the file pointer to a specified position.
    print(f.read(20))

    
#------------------------------------------------------------------------------

# seek during write 

with open("sample.txt" , 'a') as f :
    f.write('hello')
    f.seek(0)
    f.write('x')

#--------------------------------------------------------------------------------

# Problem with working in text mode 

   # Can't work with binary files like images. 
   # Not good for other data types like `int`, `float`, `list`, and `tuples`. 


# working with binary file 
with open('images/photo.png' , 'rb') as f:  #rb : read binary
    with open('photo.png','wb') as wf:
        wf.write(f.read())

# working with other data types 
    # with open ('sample.txt', 'w' ) as f:
    # f.write(5)  :->  we can not write any other data type in write function also read(only string is allowed)

# --- This problem is solved using serialization and deserialization. 

#------------------------------------------------------------------------------------------------------------------------

# Serialization and deserialization 

# Serialization means the process of converting Python data types to JSON format. 
# Deserialization means the process of converting JSON to Python data types. 

# Serialization using the JSON module 

#list
import json
L = [1,2,3,4,5]
with open('demo.json','w') as f :
    json.dump(L,f)

#dict
import json
d = {
    'name' : 'aashi bindal',
    'age' : 20,
    'gender':'female'

}
with open('demo.json' , 'w') as f:
    json.dump(d,f,indent=4)

#  Deserialization 

import json
with open('demo.json' , 'r') as f:
    d = json.load(f)
    print(d)
    print(type(d))

# Deserialization and serialization with tuples 
import json 
t = (1,2,3,4,5)
with open('demo.json','w') as f :
    json.dump(t,f)
# tuples  always store in list 


#----------------------------------------------------

# Serialization and deserialization of a nested dictionary 
d = {
    'student' : ' aashi ',
    'marks ' : [90,99,89,98,88]

}
with open('demo.json' , 'w') as f:
    json.dump(d,f)

#----------------------------------------------------

# Serialization and deserialization of custom objects 


# Serialization
class Person :
    def __init__(self,fname,lname,age,gender):
        self.fname = fname 
        self.lname = lname 
        self.age   = age
        self.gender= gender

        # format to printed in 
        # -> AASHI BINDAL  age -> 20  GENDER -> female 

person = Person('AASHI',"BINDAL",20,"FEMALE")

# as a string 
import json

def show_object(person):
    if isinstance(person,Person):
        return "{} {}  age -> {}   gender -> {} ".format(person.fname,person.lname,person.age,person.gender)
    


with open('demo.json' , 'w') as f :
    json.dump(person,f,default = show_object)


# deserialization 
import json
with open('demo.json' , 'r') as f :
    print(json.load(f) )


#---------------------------------------------------------------------------------------------------------------------------


# PICKLING 

# Pickling is the process whereby a Python object hierarchy
#  is converted into a byte stream, 
# and unpickling is the inverse operation whereby a
#  byte stream ( from a binary file or bytes-like object ) 
# is converted back into an object hierarchy. 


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



# JSON versus pickle 
  # Pickle lets the user store data in binary format. JSON lets the user store data in a human-readable text format. 
  



























































































class User :
     def __init__(self):
          self.name = 'aashi'

     def login(self):
          print('user logged in')

# child 
class Student(User):
   #  def __init__(self):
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
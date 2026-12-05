# class relationships                                                                             
  # aggregation                                                            
  # inheritance                                                
                                                                  
# aggregation -> has-a relationship                                          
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
       def __init__(self,city , pin,state):                  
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

# parent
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
 
                 
                






             
                  
                               
                                 
                           
                             
                                    
                                                                          
                                         
                                                                                                                                                                                                                              
                                 
                                                     
                                  
                                                                                                        
                                      
                                                                                                 
                                       
                                                                                  
                                                                  
                       
                          



                                                                

                                                                                     

                                                  
                                                                                          
                                                  
                                                                                         
                                                           
                                                                                                                                                                                              

                                              
                                                                                                                                                
                                           
                                                                              
                                    
                                                                                                                                  
                                                                                                                                                                      
                              
                                                 
                                                                                               
                                                    




                                                               
                                                     
                                                                                         
                                  



                                                                                            
                                                                             
                                                                        
                                                    
                                          
                                                                                         
                                                                                                     



                                                                              
                            



































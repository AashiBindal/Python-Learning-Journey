# exception handling 

#  There are two stages where an error may happen in a program. 
   #  During compilation -> syntax error
   # . During execution ->  exceptions. 

# syntax error 
  #  Some things in a program are not written according to the program grammar. 
  #  An error is raised by the interpreter/compiler. 
  #  You can solve it by rectifying the program. 

# print 'hello world'   -> ()

# Other examples of syntax errors:
#  leaving symbols like colons and brackets
#  misspellings a keywords
#  incorrect indentations
#  empty if-else loops  class functions


# Index error 
  # The index error is thrown when trying to access an item at an invalid index. 
l = [1,2,3]
l[10] # IndexError: list index out of range


#---------------------------------------------------------------------------------------------------

# ModuleNotFoundError 
  # The module not found error is thrown when a module could not be found. 
# import mathh  # ModuleNotFoundError: No module named 'mathh'

#---------------------------------------------------------------------------------------------------

# Key error
#   The key error is thrown when a key is not found. 
d = {
    'name' : 'aashi'
}
d['age']  # KeyError: 'age'

#---------------------------------------------------------------------------------------------------

# Type error 
# The type error is thrown when an operation or function is applied to an object of an inappropriate type. 

1 + 'a'   # TypeError: unsupported operand type(s) for +: 'int' and 'str'

#---------------------------------------------------------------------------------------------------

# Value error 
# The `ValueError` is thrown when a function's argument is of an inappropriate type. 
int('a')  # ValueError: invalid literal for int() with base 10: 'a'

#---------------------------------------------------------------------------------------------------

# Name error 
#  The name error is thrown when an object could not be found. 

 # print(k)  # NameError: name 'k' is not defined

#---------------------------------------------------------------------------------------------------

#Attribute error 
l = [1,2,3,]
l.upper()  # AttributeError: 'list' object has no attribute 'upper'

#---------------------------------------------------------------------------------------------------
#---------------------------------------------------------------------------------------------------


# Exceptions 
  
  # If things go wrong during the execution of the program (runtime), it generally happens when something unforeseen has happened. 
     # Exceptions are raised by the Python runtime. 
     # What you have to tackle is on the fly. 


# Examples:
    # memory overflow, 
    # divide by zero, 
    # logical error, 
    # database error. 


# why is it important to handle exceptions 

# how to handle exceptions 

# -> try catch block 
























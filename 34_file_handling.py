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













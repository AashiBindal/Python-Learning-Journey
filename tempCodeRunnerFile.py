class Shape :
    def area(self,a,b=0):
        if b==0:
            return 3.14*a*a
        else:
            return a*b

obj = Shape()
print(obj.area(1))
print(obj.area(3,2))       


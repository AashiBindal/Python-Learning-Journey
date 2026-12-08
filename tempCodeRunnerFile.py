#---------------------------------------------------------------------------

class A:
     def m1(self):
          return 20

class b(A):
     def m1(self):
          val = super().m1()+30
          return val

class c(b):
     def m1(self):
          val = self.m1()+20
          return val

obj = c()
print(obj.m1())               

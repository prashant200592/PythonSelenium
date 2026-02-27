# Single inheritance:

# class A:
#     def m1(self):
#         print("This is m1 from class A...")
#
#
# class B(A):
#     def m2(self):
#         print("This is m2 from class B...")
#
#
# obj_a = A()
# obj_b = B()
#
# obj_a.m1()
# obj_b.m2()
# obj_b.m1()

##################################################
## Single inheritance Example2

# class A:
#     a, b = 10, 20
#
#     def m1(self):
#         print(self.a + self.b)
#
#
# class B(A):
#     x, y = 100, 200
#
#     def m2(self):
#         print(self.y - self.x)
#
#
# obj_a = A()
# obj_a.m1()
#
# obj_b = B()
# obj_b.m2()
# obj_b.m1()
# print(obj_b.y)

################################################
## multi-level inheritance

# class A:
#     a, b = 10, 20
#
#     def m1(self):
#         print(self.a + self.b)
#
#
# class B(A):
#     x, y = 100, 200
#
#     def m2(self):
#         print(self.y - self.x)
#
#
# class C(B):
#     l, m = 5, 10
#
#     def m3(self):
#         print(self.l * self.m)
#
#
# obj_a = A()
# obj_a.m1()
#
# obj_b = B()
# obj_b.m2()
# obj_b.m1()
# print(obj_b.y)
#
# obj_c = C()
# obj_c.m3()
# print(obj_c.a)

###############################################################

## Hierarchy inheritance >> 1 parent 2 childs
# class A:
#     a, b = 5, 10
#
#     def m1(self):
#         print(self.a * self.b)
#
#
# class B(A):
#     l, m = 15, 25
#
#     def m2(self):
#         print(self.l + self.m)
#
#
# class C(A):
#     x, y = 200, 100
#
#     def m3(self):
#         print(self.x - self.y)
#
#
# a = A()
# b = B()
# c = C()
#
# c.m1()
# b.m1()

###################################################################

## Multiple inheritance

# class A:
#     a, b = 5, 10
#
#     def m1(self):
#         print(self.a * self.b)
#
#
# class B:
#     l, m = 15, 25
#
#     def m2(self):
#         print(self.l + self.m)
#
#
# class C(A, B):
#     x, y = 200, 100
#
#     def m3(self):
#         print(self.x - self.y)
#
#
# a = A()
# b = B()
# c = C()
#
# c.m1()
# c.m2()

#################################################################################

## Calling parent class method using child class super().m1() >> Both classes have SAME "m1" method (OVERRIDING)

# class A:
#     def m1(self):
#         print("This is m1 method from class A...")
#
#
# class B(A):
#     def m1(self):
#         print("This is m1 method from class B...")
#         super().m1()                                      # super().m1()
#
#
# a = A()
# b = B()
# # a.m1()
# b.m1()

#############################################################################
## Accessing variables through child class

# class A:
#     a, b = 10, 20
#
#
# class B(A):
#     x, y = 15, 25
#
#     def m(self, l, m):
#         print(l + m)
#         print(self.x + self.y)
#         print(self.a + self.b)
#
#
# b = B()
# b.m(100, 200)

########################################################################
## OVERRIDING variables - E1
# class A:
#     a, b = 1, 2
#
#
# class B(A):
#     a, b = 100, 200
#
#     def m(self):
#         print(self.a + self.b)
#         print(super().a)
#
#
# b = B()
# b.m()

###########################################################################
## OVERRIDING variables - E2
# class A:
#     name = "Prashant"
#
#
# class B(A):
#     name = "Pansare"
#
#
# b = B()
# print(b.name)

#########################################################################
##  method overriding - Here - hierarchy  inheritance
# class Bank:
#     def roi(self):
#         return 0
#
#
# class XBank(Bank):
#     def roi(self):
#         return 10
#
#
# class YBank(Bank):
#     def roi(self):
#         return 12
#
#
# a = Bank()
# x = XBank()
# y = YBank()
#
# print(a.roi())
# print(x.roi())
# print(y.roi())

##################################################################################
## OVERLOADING - POLYMORPHISM - Shape >> Reachangle, square, circle     :E1
## One method have multiple methods
# class Human:
#     def sayhello(self, name=None):
#         if name is not None:
#             print("Hello ", name)
#         else:
#             print("Hello")
#
#
# o = Human()
# o.sayhello()
# o.sayhello("Prashant")

##################################################################################
## OVERLOADING - POLYMORPHISM - Shape >> Reachangle, square, circle     :E2
## One method have multiple methods
class Calculation:
    def add(self, a=0, b=0, c=0):
        print(a + b + c)


o = Calculation()
o.add()
o.add(1)
o.add(1, 2)
o.add(1, 2, 3)











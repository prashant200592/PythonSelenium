'''
print("Hello World!!!")
print("I am learning python...")

import keyword
print(keyword.kwlist)
# ['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del',
# 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal',
# 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']

# Data types

a = 10
b = 15.5
c = "Prashant"
d = 'xyz'
e = True
list = [1,2,"x","Python", 2.5]
tup = (22, 3, 4)

print(a,b,c,d,e,list,tup)
print(type(a),type(b),type(c),type(d),type(e),type(list),type(tup))


a = 10
b = 10.5
print(a,b)

a,b = b,a
print(a,b)

l=m=n=1
print(l,m,n)

x,y,z = 10, True, "P"
print(x,y,z)

if(a>b):
    print("a is bigger")
elif(b>a):
    print("b is bigger")
else:
    print("both are same")


del a
#print(a)




a = 5
b = 2
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)




a = 5
b = 10
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)
print(a!=b)
print(a==b)





a = True
b = False

print(a and b)
print(a or b)
print(not a)



print(10+10)
print(10.5 + 12.5)
print(10+20.5)
print(10+True)
print('Welcome'+' Python')
print(5+False)
print(True+False)
print(False-True)
print(True+True)
# print(10+' Welcome')
# print(True+'P')




# Formatting output
name = "Prashant"
age = 33
salary = 212500.5

print(name, age, salary)
print("Name is: ", name)
print("Age is: ", age)
print("Salary is: ", salary)

print("Name is:%s Age is:%d Salary is:%g "%(name,age,salary))
print("Name is:{} Age is:{} Salary is:{}".format(name,age,salary))
print("Name is:{} Age is:{} Salary is:{}".format(age,name,salary))



num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Addition is: ",num1+num2)





age = float(input("Enter your age: "))
print("Your age is: ",age)

if(age>=18):
    print("You are eligible for vote.")
else:
    print("You can vote after ",18-age,"years")



if 1:
    print("One")
else:
    print("Zero")


num = int(input("Enter any number: "))
if(num%2==0):
    print("Given number:%d is even number"%(num))
else:
    print("Given number: {} is odd number".format(num))



num = 10
print("Even number") if(num%2==0) else print("Odd number")




a = 20
{print("Hello"), print("Python")} if (a>=10) else {print("Hi"),print("JAVA")}



weekno = 4
if(weekno==1):
    print("Sunday")
elif(weekno==2):
    print("Monday")
elif(weekno==3):
    print("Tuesday")
elif(weekno==4):
    print("Wednesday")
elif(weekno==5):
    print("Thursday")
elif(weekno==6):
    print("Friday")
else:
    print("Saturday")



num1 = 100
print(type(num1))

num2 = 11.5
print(type(num2))

print(max(10,100,2,200.5))

print(min(1, -5, 100, 2))

print(max(10.5, 20.5,5.5))



s = "Welcome"
t = 'Python'
u = str("P")
v = str('Sal2015500')

name = str()
a = ""
b = ''

print(s,t,u,v,name,a,b)



str1 = "Welcome"
print(id(str1))
str1 = str1+" to Python!"
print(str1)
print(id(str1))

print(id('a'))



str = "Welcome"
print(str+" to Programmimg!!!")
print(str*10)


str = "Welcome"
print(str[1:3])
print(str[:6])
print(str[2:])
print(str[1:-1])
print(str[1:-2])



print(ord('A'))
print(chr(65))



print(max("abc"))
print(min("abc"))
print(len("abc"))



s = "Welcome"
print("come" in s)
print("lome" in s)

print("come" not in s)
print("lome" not in s)



print("tim"=="tie")
print("feed"<="feeder")
print("aaaaaaa"<"z")
print("an"<"aaconda")



s = "welcometopython"
print(s.isalpha())
print("2025".isdigit())
print("PYTHON".isupper())



s = "welcome to python"
print(s.endswith("thon"))
print(s.startswith("Wel"))
print(s.find("come"))
print(s.find("problem"))
print(s.count("P"))




s = "String in PYTHON"
s1 = s.capitalize()
print(s1)


print(s.title())

print(s.lower())

print("abc".upper())

print(s.swapcase())
print(s.replace("in","on"))



s = "Welcome"

for i in s:
    print(i)

for i in range(len(s)):
    print(i)




s = "Welcome"
rev_str = ""
for i in s:
    # print(rev_str)
    rev_str = i+rev_str

print(rev_str)



s = "Welcome"
rev_str = s[::-1]
print(rev_str)



list = []
print(list)
list.append(1)
print(list)
# list.extend(1)
print(list)



mylist1 = [10,20,30,40,50]
mylist2 = ["apple","banana","cherry"]
mylist3 = ["apple",10,"banana",20]
mylist4 = list()
mylist5 = []

print(mylist1,mylist2,mylist3,mylist4,mylist5)
print(mylist1)
print(mylist2)
print(mylist3)
print(mylist4)
print(mylist5)



mylist = ["apple","banana","cherry"]
print(mylist)
print(mylist[0])
print(mylist[2])
print(mylist[-1])

print(mylist[0:2])



mylist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(mylist)
print(mylist[2:5])
print(mylist[-1])
print(mylist[::-1])

list1 = list()
list1 = list1.extend(mylist)
print(list1)



mylist = ["apple","banana","cherry"]

if "apple" in mylist:
    print("Apple is present")
else:
    print("Add Apple in basket")




mylist = ["apple","banana","cherry"]

print("List contains items: ",len(mylist))



mylist = ["apple","banana","cherry"]
mylist.append("orange")
print(mylist)
mylist.insert(1,"kiwi")
print(mylist)
mylist.pop(0)
print(mylist)



mylist = ["apple","banana","cherry"]
del mylist[2]
print(mylist)



mylist = ["apple","banana","cherry"]
mylist.clear()
print(mylist)
# del mylist
print(mylist)



mylist1 = ["apple","banana","cherry"]
mylist2 = list(mylist1)
print(mylist1)
print(mylist2)



mylist1 = ["apple","banana","cherry"]
mylist2 = mylist1.copy()

print(mylist1)
print(mylist2)



mylist1 = ["apple","banana","cherry"]
mylist2 = ["a",'b',"c"]

mylist3 = mylist1 + mylist2
print(mylist3)



mylist1 = ["apple", "banana", "cherry"]
mylist2 = ["a", "b", "c"]

for i in mylist2:
    mylist1.append(i)

print(mylist1)



mylist1 = ["apple","cherry"]
mylist2 = [1, 2]

mylist1.extend(mylist2)

print(mylist1)



mytuple1 = (1, 2, 100, 'a', -1, 10.5, 1)
print(mytuple1)

mytuple2 = tuple()

print(mytuple2)

print(mytuple1[0])
#mytuple1[1] = "T"
print(mytuple1[::-1])
print(mytuple1.index('a'))



mytuple1 = (1, 20.5, 'a', 100, 'A', True)
mytuple2 = tuple(mytuple1)
print(mytuple1)
print(mytuple2)



mytuple1 = (100, 5.5, 'a', 7, True, "Test")
print(mytuple1)

mylist1 = []
for i in mytuple1:
    mylist1.append(i)

print(mylist1)

mytuple2 = tuple(mylist1)
print(mytuple2)



myset = {1, "Python", 100.5, True, False, 1, 100.5, 100}
print(myset)
#print(myset[0])

myset2 = myset.copy()
print("myset2 is:{}" .format(myset2))

print(len(myset2))

print(myset.pop())
print(myset)

myset.clear()
print(myset)

myset3 = set()
print(myset3)

myset4 = {}
print(myset4)



mytuple = ("apple","banana","cherry")
print(mytuple)
emptytuple = tuple()
print(emptytuple)

print(mytuple[1])

mylist = list(mytuple)
mylist[0] = "orange"
mytuple = tuple(mylist)
print(mytuple)

for i in mytuple:
    print(i)

if "cherry" in mytuple:
    print("Cherry already present in basket!")
else:
    print("Don't forget to add cherry!")



mytuple = ("apple", "banana", "cherry")
mytuple2 = mytuple
print(mytuple2)

#mytuple2.remove("apple")

del mytuple2
# print(mytuple2)



tuple1 = (10, 20, 30)
#tuple2 = ('a', 'b', 'c')
tuple2 = (10, 20, 30)
tuple3 = tuple1 + tuple2

print(tuple3)

if tuple1 == tuple2:
    print("Tuples are equal...")
else:
    print("Tuples are not equal...")



myset = {1, 'a', 100.5, True, 1, 100, False, 0}
print(myset)

for i in myset:
    print(i)

if 'a' in myset:
    print("a is present")
else:
    print("a is missing")

print('a' in myset)



myset = {1, 'a', 100.5}
myset.add(100)
print(myset)
myset.update([True, False, 'b', 2, 0])
print(myset)

print(len(myset))



myset = {1, 2, 3}
print(myset)

print(myset.pop())
print(myset)

myset.remove(2)
print(myset)

#myset.remove(100)   # KeyError: 100

myset.discard(30) # Will not throw any error
print(myset)



myset = {1, 2, 3, 'a', 100.5}
print(myset)
myset.clear()
print(myset)

del myset
# print(myset)    # NameError: name 'myset' is not defined



set1 = {1, 2, 3}
set2 = {'a', 'b', 'c'}

set3 = set1.union(set2)
print(set3)

set1.update(set2)

print(set1)



mydic = {101:"x", 102:'y', 103:"z"}
print(mydic)
print(mydic[101])



mydic = {
    "brand": "Maruti Suzuki",
    "model": "Brezza",
    "year": 2025
}

print(mydic)
print(mydic["brand"])
print(mydic["model"])



mydic = {
    "ID": 10000,
    "Name": 'P',
    "Sal": 240833
}
sal = mydic.get("Sal")
print(sal)

print(mydic.get("Sal"))



mydic = {
    "ID": 101,
    "Name": "P",
    "Sal": 100000
}

print(mydic)
print(mydic["Sal"])
mydic["Sal"] = 240833

print(mydic)



mydic = {
    "ID": 1,
    "Name": "Prashant",
    "Sal": 240833
}

for i in mydic:
    print(i)

for i in mydic.keys():
    print(i)

for i in mydic.items():
    print(i)
for i in mydic.values():
    print(i)
for i in mydic:
    print(mydic[i])
for x,y in mydic.items():
    print(x,y)



mydic = {
    "ID": 101,
    "Name": "Prashant",
    "Sal": 240833
}

print(mydic)

if "ID" in mydic:
    print("ID exists...")
else:
    print("Add ID...")

print("Name" in mydic)




mydic = {
    "ID": 101,
    "Name": "Prashant",
    "Sal": 240833
}

print(mydic)
print(len(mydic))



mydic = {
    "ID": 101,
    "Name": "Prashant",
    "Sal": 240833
}

print(mydic)

mydic["Sal"] = 337166

print(mydic)

mydic["Loc"] = "Pune"

print(mydic)



mydic = {
    "ID": 101,
    "Name": "Prashant",
    "Sal": "240833",
    "Loc": "Pune"
}
print(mydic)

print(mydic.pop("Loc"))
print(mydic)

del mydic["ID"]
print(mydic)

mydic.clear()
print(mydic)

del mydic
# print(mydic)  #NameError: name 'mydic' is not defined



mydic1 = {
    "ID": 101,
    "Name": "Prashant",
    "Sal": 240833
}
print(mydic1)

mydic2 = mydic1
print(mydic2)

mydic3 = mydic1.copy()
print(mydic3)




def add(a,b):
    return a + b

print(add(10,5))


def myfun():
    print("Hello!!!")

myfun()



def myfun(name):
    print("Hello ", name)

myfun("Prashant!")



def cal(a,b):
    return(a+b)

sum = cal(10,20)
print(sum)
print(cal(10,20))



def fun():
    return

print(fun())    #None



def myfun():
    i = 10

print(myfun())



a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

def cal(a,b):
    sum = a + b
    sub = a - b
    mult = a * b
    div = a / b
    mod = a % b
    exp = a ** b
    print("Addition is: %d" %(sum))
    print("Substraction is: {}".format(sub))
    print("Multiplication is: ", mult)
    print("Division is: %f" %(div))
    print("Modulus is: %g" %(mod))
    print("Exponent is: {}".format(exp))
    if a > b:
        print("first number is larger...")
    else:
        print("Second number is larger...")


cal(a, b)



global_var = 20     # Global var

def func():
    local_var = 10  # Local var

    print(local_var)
    print(global_var)

#global_var_2 = 30   # Global var

func()

# print(local_var)      # NameError: name 'local_var' is not defined. Did you mean: 'global_var'?
print(global_var)




xy = 100        # Global var

def cool():
    xy = 200    # Local var
    print(xy)

cool()



xy = 100
print(xy)

def cool():
    global xy
    xy = 200
    print(xy)

cool()

print(xy)



x = 100
print(x)
def cool():
    global x
    x = 500
    print(x)

#cool()
print(x)



def cool():
    global x
    x = 100
    print(x)

cool()
print(x)



def func(i,j):
    print(i,j)

func(10,20)     # Positional arguments



def func(i, j):
    print(i, j)
func(j=10,i=20) # Keyword argument



def func(i, j=10):
    print(i,j)

func(100)   # Default value to positional arguments



def greetings(name, greetmsg):
    print(greetmsg+" "+name)
# greetings("Prashant","Congratulations!!!")
# greetings(name="Prashant", greetmsg="Congrats!!!")
greetings(greetmsg="Congratulations!!!", name="Prashant")



def my_fun(a,b,c):
    print(a,b,c)
my_fun(10,20,30)



def my_fun(a,b,c):
    print(a,b,c)

my_fun(a=10,c=30,b=20)



def my_func(a,b,c):
    print(a,b,c)
#my_func(10,20,c=30)    # 10 20 30
# my_func(10,b=20,30)   # SyntaxError: positional argument follows keyword argument
# my_func(10,30,b=20)     # TypeError: my_func() got multiple values for argument 'b' >> Logical Error





class MyClass:
    def my_func(self):
        pass
    def display(self):
        print("Prashant!!!")

mco1 = MyClass()
mco1.my_func()
mco1.display()




class MyClass:
    def my_func(self):
        pass
    def display(self,name):
        print(name)

mco1 = MyClass()
mco1.my_func()
mco1.display("Prashant!!!")



class MyClass:
    def m1(self):
        print("This is instance/object method!!!")

    @staticmethod
    def m2(self,num):
        print(self,num)

mco1 = MyClass()
mco1.m1()
mco1.m2(100,200)

MyClass.m2(10,20)




class MyClass:
    def my_func(self):
        pass
    @staticmethod
    def display(self, name):
        print("Hello ",name)

mco1 = MyClass()
mco1.my_func()
mco1.display("Hey","Prashant")

MyClass.display("It's", "Python")



class MyClass:
    a, b = 10, 20   # Class variables
    def add(self):
        print(self.a + self.b)
    def mul(self):
        print(self.a * self.b)

mco1 = MyClass()
mco1.add()
mco1.mul()



i, j = 15, 25       # Global variables
class MyClass:
    a, b = 10, 20   # Class Variables
    def add(self, x, y):        # x, y are local variables
        print(x + y)
        print(self.a + self.b)
        print(i + j)            # i, j are global variables

mco = MyClass()
mco.add(5, 10)



a,b=15,25

class MyClass:
    a,b = 10,20
    def add(self,a,b):
        print(a+b)
        print(self.a+self.b)
        print(globals()['a']+ globals()['b'])

mco = MyClass()
mco.add(100,200)




class MyClass:
    def display(self):
        print("This is display method...")


obj1 = MyClass()
obj1.display()

obj2 = MyClass()
obj2.display()



class MyClass:
    def __init__(self):
        print("This is constructor...")

    def m1(self):
        print("Hello!")

    def m2(self,x,y):
        return x+y

obj = MyClass()     # invoke constructor automatically while creating an object
obj.m1()           # need to call explicitely using object
print(obj.m2(10,20))



class MyClass:
    name = "Python"
    def __init__(self,name):
        print(name)
        print(self.name)

obj = MyClass("Prashant")



class Emp:

    def __init__(self,eid,ename,esal):
        self.eid = eid
        self.ename = ename
        self.esal = esal
    def display(self):
        print("Employee ID {} named {} has compensation of rupees {}".format(self.eid,self.ename,self.esal))

obj = Emp(101,"Prashant",240833)
obj.display()

obj2 = Emp(102,"Akhil",250000)
obj2.display()




class Students:
    def __init__(self,sno,sname,smarks):
        self.sno = sno
        self.sname = sname
        self.smarks = smarks

    def display(self):
        print("Roll number {} named {} got {} marks.".format(self.sno,self.sname,self.smarks))


obj = Students(1,"Prashant",100)
obj.display()

obj2 = Students(2,"Robot",100)
obj2.display()




class Emp:
    def __init__(self,eid,ename,esal):
        self.eid = eid
        self.ename = ename
        self.esal = esal
    def __str__(self):
        return self.ename
        # return (self.ename, self.esal)    # __str__(self) will return only string values

obj = Emp(101,"Prashant",240387)
print(obj)                                  # Prashant





class A:
    def m1(self):
        print("This is m1 method from class A...")

class B(A):
    def m2(self):
        print("This is m2 method from class B...")

obj_a = A()
obj_a.m1()

obj_b = B()
obj_b.m2()
obj_b.m1()          # This is m1 from class A



class A:
    x,y = 10,20
    def m1(self):
        print(self.x + self.y)

class B(A):
    a,b = 200,100
    def m2(self):
        print(self.a - self.b)
        print(self.x - self.y)      # Variables x, y inherited from class A


obj_a = A()
obj_a.m1()


obj_b = B()
obj_b.m2()
obj_b.m1()                          # Method m1 is inherited from class B




class A:
    x,y = 10,20
    def m1(self):
        print(self.x + self.y)

class B(A):
    a,b = 200,100
    def m2(self):
        print(self.a - self.b)

class C(B):
    i,j = 5,2
    def m3(self):
        print(self.i * self.j)

class D(C):
    l,m = 50,10
    def m4(self):
        print(self.l / self.m)

obj_d = D()
obj_d.m1()
obj_d.m2()
obj_d.m3()
obj_d.m4()




class A:
    a, b = 200, 100
    def m1(self):
        print(self.a + self.b)

class B(A):
    x,y = 10,5
    def m2(self):
        print(self.x - self.y)

class C(A):
    i,j = 20,25
    def m3(self):
        print(self.i * self.j)

obj_c = C()
obj_c.m3()
obj_c.m1()

obj_b = B()
obj_b.m2()
obj_b.m1()



class A:
    a,b = 100,200
    def m1(self):
        print(self.a + self.b)

class B:
    x,y = 30,20
    def m2(self):
        print(self.x - self.y)

class C(A,B):
    i,j = 20,3
    def m3(self):
        print(self.i ** self.j)

obj_c = C()
obj_c.m3()
obj_c.m2()
obj_c.m1()




class A:
    def m1(self):
        print("This is m1 method from class A...")

class B(A):
    def m1(self):
        print("This is m1 method from class B...")
        super().m1()

obj_b = B()
obj_b.m1()      # This is m1 method from class B...
                # This is m1 method from class A...




class A:
    a,b = 10,20

class B(A):
    i,j = 100,200
    def m(self,x,y):
        print(x+y)
        print(self.i+self.j)
        print(self.a+self.b)

obj_b = B()
obj_b.m(1000,2000)



class Parent:
    name = "Prash"

class Child(Parent):
    name = "Prashant"           # Overriding the variable value
    def test(self):
        print(super().name)

obj_c = Child()
print(obj_c.name)               # Prashant
obj_c.test()                     # Prash



class Bank:
    def rateOfInterest(self):
        return 0
class XBank(Bank):
    def rateOfInterest(self):
        return 10
class YBank(Bank):
    def rateOfInterest(self):
        return 12

obj_x = XBank()
print(obj_x.rateOfInterest())

obj_y = YBank()
print(obj_y.rateOfInterest())



class Human:
    def sayHello(self,name=None):
        if name is not None:
            print("Hello ",name)
        else:
            print("Hello!!!")

obj = Human()
obj.sayHello("Prashant")        # Hello  Prashant
obj.sayHello()                  # Hello!!!



class Calculation:
    def add(self,a=0,b=0,c=0):
        print(a+b+c)

obj = Calculation()
obj.add()                   # 0
obj.add(10,20)              # 30
obj.add(100,200,300)        # 600


'''


















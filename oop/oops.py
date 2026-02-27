class MyClass:
    def myfun(self):
        pass                                # Returns nothing

    def display(self,name):
        print(name)


mco1 = MyClass()
mco2 = MyClass()
mco3 = MyClass()

mco1.display("Prashant")                    # Providing input for method
mco2.myfun()

#####################################################################################

class MyClass:
    def m1(self):
        print("This is instance method.")

    @staticmethod
    def m2(num):
        print("This is static method:", num)

mo = MyClass()
mo.m1()
mo.m2(200)

MyClass.m2(20)

###################################################################################


class MyClass:
    a,b = 10,20

    def add(self):
        print(self.a + self.b)

mo = MyClass()
mo.add()


#################################################################################

i,j = 15,25
class MyClass:
    a,b = 10,20

    def add(self,x,y):
        print(x+y)
        print(self.a+self.b)
        print(i+j)


mo = MyClass()
mo.add(1,2)

#########################################################


a,b = 1,2
class MyClass:
    a,b = 10,20
    def add(self):
        a,b = 100,200
        print(a+b)
        print(self.a+self.b)
        print(globals()['a'] + globals()['b'])

mc = MyClass()
mc.add()

#################################################################


class MyClass:
    def display(self,name):
        print("This is display method...")
        print(name)


obj1 = MyClass()            # obj 1 of same method
obj2 = MyClass()            # obj 2 of same method

obj1.display("Prashant")
obj2.display("Pansare")


#####################################################################

class MyClass:
    def __init__(self):
        print("This is constructor...")

    def m1(self):
        print("This is instance method...")

    @staticmethod
    def m2():
        print("This is static method...")

MyClass()           # object creation process invokes constructor
mo = MyClass()
mo.m1()             # object invokes instance method
MyClass.m2()        # class invokes static method


####################################################################################

class MyClass:
    def __init__(self):
        print("This is constructor...")

    def m2(self,a,b):
        return a+b

    @staticmethod
    def m3():
        print("This is static method...")

mo = MyClass()          # Object creation invokes constructor
MyClass.m3()            # Class invokes static method without creation of an object
output = mo.m2(10,20)
print(output)


#########################################################################################

class MyClass:
    name = "Prashant"
    def __init__(self,name):                # constructor expecting one argument
        print(self.name)
        print(name)

mo = MyClass("Input to constructor")        # providing input to the constructor

########################################################################################


class Emp:
    def __init__(self,id,name,sal):
        self.id = id
        self.name = name
        self.sal = sal

    def display(self):
        print("ID is: {} Name is: {} Salary is: {}".format(self.id,self.name,self.sal))

emp_obj = Emp(1,"Prashant",2900000)
emp_obj.display()

#################################################################################

class MyClass:
    def __init__(self,id,name,salary):
        self.id = id
        self.name = name
        self.salary = salary

    def __str__(self):
        return (self.name)

mc_obj = MyClass(1000,"Prashant",2900000)
print(mc_obj)
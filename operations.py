'''
import calculator
calculator.add(100,200)
calculator.mul(10,20)



from calculator import add,mul
add(100,200)
mul(10,20)



from calculator import *
add(100,200)
mul(10,20)



import animal
animal.fly()
animal.color()


from animal import fly, color
fly()
color()



from animal import *
fly()
color()



import animal,bird
animal.fly()
animal.color()
bird.fly()
bird.color()


import animal
from animal import *
from bird import *

fly()
color()
animal.fly()
animal.color()



import a
import b

obj_a = a.Animal()
obj_a.display()

obj_b = b.Bird()
obj_b.display()




from a import Animal
from b import Bird

obj_a = Animal()
obj_a.display()

obj_b = Bird()
obj_b.display()




import sys
sys.path.append("C:/Users/Megha Kadam/PycharmProjects/Pythontraining/pack1")
import module1
import module2

module1.display()
module2.show()


import sys
sys.path.append("C:/Users/Megha Kadam/PycharmProjects/Pythontraining/pack1")
from module1 import *
display()
from module2 import *
show()



import sys
sys.path.append("C:/Users/Megha Kadam/PycharmProjects/Pythontraining/pack1")
sys.path.append("C:/Users/Megha Kadam/PycharmProjects/Pythontraining/pack1/pack2")

import module1
import module2
import module3

module1.display()
module2.show()
module3.notify()



import sys
sys.path.append("C:/Users/Megha Kadam/PycharmProjects/Pythontraining/pack1")
sys.path.append("C:/Users/Megha Kadam/PycharmProjects/Pythontraining/pack1/pack2")

from module1 import display
display()
from module2 import show
show()
from module3 import notify
notify()

'''

import sys
sys.path.append("C:/Users/Megha Kadam/PycharmProjects/Pythontraining/pack1")
sys.path.append("C:/Users/Megha Kadam/PycharmProjects/Pythontraining/pack3")

# import emp
# import stu
# obj_emp = emp.Employee(101,"Prashant",240387)
# obj_emp.display()
# obj_stu = stu.Student(1,"Prashant",100)
# obj_stu.dispstu()

from emp import Employee
from stu import Student

emp = Employee(101,"Prashant",240877)
emp.display()
stu = Student(1,"Prashant",100)
stu.dispstu()
print(stu.sname)









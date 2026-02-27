# %s,d,g    %()
# {}        .format()

name, age, sal = "Prashant", 31, 100000.5

# --------------------Approach1
print(name, age, sal)

# --------------------Approach2
print("Name is: ", name)
print("Age is: ", age)
print("Sal is: ", sal)

# --------------------Approach3
print("Name is: %s  Age is: %d  Salary is: %g" %(name, age, sal))

# --------------------Approach4
print("Name is: {}  Age is: {}  Salary is: {}" .format(name, age, sal))
print("Age is: {}  Name is: {}  Salary is: {}" .format(age, name, sal))
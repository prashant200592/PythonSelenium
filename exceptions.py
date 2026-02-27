
'''
print("This is starting point of program...")
print("This is starting point of program...")
print("This is starting point of program...")

try:
    print(x)
except:
    print("This is exception!!!")

print("This is end of the program...")
print("This is end of the program...")
print("This is end of the program...")




print("Program started...")
print("Program is in progress...")
try:
    print(10//0)
except ZeroDivisionError:
    print("Exception occurred and handled...")
print("Program completed...")



try:
    code = "num1,num2 = 10,2\nresult=num1/num2\nprint('result is: ', result)"
    exec(code)
except ZeroDivisionError:
    print("ZeroDivisionError occurred and handled...")
except SyntaxError:
    print("SyntaxError occurred and handled...")
except:
    print("Exception handled...")
else:
    print("No exception occurred...")
finally:
    print("Always execute...")

'''


def enternum(num):
    if(num<=0):
        raise ValueError("Enter positive value...")
    if(num%2==0):
        print("Even number...")
    else:
        print("Odd number...")

print("Checking raised error...")
num = -5
try:
    enternum(num)
except ValueError:
    print("ValueError occurred and handled...")
else:
    print("No error occurred...")
finally:
    print("Function executed...")

print("Done!!!")










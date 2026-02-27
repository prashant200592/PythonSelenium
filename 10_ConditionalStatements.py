# conditional statements
# if        if..else        elif    >> Always require input as a boolean value

# Example1: Print person is eligible for vote or not
# age >= 18
# age = int(input("Enter your age in years: "))
#
# if age >= 18:
#     print("Congratulations!!! You are eligible for voting.")
#
# else:
#     print("You can vote after ", 18-age, " years!")


# Example2:
# if True:
#     print("True condition!")
# else:
#     print("False condition!")


# Example3:
# if 1:
#     print("One!")
# else:
#     print("Not one!")

# Example4: Find a number is even/odd
# num = int(input("Enter any number: "))
#
# if num%2==0:
#     print("You entered an even value!")
# else:
#     print("You entered an odd value!")


# Example5: if..else in a single line >> (ternary operator)
# num=10
# print("Even number!") if num%2==0 else print("Odd number!")

# Example6: Multiple statements in the single line >> (ternary operator)
# a=10
# {print("Hello"), print("Python")} if a>=10 else {print("Hi"), print("JAVA")}

#Example7: Multiple conditions >> if..elif..else
# weekno=1
# if weekno==1:
#     print("Sunday")
# elif weekno==2:
#     print("Monday")
# elif weekno==3:
#     print("Tuesday")
# elif weekno==4:
#     print("Wednesday")
# elif weekno==5:
#     print("Thursday")
# elif weekno==6:
#     print("Friday")
# elif weekno==7:
#     print("Saturday")
# else:
#     print("Invalid weekno!")

#Assignments:
#Assignment1: Check given number is Positive or Negative
# num = 10
# if num >=0:
#     print("Positive number!")
# else:
#     print("Negative number!")

#Assignment2: Check largest of 3 numbers
a,b,c=35,50,45
if a>b and a>c:
    print(a," is largest number!")
elif b>a and b>c:
    print(b, " is largest number!")
else:
    print(c, " is largest number!")


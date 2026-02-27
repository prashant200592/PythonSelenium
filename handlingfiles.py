
'''
file = open("D:\Python_Webdriver\myfile.txt",'w')
file.write("This is my first statement...\n")
file.write("This is my second statement...\n")
file.write("This is my third statement...\n")
file.write("This is my fourth statement...\n")
file.write("This is my fifth statement...\n")

file.close()
print("Writing completed!!!")




file = open("D:\Python_Webdriver\myfile.txt",'r')
print(file.read())
file.close()






file = open("D:\Python_Webdriver\myfile.txt",'a')
file.write("\nThis is appended line...")
file.write("\nThis is last line...")
file.close()
print("Line appended!!!")

'''


file = open("D:\Python_Webdriver\myfile.txt",'r')
print(file.read())
file.close()
print("Read file in console.")
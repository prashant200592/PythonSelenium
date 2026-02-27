import openpyxl
import os
location = os.getcwd()

file = location+"/GT_Contri.xlsx"
workbook = openpyxl.load_workbook(file)
sheet = workbook["Data"]
print(sheet.max_row)
print(sheet.max_column)

for r in range(1,6):
    for c in range(1,4):
        sheet.cell(row=r,column=c).value = "Welcome"

workbook.save(file)

# Read data from excel

import openpyxl
import os
location = os.getcwd()

file = location+"/GT_Contri.xlsx"

workbook = openpyxl.load_workbook(file)
sheet = workbook["Data"]
# print(sheet.max_row)
# print(sheet.max_column)

for r in range(1,6):
    for c in range(1,4):
        print(sheet.cell(row=r,column=c).value, end=" ")
    print(" ")



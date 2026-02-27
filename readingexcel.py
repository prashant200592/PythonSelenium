import openpyxl
import os
location = os.getcwd()
file = location+"/GT_Contri.xlsx"

workbook = openpyxl.load_workbook(file)
sheet = workbook["Data"]
rows = sheet.max_row
cols = sheet.max_column
print(rows)
print(cols)

for r in range(1,rows+1):
    for c in range(1,cols+1):
        print(sheet.cell(row=r,column=c).value, end='    ')
    print()


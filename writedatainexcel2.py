import openpyxl
import os
path = os.getcwd()

file = path+"/GT_Contri.xlsx"
workbook = openpyxl.load_workbook(file)
sheet = workbook["Calculator"]

# sheet.cell(row=1, column=1).value = "Principal"
# sheet.cell(row=1, column=2).value = "Rate Of Interest"
# sheet.cell(row=1, column=3).value = "Period"
# sheet.cell(row=1, column=4).value = "Frequency"
# sheet.cell(row=1, column=5).value = "Maturity Value"
# sheet.cell(row=1, column=6).value = "Result"

sheet.cell(row=2, column=1).value = "20000"
sheet.cell(row=2, column=2).value = "10"
sheet.cell(row=2, column=3).value = "2"
sheet.cell(row=2, column=4).value = "year(s)"
sheet.cell(row=2, column=5).value = "Simple Interest"
sheet.cell(row=2, column=6).value = "24000"

sheet.cell(row=3, column=1).value = "40000"
sheet.cell(row=3, column=2).value = "15"
sheet.cell(row=3, column=3).value = "5"
sheet.cell(row=3, column=4).value = "year(s)"
sheet.cell(row=3, column=5).value = "Simple Interest"
sheet.cell(row=3, column=6).value = "70000"

sheet.cell(row=4, column=1).value = "50000"
sheet.cell(row=4, column=2).value = "10"
sheet.cell(row=4, column=3).value = "3"
sheet.cell(row=4, column=4).value = "month(s)"
sheet.cell(row=4, column=5).value = "Simple Interest"
sheet.cell(row=4, column=6).value = "51250"

sheet.cell(row=5, column=1).value = "75000"
sheet.cell(row=5, column=2).value = "12"
sheet.cell(row=5, column=3).value = "2"
sheet.cell(row=5, column=4).value = "month(s)"
sheet.cell(row=5, column=5).value = "Simple Interest"
sheet.cell(row=5, column=6).value = "76500"

sheet.cell(row=6, column=1).value = "75000"
sheet.cell(row=6, column=2).value = "12"
sheet.cell(row=6, column=3).value = "2"
sheet.cell(row=6, column=4).value = "day(s)"
sheet.cell(row=6, column=5).value = "Simple Interest"
sheet.cell(row=6, column=6).value = "75045.32"


workbook.save(file)

rows = sheet.max_row
columns = sheet.max_column

print("Rows: ",rows," Columns: ",columns)

for r in range(1,rows+1):
    for c in range(1,columns+1):
        print(sheet.cell(row=r,column=c).value, end="       ")
    print()


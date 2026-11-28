import openpyxl


print("----Apr1-----")
workbook = openpyxl.load_workbook("D:\Python\Workspace\8th_Aug_2026_Selenium_Framework\TestData\SwagLab1.xlsx")
sheet=workbook['Sheet1']

print(sheet["B1"].value)
print(sheet["C2"].value)
print(sheet["F2"].value)   # for wrong index returns none


# Or
# Row & col index start with 1

print("----Apr2---")
cellValue1 = sheet.cell(1, 1).value
print(cellValue1)

cellValue2=sheet.cell(2,3).value
print(cellValue2)


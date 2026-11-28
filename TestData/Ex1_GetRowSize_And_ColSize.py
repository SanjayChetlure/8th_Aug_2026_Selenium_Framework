import openpyxl


workbook = openpyxl.load_workbook("D:\Python\Workspace\8th_Aug_2026_Selenium_Framework\TestData\SwagLab1.xlsx")
sh=workbook['Sheet1']

rowSize=sh.max_row
print(rowSize)

colSize=sh.max_column
print(colSize)

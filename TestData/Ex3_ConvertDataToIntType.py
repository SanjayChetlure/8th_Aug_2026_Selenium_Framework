import openpyxl

workbook = openpyxl.load_workbook("D:\Python\Workspace\8th_Aug_2026_Selenium_Framework\TestData\SwagLab1.xlsx")
sheet=workbook['Sheet1']

# Read value from first cell (A1)
cellValue = sheet.cell(2,3).value

# Convert to integer
int_value = int(cellValue)
print(int_value)

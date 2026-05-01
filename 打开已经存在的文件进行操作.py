from openpyxl import Workbook
from openpyxl.reader.excel import load_workbook

wb=load_workbook("data002.xlsx")
#悬着表格
stu_sh=wb['student']
##读取各自的内容
#s=stu_sh.cell(row=1,column=1).value
#b=stu_sh.cell(row=1,column=2).value
#print(s,b)
stu_sh.cell(row=4,column=1,value="王五")#输入新的值
wb.save("data002.xlsx")#保存
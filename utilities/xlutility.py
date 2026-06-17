import openpyexcel
from openpyexcel.styles import PatternFill


def get_row_count(file, sheet_name):
    workbook = openpyexcel.load_workbook(file)
    sheet = workbook[sheet_name]
    return (sheet.max_row)

def get_column_count(file, sheet_name) :
    workbook = openpyexcel.load_workbook(file)
    sheet = workbook[sheet_name]
    return (sheet.max_column)

def read_data(file, sheet_name, rownum, colnum):
    workbook = openpyexcel.load_workbook(file)
    sheet = workbook[sheet_name]
    return sheet.cell(rownum, colnum).value

def write_data(file, sheet_name, rownum, colnum,data):
    workbook = openpyexcel.load_workbook(file)
    sheet = workbook[sheet_name]
    sheet.cell(rownum, colnum).value = data
    workbook.save(file)

def fill_green_colour(file, sheet_name, rownum, colnum):
    workbook = openpyexcel.load_workbook(file)
    sheet = workbook[sheet_name]
    green_colour = PatternFill(start_color='60b212',
                               end_color='60b212',
                               fill_type='solid')
    sheet.cell(rownum, colnum).value = green_colour
    workbook.save(file)

def fill_red_colour(file, sheet_name, rownum, colnum):
    workbook = openpyexcel.load_workbook(file)
    sheet = workbook[sheet_name]
    red_colour = PatternFill(start_color='ff0000',
                               end_color='ff0000',
                               fill_type='solid')
    sheet.cell(rownum, colnum).value = red_colour
    workbook.save(file)
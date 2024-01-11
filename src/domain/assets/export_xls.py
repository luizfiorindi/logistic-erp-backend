from openpyxl import Workbook # type:ignore
import pathlib


def export_xls(name:str, columns:list[str], data:list[dict], file_path) -> str:
    FILE_PATH = pathlib.Path(file_path, f"{name}.xlsx")
    wb = Workbook()
    wb.create_sheet(name, 0)
    sheet = wb[name]
    for icol, col in enumerate(columns, 1):
        sheet.cell(1, icol).value = col
        for irow, row in enumerate(data, 2):
            sheet.cell(irow, icol).value = row[col]
    wb.save(FILE_PATH)
    return str(FILE_PATH)
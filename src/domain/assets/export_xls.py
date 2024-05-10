from openpyxl import Workbook # type:ignore
import pathlib
from typing import TypedDict
from pathlib import Path
from src.domain.assets.assets import get_data_atual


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

InputXLS = TypedDict(
    "InputXLS", 
    {"name":str, 
     "columns":list[str],
     "data":list[dict],
     "file_path":Path,
    }
)

OutputXLS = TypedDict(
    "OutputXLS", 
    {"link":str,
     "name":str,
     "error":bool, 
     "error_msg":str
    }
)

def set_xls(input:InputXLS) -> OutputXLS:
    if len(input["columns"]) == 0 or len(input["data"]) == 0:
        return OutputXLS(
            {"link": "", 
             "name": "", 
             "error": True, 
             "error_msg": "Não possui dados para exportação"
            }
        )
    file_path = input["file_path"]
    if not file_path.exists():
        file_path.mkdir(parents=True)
    data_atual = get_data_atual()
    timestamp =  str(data_atual.timestamp()).replace(".", "")
    name = f"{input['name']}_{timestamp}"
    columns = input["columns"]
    data = input["data"]
    output = OutputXLS(
        {"link": "", 
         "name": name, 
         "error": False, 
         "error_msg": ""
        }
    )
    try:
        link = export_xls(name, columns, data, file_path)
        output["link"] = link
    except Exception as e:
        output["error"] = True
        output["error_msg"] = repr(e)
    return output
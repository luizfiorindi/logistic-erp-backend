from src.domain.assets.export_xls import InputXLS, export_xls, set_xls
import pathlib
from openpyxl import load_workbook # type:ignore


def test_deve_exportar_uma_planilha():
    file_path = pathlib.Path(__file__).parent
    columns = ["col1", "col2", "col3", "col4", "col5"]
    data = [
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
    ]
    name = "plantest"
    link = export_xls(name, columns, data, file_path)
    sheet_path = pathlib.Path(link) 
    assert sheet_path.exists()
    wb = load_workbook(filename=sheet_path)
    sheet = wb[name]
    assert sheet.cell(2, 1).value == "value1"
    assert sheet.cell(2, 2).value == "value2"
    assert sheet.cell(2, 3).value == "value3"
    assert sheet.cell(2, 4).value == "value4"
    assert sheet.cell(2, 5).value == "value5"
    wb.close()
    sheet_path.unlink()

def test_deve_criar_e_exportar_uma_planilha():
    file_path = pathlib.Path(__file__).parent
    columns = ["col1", "col2", "col3", "col4", "col5"]
    data = [
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
        {"col1": "value1", "col2": "value2", "col3": "value3", "col4": "value4", "col5": "value5"},
    ]
    name = "plantest"
    input = InputXLS({
        "columns": columns,
        "data": data,
        "name":name,
        "file_path": file_path,
    })
    output = set_xls(input)
    sheet_path = pathlib.Path(output["link"])
    assert sheet_path.exists()
    wb = load_workbook(filename=sheet_path)
    sheet = wb[output["name"]]
    assert sheet.cell(2, 1).value == "value1"
    assert sheet.cell(2, 2).value == "value2"
    assert sheet.cell(2, 3).value == "value3"
    assert sheet.cell(2, 4).value == "value4"
    assert sheet.cell(2, 5).value == "value5"
    wb.close()
    sheet_path.unlink()

def test_nao_deve_criar_e_exportar_uma_planilha_sem_dados():
    file_path = pathlib.Path(__file__).parent
    input = InputXLS({
        "columns": [],
        "data": [],
        "name": "teste",
        "file_path": file_path,
    })
    output = set_xls(input)
    assert output["error"] == True
    assert output["error_msg"] == "Não possui dados para exportação"

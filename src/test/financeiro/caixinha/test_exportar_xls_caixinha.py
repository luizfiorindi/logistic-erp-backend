from src.domain.financeiro.caixinha.caixinha import Caixinha
from datetime import datetime
from pathlib import Path
from openpyxl import load_workbook # type:ignore
from src.domain.financeiro.caixinha.exportar_xls_caixinha import ExportarXLSCaixinha, InputXLSCaixinha


def test_deve_exportar_lancamentos_de_um_caixinha_para_xls():
    caminho_xls = Path("./lib/docs")
    exportar_caixinha = ExportarXLSCaixinha(caminho_xls)
    caixinhas = [
       InputXLSCaixinha({"categoria": "caixinha 1", "tipo": "crédito", "data": datetime(2024, 1, 9), "descricao": "teste 1", "valor": 15.54}),
       InputXLSCaixinha({"categoria": "caixinha 1", "tipo": "crédito", "data": datetime(2024, 1, 9), "descricao": "teste 2", "valor": 16.89}),
       InputXLSCaixinha({"categoria": "caixinha 1", "tipo": "crédito", "data": datetime(2024, 1, 9), "descricao": "teste 3", "valor": 20.54}),
       InputXLSCaixinha({"categoria": "caixinha 1", "tipo": "crédito", "data": datetime(2024, 1, 9), "descricao": "teste 4", "valor": 54.21}),
       InputXLSCaixinha({"categoria": "caixinha 1", "tipo": "crédito", "data": datetime(2024, 1, 9), "descricao": "teste 5", "valor": 79.14}),
       InputXLSCaixinha({"categoria": "caixinha 1", "tipo": "crédito", "data": datetime(2024, 1, 9), "descricao": "teste 6", "valor": 68.42}),
    ]
    output = exportar_caixinha.execute(caixinhas)
    assert output["error"] is False
    file_path = Path(output["link"])
    assert file_path.exists()
    wb = load_workbook(filename=file_path)
    file_name = output["name"]
    xls = wb[file_name]
    assert xls.cell(2, 1).value == "caixinha 1"
    assert xls.cell(2, 2).value == "crédito"
    assert xls.cell(2, 3).value == datetime(2024, 1, 9)
    assert xls.cell(2, 4).value == "teste 1"
    assert xls.cell(2, 5).value == 15.54
    wb.close()
    file_path.unlink()

def test_nao_deve_exportar_lancamentos_de_um_caixinha_para_xls_com_lista_vazia():
    caminho_xls = Path("./lib/docs")
    exportar_caixinha = ExportarXLSCaixinha(caminho_xls)
    caixinhas = []
    output = exportar_caixinha.execute(caixinhas)
    assert output["error"] == True
    assert output["error_msg"] == "Não possui dados para exportação"

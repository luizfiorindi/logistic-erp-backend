from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository
from datetime import datetime
from src.domain.financeiro.caixinha.consultar_caixinha import ConsultarCaixinha, InputConsultarCaixinha


caixinhas = [
    Caixinha(1, "teste 1", "C", 200.55, datetime(2023, 12, 10), 1, "SISTEMA"),
    Caixinha(2, "teste 2", "C", 12.55, datetime(2023, 12, 11), 1, "SISTEMA"),
    Caixinha(3, "teste 3", "C", 20.55, datetime(2023, 12, 12), 1, "SISTEMA"),
    Caixinha(4, "teste 4", "D", 15.55, datetime(2023, 12, 13), 1, "SISTEMA",),
    Caixinha(5, "teste 5", "C", 500.55, datetime(2023, 12, 14), 1, "SISTEMA"),
    Caixinha(6, "teste 6", "D", 18.55, datetime(2023, 12, 15), 1, "SISTEMA"),
    Caixinha(7, "teste 7", "C", 8.55, datetime(2024, 1, 2), 1, "SISTEMA"),
    Caixinha(8, "teste 8", "C", 5.55, datetime(2024, 1, 3), 1, "SISTEMA"),
    Caixinha(9, "teste 9", "D", 7.55, datetime(2024, 1, 4), 1, "SISTEMA"),
    Caixinha(10, "teste 10", "C", 10.55, datetime(2024, 1, 5), 1, "SISTEMA"),
    Caixinha(11, "teste 11", "D", 40.55, datetime(2024, 1, 5), 1, "SISTEMA"),
    Caixinha(12, "teste 12", "C", 89.55, datetime(2024, 1, 5), 1, "SISTEMA"),
]

class MockCaixinhaRepository(CaixinhaRepository):
    def salvar(self, caixinha: Caixinha) -> bool:
        return False
    
    def alterar(self, caixinha: Caixinha) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int) -> Caixinha | None:
        return None
    
    def consultar_varios(self, id_categoria: int) -> list[Caixinha] | None:
        return caixinhas
    


def test_deve_consultar_lancamentos_caixinha_por_periodo_e_todos_tipos():
    repository = MockCaixinhaRepository()
    consultar_caixinha = ConsultarCaixinha(repository)
    input = InputConsultarCaixinha({
        "id_categoria": 1,
        "tipo": "G",
        "data_ini": datetime(2023, 12, 1),
        "data_fim": datetime(2023, 12, 31),
        "descricao": ""
    })
    output = consultar_caixinha.execute(input)
    assert isinstance(output, dict)
    assert len(output["creditos"]) == 4
    assert len(output["debitos"]) == 2
    assert output["saldo"] == 766.2

def test_nao_deve_consultar_lancamentos_caixinha_sem_lancamentos_cadastrados(monkeypatch):
    repository = MockCaixinhaRepository()
    consultar_caixinha = ConsultarCaixinha(repository)
    def stub_consultar_varios(id_categoria:int):
        return None
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    input = InputConsultarCaixinha({
        "id_categoria": 1,
        "tipo": "G",
        "data_ini": datetime(2023, 12, 1),
        "data_fim": datetime(2023, 12, 31),
        "descricao": ""
    })
    output = consultar_caixinha.execute(input)
    assert output == "Nenhum lançamento encontrado"

def test_deve_consultar_lancamentos_caixinha_por_descricao():
    repository = MockCaixinhaRepository()
    consultar_caixinha = ConsultarCaixinha(repository)
    input = InputConsultarCaixinha({
        "id_categoria": 1,
        "tipo": "G",
        "data_ini": datetime(2024, 1, 1),
        "data_fim": datetime(2024, 1, 31),
        "descricao": "teste 10"
    })
    output = consultar_caixinha.execute(input)
    assert isinstance(output, dict)
    assert len(output["creditos"]) == 1
    assert output["creditos"][0].descricao == "TESTE 10"
    assert len(output["debitos"]) == 0

def test_nao_deve_consultar_lancamentos_caixinha_por_descricao_com_descricao_nao_encontrada():
    repository = MockCaixinhaRepository()
    consultar_caixinha = ConsultarCaixinha(repository)
    input = InputConsultarCaixinha({
        "id_categoria": 1,
        "tipo": "G",
        "data_ini": datetime(2024, 1, 1),
        "data_fim": datetime(2024, 1, 31),
        "descricao": "nao existe"
    })
    output = consultar_caixinha.execute(input)
    assert isinstance(output, dict)
    assert len(output["creditos"]) == 0
    assert len(output["debitos"]) == 0

def test_deve_consultar_lancamentos_caixinha_somente_creditos():
    repository = MockCaixinhaRepository()
    consultar_caixinha = ConsultarCaixinha(repository)
    input = InputConsultarCaixinha({
        "id_categoria": 1,
        "tipo": "C",
        "data_ini": datetime(2023, 12, 1),
        "data_fim": datetime(2023, 12, 31),
        "descricao": ""
    })
    output = consultar_caixinha.execute(input)
    assert isinstance(output, dict)
    assert len(output["creditos"]) == 4
    assert len(output["debitos"]) == 0
    assert output["saldo"] == 766.2

def test_deve_consultar_lancamentos_caixinha_somente_debitos():
    repository = MockCaixinhaRepository()
    consultar_caixinha = ConsultarCaixinha(repository)
    input = InputConsultarCaixinha({
        "id_categoria": 1,
        "tipo": "D",
        "data_ini": datetime(2023, 12, 1),
        "data_fim": datetime(2023, 12, 31),
        "descricao": ""
    })
    output = consultar_caixinha.execute(input)
    assert isinstance(output, dict)
    assert len(output["creditos"]) == 0
    assert len(output["debitos"]) == 2
    assert output["saldo"] == 766.2

from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository
from src.domain.financeiro.caixinha.salvar_caixinha import SalvarCaixinha
from datetime import datetime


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
        return None

def test_deve_salvar_um_caixinha(monkeypatch):
    repository = MockCaixinhaRepository()
    salvar = SalvarCaixinha(repository)
    def stub_salvar(caixinha:Caixinha):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    caixinha = Caixinha(
        -1, 
        "teste caixinha", 
        "c", 
        10.25, 
        datetime(2024, 5, 1), 1, 
        "sistema"
    )
    output = salvar.execute(caixinha)
    assert output is True

def test_nao_deve_salvar_um_caixinha_invalido(monkeypatch):
    repository = MockCaixinhaRepository()
    salvar = SalvarCaixinha(repository)
    def stub_salvar(caixinha:Caixinha):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    caixinha = Caixinha(
        -1, 
        "teste caixinha", 
        "A", 
        10.25, 
        datetime(2024, 5, 1), 1, 
        "sistema"
    )
    output = salvar.execute(caixinha)
    assert isinstance(output, str)

def test_nao_deve_salvar_um_caixinha_com_erro_de_repository():
    repository = MockCaixinhaRepository()
    salvar = SalvarCaixinha(repository)
    caixinha = Caixinha(
        -1, 
        "teste caixinha", 
        "D", 
        10.25, 
        datetime(2024, 5, 1), 1, 
        "sistema"
    )
    ouput = salvar.execute(caixinha)
    assert ouput == "Erro ao salvar caixinha"

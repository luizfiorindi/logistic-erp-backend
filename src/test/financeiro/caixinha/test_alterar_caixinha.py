from src.domain.financeiro.caixinha.alterar_caixinha import AlterarCaixinha
from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository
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
    
def test_deve_alterar_um_caixinha(monkeypatch):
    repository = MockCaixinhaRepository()
    alterar = AlterarCaixinha(repository)
    def stub_consultar(id:int):
        if id == 1: 
            return Caixinha(
                1, 
                "teste caixinha", 
                "c", 
                8.45, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
                datetime(2024, 1, 5)
            )
        return None
    def stub_alterar(caixinha:Caixinha):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    caixinha = Caixinha(
                1, 
                "teste caixinha", 
                "c", 
                10.00, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
            )
    output = alterar.execute(caixinha)
    assert output is True

def test_nao_deve_alterar_um_caixinha_invalido(monkeypatch):
    repository = MockCaixinhaRepository()
    alterar = AlterarCaixinha(repository)
    def stub_consultar(id:int):
        if id == 1: 
            return Caixinha(
                1, 
                "teste caixinha", 
                "c", 
                8.45, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
                datetime(2024, 1, 5)
            )
        return None
    def stub_alterar(caixinha:Caixinha):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    caixinha = Caixinha(
                1, 
                "teste caixinha", 
                "c", 
                0, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
            )
    output = alterar.execute(caixinha)
    assert isinstance(output, str)

def test_nao_deve_alterar_um_caixinha_nao_cadastrado(monkeypatch):
    repository = MockCaixinhaRepository()
    alterar = AlterarCaixinha(repository)
    def stub_alterar(caixinha:Caixinha):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    caixinha = Caixinha(
                1, 
                "teste caixinha", 
                "c", 
                10, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
            )
    output = alterar.execute(caixinha)
    assert output == "Lançamento não encontrado"

def test_nao_deve_alterar_um_caixinha_com_erro_do_repository(monkeypatch):
    repository = MockCaixinhaRepository()
    alterar = AlterarCaixinha(repository)
    def stub_consultar(id:int):
        if id == 1: 
            return Caixinha(
                1, 
                "teste caixinha", 
                "c", 
                8.45, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
                datetime(2024, 1, 5)
            )
        return None
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    caixinha = Caixinha(
                1, 
                "teste caixinha", 
                "c", 
                10, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
            )
    output = alterar.execute(caixinha)
    assert output == "Erro ao alterar caixinha"
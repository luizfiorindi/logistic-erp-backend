from datetime import datetime
from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository
from src.domain.financeiro.caixinha.excluir_caixinha import ExcluirCaixinha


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

def test_deve_excluir_um_caixinha(monkeypatch):
    repository = MockCaixinhaRepository()
    excluir = ExcluirCaixinha(repository)
    def stub_consultar(id:int):
        if id == 1:
            return Caixinha(
                1, 
                "teste caixinha", 
                "C", 
                10, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
                datetime(2024, 1, 5)
            )
        return None
    def stub_excluir(id:int):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    data_atual = datetime(2024, 1, 5)
    output = excluir.execute(1, "sistema", data_atual)
    assert output is True

def test_nao_deve_excluir_um_caixinha_nao_cadastrado(monkeypatch):
    repository = MockCaixinhaRepository()
    excluir = ExcluirCaixinha(repository)
    def stub_excluir(id:int):
        return True
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    data_atual = datetime(2024, 1, 5)
    output = excluir.execute(1, "sistema", data_atual)
    assert output == "Lançamento não encontrado"

def test_nao_deve_excluir_um_caixinha_cadastrado_por_outro_usuario(monkeypatch):
    repository = MockCaixinhaRepository()
    excluir = ExcluirCaixinha(repository)
    def stub_consultar(id:int):
        if id == 1:
            return Caixinha(
                1, 
                "teste caixinha", 
                "C", 
                10, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
                datetime(2024, 1, 5)
            )
        return None
    def stub_excluir(id:int):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    data_atual = datetime(2024, 1, 5)
    output = excluir.execute(1, "sistema2", data_atual)
    assert output == "Lançamento não pode ser excluído"

def test_nao_deve_excluir_um_caixinha_que_nao_seja_do_mesmo_dia(monkeypatch):
    repository = MockCaixinhaRepository()
    excluir = ExcluirCaixinha(repository)
    def stub_consultar(id:int):
        if id == 1:
            return Caixinha(
                1, 
                "teste caixinha", 
                "C", 
                10, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
                datetime(2024, 1, 4)
            )
        return None
    def stub_excluir(id:int):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    data_atual = datetime(2024, 1, 5)
    output = excluir.execute(1, "sistema", data_atual)
    assert output == "Lançamento não pode ser excluído"

def test_nao_deve_excluir_um_caixinha_com_erro_de_repository(monkeypatch):
    repository = MockCaixinhaRepository()
    excluir = ExcluirCaixinha(repository)
    def stub_consultar(id:int):
        if id == 1:
            return Caixinha(
                1, 
                "teste caixinha", 
                "C", 
                10, 
                datetime(2024, 1, 5), 
                1, 
                "sistema", 
                datetime(2024, 1, 5)
            )
        return None
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    data_atual = datetime(2024, 1, 5)
    output = excluir.execute(1, "sistema", data_atual)
    assert output == "Erro ao excluir lançamento"
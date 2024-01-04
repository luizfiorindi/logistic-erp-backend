from src.domain.financeiro.caixinha.categoria_caixinha.alterar_categoria_caixinha import AlterarCategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository


class MockCategoriaCaixinhaRepository(CategoriaCaixinhaRepository):
    def salvar(self, categoria: CategoriaCaixinha) -> bool:
        return False
    
    def alterar(self, categoria: CategoriaCaixinha) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int, desc: str = "") -> CategoriaCaixinha | None:
        return None
    
    def consultar_varios(self) -> list[CategoriaCaixinha] | None:
        return None
    
def test_deve_alterar_uma_categoria(monkeypatch):
    repository = MockCategoriaCaixinhaRepository()
    alterar = AlterarCategoriaCaixinha(repository)
    def stub_alterar(categoria: CategoriaCaixinha):
        return True
    def stub_consultar(id:int = -1, desc:str = ""):
        if id == 1:
            categoria = CategoriaCaixinha(1, "TESTE", True, "SISTEMA")
            return categoria
        return None
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    categoria = CategoriaCaixinha(1, "TESTE", True, "SISTEMA")
    output = alterar.execute(categoria)
    assert output is True

def test_nao_deve_alterar_uma_categoria_invalida(monkeypatch):
    repository = MockCategoriaCaixinhaRepository()
    alterar = AlterarCategoriaCaixinha(repository)
    def stub_alterar(categoria: CategoriaCaixinha):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    categoria = CategoriaCaixinha(1, "", True, "SISTEMA")
    output = alterar.execute(categoria)
    assert isinstance(output, str)

def test_nao_deve_alterar_uma_categoria_nao_cadastrada():
    repository = MockCategoriaCaixinhaRepository()
    alterar = AlterarCategoriaCaixinha(repository)
    categoria = CategoriaCaixinha(1, "teste", True, "sistema")
    output = alterar.execute(categoria)
    assert output == "Categoria não cadastrada"

def test_nao_deve_alterar_uma_categoria_com_erro_no_repository(monkeypatch):
    repository = MockCategoriaCaixinhaRepository()
    alterar = AlterarCategoriaCaixinha(repository)
    def stub_consultar(id:int = -1, desc:str = ""):
        if id == 1:
            categoria = CategoriaCaixinha(1, "TESTE", True, "SISTEMA")
            return categoria
        return None
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    categoria = CategoriaCaixinha(1, "TESTE", True, "SISTEMA")
    output = alterar.execute(categoria)
    assert output == "Erro ao alterar categoria"
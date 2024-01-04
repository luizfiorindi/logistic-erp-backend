from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository
from src.domain.financeiro.caixinha.categoria_caixinha.salvar_categoria_caixinha import SalvarCategoriaCaixinha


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
    
def test_deve_salvar_uma_categoria(monkeypatch):
    repository = MockCategoriaCaixinhaRepository()
    salvar = SalvarCategoriaCaixinha(repository)
    def stub_salvar(categoria: CategoriaCaixinha):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    categoria = CategoriaCaixinha(1, "categoria teste", True, "sistema")
    output = salvar.execute(categoria)
    assert output is True

def test_nao_deve_salvar_uma_categoria_invalida(monkeypatch):
    repository = MockCategoriaCaixinhaRepository()
    salvar = SalvarCategoriaCaixinha(repository)
    def stub_salvar(categoria: CategoriaCaixinha):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    categoria = CategoriaCaixinha(1, "", True, "sistema")
    output = salvar.execute(categoria)
    assert isinstance(output, str)

def test_nao_deve_salvar_uma_categoria_com_erro_do_repository():
    repository = MockCategoriaCaixinhaRepository()
    salvar = SalvarCategoriaCaixinha(repository)
    categoria = CategoriaCaixinha(1, "categoria teste", True, "sistema")
    output = salvar.execute(categoria)
    assert output == "Erro ao salvar categoria"
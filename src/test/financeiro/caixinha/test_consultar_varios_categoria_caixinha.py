from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository
from src.domain.financeiro.caixinha.categoria_caixinha.consultar_varios_categoria_caixinha import ConsultarVariosCategoriaCaixinha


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
    
def test_deve_consultar_varias_categorias(monkeypatch):
    repository = MockCategoriaCaixinhaRepository()
    consultar_varios = ConsultarVariosCategoriaCaixinha(repository)
    def stub_consultar_varios():
        categorias = [
            CategoriaCaixinha(1, "cat 1", True, "sistema"),
            CategoriaCaixinha(2, "cat 2", True, "sistema"),
            CategoriaCaixinha(3, "cat 3", True, "sistema"),
        ]
        return categorias
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios.execute()
    assert isinstance(output, list)
    assert len(output) == 3
    assert isinstance(output[0], CategoriaCaixinha)

def test_nao_deve_consultar_varias_categorias_nao_cadastradas():
    repository = MockCategoriaCaixinhaRepository()
    consultar_varios = ConsultarVariosCategoriaCaixinha(repository)
    output = consultar_varios.execute()
    assert output == "Nenhuma categoria cadastrada"
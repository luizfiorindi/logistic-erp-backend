from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha import CategoriaCaixinha
from src.domain.financeiro.caixinha.categoria_caixinha.categoria_caixinha_repository import CategoriaCaixinhaRepository
from src.domain.financeiro.caixinha.categoria_caixinha.consultar_categoria_caixinha import ConsultarCategoriaCaixinha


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
    
def test_deve_consultar_uma_categoria_por_id(monkeypatch):
     repository = MockCategoriaCaixinhaRepository()
     consultar = ConsultarCategoriaCaixinha(repository)
     def stub_consultar(id: int, desc: str = ""):
         if id > 0:
            categoria = CategoriaCaixinha(id, desc, True, "")
            return categoria
         return None
     monkeypatch.setattr(repository, "consultar", stub_consultar)
     output = consultar.execute(id=1)
     assert isinstance(output, CategoriaCaixinha)

def test_deve_consultar_uma_categoria_por_descricao(monkeypatch):
     repository = MockCategoriaCaixinhaRepository()
     consultar = ConsultarCategoriaCaixinha(repository)
     def stub_consultar(id: int, desc: str = ""):
         if desc != "":
            categoria = CategoriaCaixinha(id, desc, True, "")
            return categoria
         return None
     monkeypatch.setattr(repository, "consultar", stub_consultar)
     output = consultar.execute(desc="teste")
     assert isinstance(output, CategoriaCaixinha)

def test_nao_deve_consultar_uma_categoria_sem_passar_nenhum_dos_parametros(monkeypatch):
     repository = MockCategoriaCaixinhaRepository()
     consultar = ConsultarCategoriaCaixinha(repository)
     def stub_consultar(id: int, desc: str = ""):
         categoria = CategoriaCaixinha(id, desc, True, "")
         return categoria
     monkeypatch.setattr(repository, "consultar", stub_consultar)
     output = consultar.execute()
     assert output == "Informe um parâmetro para consulta"

def test_nao_deve_consultar_uma_categoria_nao_cadastrada():
    repository = MockCategoriaCaixinhaRepository()
    consultar = ConsultarCategoriaCaixinha(repository)
    output = consultar.execute(id=1)
    assert output == "Categoria não encontrada"
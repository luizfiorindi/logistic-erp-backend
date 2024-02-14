from src.domain.gente_e_gestao.genero.genero import Genero
from src.domain.gente_e_gestao.genero.genero_repository import GeneroRepository
from src.domain.gente_e_gestao.genero.salvar_genero import SalvarGenero


class MockGeneroRepository(GeneroRepository):
    def salvar(self, genero: Genero, id_usuario: str) -> bool:
        return False
    def alterar(self, genero: Genero, id_usuario: str) -> bool:
        return False
    def excluir(self, id: int) -> bool:
        return False
    def consultar(self, id: int, descricao: str = "") -> Genero | None:
        return None
    def consultar_varios(self) -> list[Genero] | None:
        return None

def test_deve_salvar_um_genero(monkeypatch):
    repository = MockGeneroRepository()
    salvar = SalvarGenero(repository)
    def stub_salvar(genero, id_usuario):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    genero = Genero(1, "Teste", True)
    assert salvar.execute(genero, "SISTEMA") == True

def test_nao_deve_salvar_um_genero_invalido(monkeypatch):
    repository = MockGeneroRepository()
    salvar = SalvarGenero(repository)
    def stub_salvar(genero, id_usuario):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    genero = Genero(1, "", False)
    output = salvar.execute(genero, "SISTEMA")
    assert isinstance(output, str)

def test_nao_deve_salvar_um_genero_com_erro_do_repository():
    repository = MockGeneroRepository()
    salvar = SalvarGenero(repository)
    genero = Genero(1, "Teste", False)
    output = salvar.execute(genero, "SISTEMA")
    assert output == "Erro ao salvar gênero"
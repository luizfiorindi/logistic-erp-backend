from src.domain.gente_e_gestao.genero.excluir_genero import ExcluirGenero
from src.domain.gente_e_gestao.genero.genero import Genero
from src.domain.gente_e_gestao.genero.genero_repository import GeneroRepository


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

def test_deve_excluir_um_genero(monkeypatch):
    repository = MockGeneroRepository()
    excluir = ExcluirGenero(repository)
    def stub_consultar(id):
        return Genero(1, "Teste", True)
    def stub_excluir(id):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    assert excluir.execute(1) == True

def test_nao_deve_excluir_um_genero_nao_cadastrado():
    repository = MockGeneroRepository()
    excluir = ExcluirGenero(repository)
    output = excluir.execute(1)
    assert output == "Gênero não cadastrado"

def test_nao_deve_excluir_um_genero_com_erro_do_repository(monkeypatch):
    repository = MockGeneroRepository()
    excluir = ExcluirGenero(repository)
    def stub_consultar(id):
        return Genero(1, "Teste", True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(1)
    assert output == "Gênero não pode ser excluído"
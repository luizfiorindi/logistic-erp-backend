from src.domain.gente_e_gestao.genero.consultar_genero import ConsultarGenero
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

def test_deve_consultar_um_genero(monkeypatch):
    repository = MockGeneroRepository()
    consultar = ConsultarGenero(repository)
    def stub_consultar(id, desc):
        return Genero(1, "Teste", True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar.execute(1)
    assert isinstance(output, Genero)

def test_nao_deve_consultar_um_genero_nao_cadastrado():
    repository = MockGeneroRepository()
    consultar = ConsultarGenero(repository)
    output = consultar.execute(1)
    assert output == "Gênero não cadastrado"
from src.domain.gente_e_gestao.genero.consultar_varios_genero import ConsultarVariosGenero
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

def test_deve_consultar_varios_generos(monkeypatch):
    repository = MockGeneroRepository()
    consultar_varios = ConsultarVariosGenero(repository)
    def stub_consultar_varios():
        return [
            Genero(1, "Teste1", True),
            Genero(2, "Teste2", True),    
            Genero(3, "Teste3", True),
        ]
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios.execute()
    assert isinstance(output, list)
    assert len(output) == 3

def test_nao_deve_consultar_varios_generos_nao_cadastrados():
    repository = MockGeneroRepository()
    consultar_varios = ConsultarVariosGenero(repository)
    output = consultar_varios.execute()
    assert output == "Nenhum gênero cadastrado"
from src.domain.gente_e_gestao.genero.alterar_genero import AlterarGenero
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
    
def test_deve_alterar_um_genero(monkeypatch):
    repository = MockGeneroRepository()
    alterar = AlterarGenero(repository)
    def stub_alterar(genero, id_usuario):
        return True
    def stub_consultar(id):
        return Genero(1, "Teste", True)
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    genero = Genero(1, "Teste", True)
    output = alterar.execute(genero, "SISTEMA")
    assert output is True

def test_nao_deve_alterar_um_genero_invalido(monkeypatch):
    repository = MockGeneroRepository()
    alterar = AlterarGenero(repository)
    def stub_alterar(genero, id_usuario):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    genero = Genero(1, "", True)
    output = alterar.execute(genero, "SISTEMA")
    assert isinstance(output, str)

def test_nao_deve_alterar_um_genero_com_erro_do_repository(monkeypatch):
    repository = MockGeneroRepository()
    alterar = AlterarGenero(repository)
    def stub_consultar(id):
        return Genero(1, "Teste", True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    genero = Genero(1, "Teste", True)
    output = alterar.execute(genero, "SISTEMA")
    assert output == "Erro ao alterar gênero"

def test_nao_deve_alterar_um_genero_nao_cadastrado(monkeypatch):
    repository = MockGeneroRepository()
    alterar = AlterarGenero(repository)
    def stub_alterar(genero, id_usuario):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    genero = Genero(-1, "TESTE", True)
    output = alterar.execute(genero, "SISTEMA")
    assert output == "Gênero não cadastrado"
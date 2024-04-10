from src.domain.gente_e_gestao.colaborador.alterar_colaborador import AlterarColaborador
from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository import ColaboradorRepository


class MockColaboradorRepository(ColaboradorRepository):
    def salvar(self, colaborador: Colaborador, id_usuario: str) -> bool:
        return False
    
    def alterar(self, colaborador: Colaborador, id_usuario: str) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int) -> Colaborador | None:
        return None
    
    def consultar_varios(self, cpf: str | None = None, nome: str | None = None, id_status: int | None = None) -> list[Colaborador] | None:
        return None

ID_USUARIO = "SISTEMA"

def test_deve_alterar_um_colaborador(monkeypatch):
    repository = MockColaboradorRepository()
    alterar = AlterarColaborador(repository)
    def stub_alterar(colaborador, id_usuario):
        return True
    def stub_consultar(id):
        return Colaborador()
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    colaborador = Colaborador(nome="teste de teste", cpf="63060653003")
    output = alterar.execute(colaborador, ID_USUARIO)
    assert output is True

def test_nao_deve_alterar_um_colaborador_com_dados_invalidos(monkeypatch):
    repository = MockColaboradorRepository()
    alterar = AlterarColaborador(repository)
    def stub_alterar(colaborador, id_usuario):
        return True
    def stub_consultar(id):
        return Colaborador()
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    colaborador = Colaborador(nome="teste de teste", cpf="")
    output = alterar.execute(colaborador, ID_USUARIO)
    assert isinstance(output, str)

def test_nao_deve_alterar_um_colaborador_nao_cadastrado(monkeypatch):
    repository = MockColaboradorRepository()
    alterar = AlterarColaborador(repository)
    def stub_alterar(colaborador, id_usuario):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    colaborador = Colaborador(nome="teste de teste", cpf="63060653003")
    output = alterar.execute(colaborador, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Colaborador não cadastrado"

def test_nao_deve_alterar_um_colaborador_com_erro_do_repository(monkeypatch):
    repository = MockColaboradorRepository()
    alterar = AlterarColaborador(repository)
    def stub_consultar(id):
        return Colaborador()
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    colaborador = Colaborador(nome="teste de teste", cpf="63060653003")
    output = alterar.execute(colaborador, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Erro ao alterar colaborador"
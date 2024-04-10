from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository import ColaboradorRepository
from src.domain.gente_e_gestao.colaborador.salvar_colaborador import SalvarColaborador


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

def test_deve_salvar_um_colaborador(monkeypatch):
    repository = MockColaboradorRepository()
    salvar = SalvarColaborador(repository)
    def stub_salvar(colaborador, id_usuario):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    colaborador = Colaborador(nome="teste de teste", cpf="63060653003")
    output = salvar.execute(colaborador, ID_USUARIO)
    assert output is True

def test_nao_deve_salvar_um_colaborador_com_cpf_ja_cadastrado(monkeypatch):
    repository = MockColaboradorRepository()
    salvar = SalvarColaborador(repository)
    def stub_salvar(colaborador, id_usuario):
        return True
    def stub_consultar_varios(cpf):
        return Colaborador()
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    colaborador = Colaborador(nome="teste de teste", cpf="63060653003")
    output = salvar.execute(colaborador, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "CPF já cadastrado para outro colaborador"

def test_nao_deve_salvar_um_colaborador_com_dados_invalidos(monkeypatch):
    repository = MockColaboradorRepository()
    salvar = SalvarColaborador(repository)
    def stub_salvar(colaborador, id_usuario):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    colaborador = Colaborador()
    output = salvar.execute(colaborador, ID_USUARIO)
    assert isinstance(output, str)

def test_nao_deve_salvar_um_colaborador_com_erro_no_repository():
    repository = MockColaboradorRepository()
    salvar = SalvarColaborador(repository)
    colaborador = Colaborador(nome="teste de teste", cpf="63060653003")
    output = salvar.execute(colaborador, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Erro ao salvar colaborador"
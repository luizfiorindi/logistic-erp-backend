from src.domain.gente_e_gestao.status_colaborador.salvar_status_colaborador import SalvarStatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador import StatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository import StatusColaboradorRepository


class MockStatusColaboradorRepository(StatusColaboradorRepository):
    def salvar(self, status_colaborador: StatusColaborador, id_usuario: str) -> bool:
        return False
    
    def alterar(self, status_colaborador: StatusColaborador, id_usuario: str) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int, desc: str = "") -> StatusColaborador | None:
        return None
    
    def consultar_varios(self) -> list[StatusColaborador] | None:
        return None
    
def test_deve_salvar_um_status_colaborador(monkeypatch):
    repository = MockStatusColaboradorRepository()
    salvar = SalvarStatusColaborador(repository)
    def stub_salvar(stc, id):
        return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    status_colaborador = StatusColaborador(1, "teste", True, True)
    output = salvar.execute(status_colaborador, "SISTEMA")
    assert output is True

def test_nao_deve_salvar_um_status_colaborador_com_descricao_invalida(monkeypatch):
    repository = MockStatusColaboradorRepository()
    salvar = SalvarStatusColaborador(repository)
    def stub_salvar(stc, id):
       return True
    monkeypatch.setattr(repository, "salvar", stub_salvar)
    status_colaborador = StatusColaborador(1, "", True, True)
    output = salvar.execute(status_colaborador, "SISTEMA")
    assert isinstance(output, str)

def test_nao_deve_salvar_um_status_colaborador_com_erro_do_repository(monkeypatch):
    repository = MockStatusColaboradorRepository()
    salvar = SalvarStatusColaborador(repository)
    status_colaborador = StatusColaborador(1, "teste", True, True)
    output = salvar.execute(status_colaborador, "SISTEMA")
    assert output == "Erro ao salvar status colaborador"
from src.domain.gente_e_gestao.status_colaborador.consultar_status_colaborador import ConsultarStatusColaborador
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
    
def test_deve_consultar_um_status_colaborador(monkeypatch):
    repository = MockStatusColaboradorRepository()
    consultar = ConsultarStatusColaborador(repository)
    def stub_consultar(id, desc):
        return StatusColaborador(1, "teste", True, True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar.execute(1)
    assert isinstance(output, StatusColaborador)
    assert output.id == 1
    assert output.descricao == "TESTE"
    assert output.ativo is True
    assert output.recebe_salario is True

def test_nao_deve_consultar_um_status_colaborador_nao_cadastrado():
    repository = MockStatusColaboradorRepository()
    consultar = ConsultarStatusColaborador(repository)
    output = consultar.execute(1)
    assert output == "Status colaborador não cadastrado"
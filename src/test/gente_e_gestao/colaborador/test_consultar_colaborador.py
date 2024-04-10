from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository import ColaboradorRepository
from src.domain.gente_e_gestao.colaborador.consultar_colaborador import ConsultarColaborador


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

def test_deve_consultar_um_colaborador(monkeypatch):
    repository = MockColaboradorRepository()
    consultar = ConsultarColaborador(repository)
    def stub_consultar(id):
        return Colaborador()
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar.execute(1)
    assert isinstance(output, Colaborador)

def test_nao_deve_consultar_um_colaborador_nao_cadastrado():
    repository = MockColaboradorRepository()
    consultar = ConsultarColaborador(repository)
    output = consultar.execute(1)
    assert isinstance(output, str)
    assert output == "Colaborador não cadastrado"
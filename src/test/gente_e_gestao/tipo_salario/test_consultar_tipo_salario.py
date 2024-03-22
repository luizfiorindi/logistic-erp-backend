from src.domain.gente_e_gestao.tipo_salario.consultar_tipo_salario import ConsultarTipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario import TipoSalario
from src.domain.gente_e_gestao.tipo_salario.tipo_salario_repository import TipoSalarioRepository


class MockTipoSalarioRepository(TipoSalarioRepository):
    def salvar(self, tipo_salario: TipoSalario, id_usuario: str) -> bool:
        return False
    
    def alterar(self, tipo_salario: TipoSalario, id_usuario: str) -> bool:
        return False
    
    def excluir(self, id:int) -> bool:
        return False
    
    def consultar(self, id: int, desc: str = '') -> TipoSalario | None:
        return None
    
    def consultar_varios(self) -> list[TipoSalario] | None:
        return None

def test_deve_consultar_um_tipo_de_salario(monkeypatch):
    repository = MockTipoSalarioRepository()
    consultar = ConsultarTipoSalario(repository)
    id = 1
    def stub_consultar(id, desc):
        return TipoSalario(1, "teste", True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar.execute(id)
    assert isinstance(output, TipoSalario)
    assert output.ativo is True
    assert output.descricao == "TESTE"
    assert output.id == 1

def test_nao_deve_consultar_um_tipo_de_salario_nao_cadastrado():
    repository = MockTipoSalarioRepository()
    consultar = ConsultarTipoSalario(repository)
    id = 1
    output = consultar.execute(id)
    assert isinstance(output, str)
    assert output == "Tipo de salário não cadastrado"
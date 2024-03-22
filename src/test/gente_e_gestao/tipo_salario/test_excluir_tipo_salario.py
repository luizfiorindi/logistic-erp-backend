from src.domain.gente_e_gestao.tipo_salario.excluir_tipo_salario import ExcluirTipoSalario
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

def test_deve_excluir_um_tipo_de_salario(monkeypatch):
    repository = MockTipoSalarioRepository()
    excluir = ExcluirTipoSalario(repository)
    id = 1
    def stub_excluir(id):
        return True
    def stub_consultar(id):
        return TipoSalario(1, "teste", True)
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    assert excluir.execute(id) is True

def test_nao_deve_excluir_um_tipo_de_salario_nao_cadastrado(monkeypatch):
    repository = MockTipoSalarioRepository()
    excluir = ExcluirTipoSalario(repository)
    id = 1
    def stub_excluir(id):
        return True
    monkeypatch.setattr(repository, "excluir", stub_excluir)
    output = excluir.execute(id)
    assert isinstance(output, str)
    assert output == "Tipo de salário não cadastrado"

def test_nao_deve_excluir_um_tipo_de_salario_para_erro_no_repository(monkeypatch):
    repository = MockTipoSalarioRepository()
    excluir = ExcluirTipoSalario(repository)
    id = 1
    def stub_consultar(id):
        return TipoSalario(1, "teste", True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = excluir.execute(id)
    assert isinstance(output, str)
    assert output == "Erro ao excluir tipo de salário"
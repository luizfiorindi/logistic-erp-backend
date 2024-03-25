from src.domain.gente_e_gestao.tipo_salario.alterar_tipo_salario import AlterarTipoSalario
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
    
ID_USUARIO = "SISTEMA"

def test_deve_alterar_um_tipo_de_salario(monkeypatch):
    repository = MockTipoSalarioRepository()
    alterar = AlterarTipoSalario(repository)
    tipo_salario = TipoSalario(1, "teste", True)
    def stub_alterar(tipo_salario, id_usuario):
        return True
    def stub_consultar(id):
        return TipoSalario(1, "teste", True)
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    assert alterar.execute(tipo_salario, ID_USUARIO) is True

def test_nao_deve_alterar_um_tipo_de_salario_com_dados_invalidos(monkeypatch):
    repository = MockTipoSalarioRepository()
    alterar = AlterarTipoSalario(repository)
    tipo_salario = TipoSalario(1, "", True)
    def stub_alterar(tipo_salario, id_usuario):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    output = alterar.execute(tipo_salario, ID_USUARIO)
    assert isinstance(output, str)

def test_nao_deve_alterar_um_tipo_de_salario_para_erro_do_repository(monkeypatch):
    repository = MockTipoSalarioRepository()
    alterar = AlterarTipoSalario(repository)
    tipo_salario = TipoSalario(1, "teste", True)
    def stub_consultar(id):
        return TipoSalario(1, "teste", True)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar.execute(tipo_salario, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Erro ao alterar tipo de salário"

def test_nao_deve_alterar_um_tipo_de_salario_nao_cadastrado(monkeypatch):
    repository = MockTipoSalarioRepository()
    alterar = AlterarTipoSalario(repository)
    tipo_salario = TipoSalario(1, "teste", True)
    def stub_alterar(tipo_salario, id_usuario):
        return True
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    output = alterar.execute(tipo_salario, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Tipo de salário não cadastrado"
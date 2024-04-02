from src.domain.gente_e_gestao.tipo_contrato.alterar_tipo_contrato import AlterarTipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository import TipoContratoRepository


class MockTipoContratoRepository(TipoContratoRepository):
    def salvar(self, tipo_contrato: TipoContrato, id_usuario:str) -> bool:
        return False
    
    def alterar(self, tipo_contrato: TipoContrato, id_usuario:str) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int, desc: str = "") -> TipoContrato | None:
        return None
    
    def consultar_varios(self) -> list[TipoContrato] | None:
        return None
    
ID_USUARIO = "SISTEMA"

def test_deve_alterar_um_tipo_de_contrato_cadastrado_e_validado(monkeypatch):
    repository = MockTipoContratoRepository()
    alterar = AlterarTipoContrato(repository)
    tipo_contrato = TipoContrato(1, "teste", True)
    def stub_consultar(id):
        return tipo_contrato
    def stub_alterar(tc, id_usuario):
        return True
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    output = alterar.execute(tipo_contrato, ID_USUARIO)
    assert output is True

def test_nao_deve_alterar_um_tipo_de_contrato_invalido(monkeypatch):
    repository = MockTipoContratoRepository()
    alterar = AlterarTipoContrato(repository)
    tipo_contrato = TipoContrato(1, "", True)
    def stub_consultar(id):
        return tipo_contrato
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar.execute(tipo_contrato, ID_USUARIO)
    assert isinstance(output, str)

def test_nao_deve_alterar_um_tipo_de_contrato_nao_cadastrado():
    repository = MockTipoContratoRepository()
    alterar = AlterarTipoContrato(repository)
    tipo_contrato = TipoContrato(1, "teste", True)
    output = alterar.execute(tipo_contrato, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Tipo de contrato não cadastrado"
    
def test_nao_deve_alterar_um_tipo_de_com_erro_no_repository(monkeypatch):
    repository = MockTipoContratoRepository()
    alterar = AlterarTipoContrato(repository)
    tipo_contrato = TipoContrato(1, "teste", True)
    def stub_consultar(id):
        return tipo_contrato
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar.execute(tipo_contrato, ID_USUARIO)
    assert isinstance(output, str)
    assert output == "Erro ao alterar tipo de contrato"
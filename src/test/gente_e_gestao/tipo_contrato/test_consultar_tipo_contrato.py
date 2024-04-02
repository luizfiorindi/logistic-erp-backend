from src.domain.gente_e_gestao.tipo_contrato.consultar_tipo_contrato import ConsultarTipoContrato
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
    
def test_deve_consultar_um_tipo_de_contrato(monkeypatch):
    repository = MockTipoContratoRepository()
    consultar = ConsultarTipoContrato(repository)
    tipo_contrato = TipoContrato(1, "teste", True)
    def stub_consultar(id, desc):
        return tipo_contrato
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = consultar.execute(tipo_contrato.id)
    assert isinstance(output, TipoContrato)
    assert output.id == tipo_contrato.id
    assert output.descricao == tipo_contrato.descricao
    assert output.ativo == tipo_contrato.ativo

def test_nao_deve_consultar_um_tipo_de_contrato_nao_cadastrado():
    repository = MockTipoContratoRepository()
    consultar = ConsultarTipoContrato(repository)
    id = 1
    output = consultar.execute(id)
    assert isinstance(output, str)
    assert output == "Tipo de contrato não cadastrado"
    
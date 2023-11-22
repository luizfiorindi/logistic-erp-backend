from src.domain.financeiro.contas_bancaria.consultar_varios_conta_bancaria import ConsultarVariosContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository import ContaBancariaRepository


class MockContaBancariaRepository(ContaBancariaRepository):
    def salvar(self, conta_bancaria: ContaBancaria) -> bool:
        return False
    
    def alterar(self, conta_bancaria: ContaBancaria) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def consultar(self, id: int) -> ContaBancaria | None:
        return None
    
    def consultar_varios(self) -> list[ContaBancaria] | None:
        return None
    
def test_deve_consultar_varias_contas_bancaria(monkeypatch):
    repository = MockContaBancariaRepository()
    consultar_varios_conta_bancaria = ConsultarVariosContaBancaria(repository)
    contas_bancaria = [
        ContaBancaria(1, 341, "Banco Itaú", "0123-2", True), 
        ContaBancaria(2, 1, "Banco do Brasil", "3215-0", True),
    ]
    def stub_consultar_varios() -> list[ContaBancaria] | None:
        return contas_bancaria
    monkeypatch.setattr(repository, "consultar_varios", stub_consultar_varios)
    output = consultar_varios_conta_bancaria.execute()
    assert isinstance(output, list)
    assert len(output) == 2

def test_nao_deve_consultar_varias_contas_bancaria(monkeypatch):
    repository = MockContaBancariaRepository()
    consultar_varios_conta_bancaria = ConsultarVariosContaBancaria(repository)
    output = consultar_varios_conta_bancaria.execute()
    assert output == "Nenhuma conta bancária cadastrada"

from src.domain.financeiro.contas_bancaria.alterar_conta_bancaria import AlterarContaBancaria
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
    
def test_deve_alterar_uma_conta_bancaria(monkeypatch):
    repository = MockContaBancariaRepository()
    alterar_conta_bancaria = AlterarContaBancaria(repository)
    conta_bancaria = ContaBancaria(1, 341, "Banco Itaú", "0123-2", True)
    def stub_alterar(conta_bancaria:ContaBancaria) -> bool:
        return True
    def stub_consultar(id:int) -> ContaBancaria | None:
        return conta_bancaria
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar_conta_bancaria.execute(conta_bancaria)
    assert output is True

def test_nao_deve_alterar_uma_conta_bancaria_sem_descricao(monkeypatch):
    repository = MockContaBancariaRepository()
    alterar_conta_bancaria = AlterarContaBancaria(repository)
    conta_bancaria = ContaBancaria(1, 341, "", "0123-2", True)
    def stub_alterar(conta_bancaria:ContaBancaria) -> bool:
        return True
    def stub_consultar(id:int) -> ContaBancaria | None:
        return conta_bancaria
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar_conta_bancaria.execute(conta_bancaria)
    assert isinstance(output, str)

def test_nao_deve_alterar_uma_conta_bancaria_sem_conta(monkeypatch):
    repository = MockContaBancariaRepository()
    alterar_conta_bancaria = AlterarContaBancaria(repository)
    conta_bancaria = ContaBancaria(1, 341, "Banco Itaú", "", True)
    def stub_alterar(conta_bancaria:ContaBancaria) -> bool:
        return True
    def stub_consultar(id:int) -> ContaBancaria | None:
        return conta_bancaria
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar_conta_bancaria.execute(conta_bancaria)
    assert isinstance(output, str)

def test_nao_deve_alterar_uma_conta_bancaria_nao_cadastrada(monkeypatch):
    repository = MockContaBancariaRepository()
    alterar_conta_bancaria = AlterarContaBancaria(repository)
    conta_bancaria = ContaBancaria(1, 341, "Banco Itaú", "0123-2", True)
    def stub_alterar(conta_bancaria:ContaBancaria) -> bool:
        return True
    def stub_consultar(id:int) -> ContaBancaria | None:
        return None
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar_conta_bancaria.execute(conta_bancaria)
    assert output == "Conta bancária não cadastrada"

def test_nao_deve_alterar_uma_conta_bancaria_com_erro_no_repository(monkeypatch):
    repository = MockContaBancariaRepository()
    alterar_conta_bancaria = AlterarContaBancaria(repository)
    conta_bancaria = ContaBancaria(1, 341, "Banco Itaú", "0123-2", True)
    def stub_alterar(conta_bancaria:ContaBancaria) -> bool:
        return False
    def stub_consultar(id:int) -> ContaBancaria | None:
        return conta_bancaria
    monkeypatch.setattr(repository, "alterar", stub_alterar)
    monkeypatch.setattr(repository, "consultar", stub_consultar)
    output = alterar_conta_bancaria.execute(conta_bancaria)
    assert output == "Erro ao alterar conta bancária"
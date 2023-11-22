import pytest
from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository_database import ContaBancariaRepositoryDataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


connection = PyodbcConnection()
try:
    isConnect = connection.execute("select 1", [])
except:
    isConnect = False
pytestmark = pytest.mark.skipif(isConnect == False, reason="Depende de rede e banco de dados")

def test_deve_salvar_uma_conta_bancaria():
    repository = ContaBancariaRepositoryDataBase(connection)
    conta_bancaria = ContaBancaria(None, 1, "Conta teste", "0123-8", False)
    output = repository.salvar(conta_bancaria)
    output2 = repository.consultar_varios()
    if output2 is not None:
        for value in output2:
            if value.descricao == conta_bancaria.descricao and value.conta == conta_bancaria.conta:
                repository.excluir(value.id)
    assert output == True

def test_deve_consultar_varias_conta_bancaria():
    repository = ContaBancariaRepositoryDataBase(connection)
    conta_bancaria1 = ContaBancaria(None, 1, "Conta teste", "0123-8", False)
    conta_bancaria2 = ContaBancaria(None, 1, "Conta teste2", "01112-0", False)
    repository.salvar(conta_bancaria1)
    repository.salvar(conta_bancaria2)
    output = repository.consultar_varios()
    if output is not None:
        for value in output:
            if value.descricao == conta_bancaria1.descricao and value.conta == conta_bancaria1.conta:
                repository.excluir(value.id)
            if value.descricao == conta_bancaria2.descricao and value.conta == conta_bancaria2.conta:
                repository.excluir(value.id)    
    assert output is not None
    assert len(output) == 2

def test_deve_alterar_uma_conta_bancaria_e_consultar():
    repository = ContaBancariaRepositoryDataBase(connection)
    conta_bancaria = ContaBancaria(None, 1, "Conta teste", "0123-8", False)
    repository.salvar(conta_bancaria)
    contas_bancaria = repository.consultar_varios()
    id = 0
    if contas_bancaria is not None:
        for value in contas_bancaria:
            if value.descricao == conta_bancaria.descricao and value.conta == conta_bancaria.conta:
                id = value.id
    conta_alterada = ContaBancaria(id, 1, "Conta teste", "0123-8", True)            
    output = repository.alterar(conta_alterada)
    output2 = repository.consultar(id)
    repository.excluir(id)
    assert output is True
    assert output2 is not None
    assert output2.conta == conta_alterada.conta
    assert output2.descricao == conta_alterada.descricao
    assert output2.ativo == conta_alterada.ativo

def test_nao_deve_consultar_uma_conta_bancaria_nao_cadastrada():
    repository = ContaBancariaRepositoryDataBase(connection)
    output = repository.consultar(-1)
    assert output is None
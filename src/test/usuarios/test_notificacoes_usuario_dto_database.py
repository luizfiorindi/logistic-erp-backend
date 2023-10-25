import pytest
from src.domain.usuarios.notificacao_usuario import NotificacaoUsuario
from src.domain.usuarios.notificacoes_usuario_dto_database import NotificacoesUsuarioDTODataBase
from src.infra.database.pyodbc_connection import PyodbcConnection


connection = PyodbcConnection()
try:
    isConnect = connection.execute("select 1", [])
except:
    isConnect = False
pytestmark = pytest.mark.skipif(isConnect == False, reason="Depende de rede e banco de dados")

def test_deve_consultar_notificacoes_para_um_usuario():
    notificacoes_dto = NotificacoesUsuarioDTODataBase(connection)
    notificacoes = notificacoes_dto.consultar_notificacoes("sistema")
    assert isinstance(notificacoes, list)

def test_deve_consultar_notificacoes_de_um_usuario():
    notificacoes_dto = NotificacoesUsuarioDTODataBase(connection)
    notificacoes = notificacoes_dto.consultar_notificacoes_usuario("sistema")
    assert isinstance(notificacoes, list)

def test_nao_deve_consultar_notificacoes_de_um_usuario_sem_notificacoes():
    notificacoes_dto = NotificacoesUsuarioDTODataBase(connection)
    notificacoes = notificacoes_dto.consultar_notificacoes_usuario("invalido")
    assert notificacoes is None

def test_deve_adicionar_e_remover_uma_notificacao_para_um_usuario():
    notificacoes_dto = NotificacoesUsuarioDTODataBase(connection)
    notificacoes = notificacoes_dto.consultar_notificacoes("sistema")
    notificacao = notificacoes[0] if notificacoes is not None else NotificacaoUsuario(1, "Teste", "Teste")
    add_retorno = notificacoes_dto.adicionar_notificacao(notificacao, "sistema", "sistema")
    nts_usuario = notificacoes_dto.consultar_notificacoes_usuario("sistema")
    nt_usuario = NotificacaoUsuario(0, "teste", "teste", 0)
    if nts_usuario is not None:
        for nt in nts_usuario:
            if nt.id == notificacao.id:
                nt_usuario = nt
    rem_retorno = notificacoes_dto.remover_notificacao(nt_usuario)
    assert add_retorno
    assert rem_retorno

def test_nao_deve_adicionar_uma_notificacao_invalida():
    notificacoes_dto = NotificacoesUsuarioDTODataBase(connection)
    notificacao = NotificacaoUsuario(0, "Teste", "Teste")
    retorno = notificacoes_dto.adicionar_notificacao(notificacao, "sistema", "sistema")
    assert retorno == False

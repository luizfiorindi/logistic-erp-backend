from src.domain.usuarios.notificacao_usuario import NotificacaoUsuario
from src.domain.usuarios.notificacoes_usuario_controller import NotificacoesUsuarioController
from src.domain.usuarios.notificacoes_usuario_dto import NotificacoesUsuarioDTO


class MockNotificacoesUsuarioDTO(NotificacoesUsuarioDTO):
    def consultar_notificacoes(self, id_usuario: str) -> list[NotificacaoUsuario] | None:
        return None
    
    def consultar_notificacoes_usuario(self, id_usuario: str) -> list[NotificacaoUsuario] | None:
        return None
    
    def adicionar_notificacao(self, notificacao: NotificacaoUsuario, id_usuario:str, id_usuario_adm:str) -> bool:
        return False
    
    def remover_notificacao(self, notificacao: NotificacaoUsuario) -> bool:
        return False

def test_deve_consultar_notificacoes_para_um_usuario(monkeypatch):
    nu_dto = MockNotificacoesUsuarioDTO()
    nu_controller = NotificacoesUsuarioController(nu_dto)
    def stub_consultar_notificacoes(id_usuario:str):
        notificacoes = []
        notificacoes.append(NotificacaoUsuario(1, "N 1", "desc 1"))
        notificacoes.append(NotificacaoUsuario(1, "N 2", "desc 2"))
        notificacoes.append(NotificacaoUsuario(1, "N 3", "desc 3"))
        return notificacoes
    monkeypatch.setattr(nu_dto, "consultar_notificacoes", stub_consultar_notificacoes)
    notificacoes = nu_controller.consultar_notificacoes("usuario")
    assert isinstance(notificacoes, list)

def test_nao_deve_consultar_notificacoes_para_um_usuario():
    nu_dto = MockNotificacoesUsuarioDTO()
    nu_controller = NotificacoesUsuarioController(nu_dto)
    notificacoes = nu_controller.consultar_notificacoes("usuario")
    assert isinstance(notificacoes, str)

def test_deve_consultar_notificacoes_de_um_usuario(monkeypatch):
    nu_dto = MockNotificacoesUsuarioDTO()
    nu_controller = NotificacoesUsuarioController(nu_dto)
    def stub_consultar_notificacoes_usuario(id_usuario:str):
        notificacoes = []
        notificacoes.append(NotificacaoUsuario(1, "N 1", "desc 1"))
        notificacoes.append(NotificacaoUsuario(1, "N 2", "desc 2"))
        return notificacoes
    monkeypatch.setattr(nu_dto, "consultar_notificacoes_usuario", stub_consultar_notificacoes_usuario)
    notificacoes = nu_controller.consultar_notificacoes_usuario('usuario')
    assert isinstance(notificacoes, list)

def test_nao_deve_consultar_notificacoes_de_um_usuario():
    nu_dto = MockNotificacoesUsuarioDTO()
    nu_controller = NotificacoesUsuarioController(nu_dto)
    notificacoes = nu_controller.consultar_notificacoes_usuario('usuario')
    assert isinstance(notificacoes, str)

def test_deve_adicionar_notificacao_para_um_usuario(monkeypatch):
    nu_dto = MockNotificacoesUsuarioDTO()
    nu_controller = NotificacoesUsuarioController(nu_dto)
    notificacao = NotificacaoUsuario(1, "Teste", "Teste")
    def stub_adicionar_notificacao(notificacao, id_usuario, id_usuario_adm):
        return True
    monkeypatch.setattr(nu_dto, "adicionar_notificacao", stub_adicionar_notificacao)
    assert nu_controller.adicionar_notificacao(notificacao, 'usuario', 'adm')

def test_nao_deve_adicionar_notificacao_para_um_usuario():
    nu_dto = MockNotificacoesUsuarioDTO()
    nu_controller = NotificacoesUsuarioController(nu_dto)
    notificacao = NotificacaoUsuario(1, "Teste", "Teste")
    retorno = nu_controller.adicionar_notificacao(notificacao, 'usuario', 'adm')
    assert isinstance(retorno, str)

def test_nao_deve_adicionar_notificacao_repetida_para_um_usuario(monkeypatch):
    nu_dto = MockNotificacoesUsuarioDTO()
    nu_controller = NotificacoesUsuarioController(nu_dto)
    notificacao = NotificacaoUsuario(1, "Teste", "Teste")
    notificacao2 = NotificacaoUsuario(2, "Teste", "Teste")
    def stub_consultar_notificacoes_usuario(id_usuario):
        return [notificacao, notificacao2]
    def stub_adicionar_notificacao(notificacao, id_usuario, id_usuario_adm):
        return True
    monkeypatch.setattr(nu_dto, "consultar_notificacoes_usuario", stub_consultar_notificacoes_usuario)
    monkeypatch.setattr(nu_dto, "adicionar_notificacao", stub_adicionar_notificacao)
    retorno = nu_controller.adicionar_notificacao(notificacao, 'usuario', 'adm')
    assert isinstance(retorno, str)

def test_deve_remover_uma_notificacao_de_um_usuario(monkeypatch):
    nu_dto = MockNotificacoesUsuarioDTO()
    nu_controller = NotificacoesUsuarioController(nu_dto)
    def stub_remover_notificacao(notificacao):
        return True
    notificacao = NotificacaoUsuario(1, "Teste", "Teste")
    monkeypatch.setattr(nu_dto, "remover_notificacao", stub_remover_notificacao)
    assert nu_controller.remover_notificacao(notificacao)

def test_nao_deve_remover_uma_notificacao_de_um_usuario():
    nu_dto = MockNotificacoesUsuarioDTO()
    nu_controller = NotificacoesUsuarioController(nu_dto)
    notificacao = NotificacaoUsuario(1, "Teste", "Teste")
    retorno = nu_controller.remover_notificacao(notificacao)
    assert isinstance(retorno, str)


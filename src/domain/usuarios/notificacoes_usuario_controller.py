from src.domain.usuarios.notificacao_usuario import NotificacaoUsuario
from src.domain.usuarios.notificacoes_usuario_dto import NotificacoesUsuarioDTO


class NotificacoesUsuarioController:
    def __init__(self, notificacoes_usuario_dto:NotificacoesUsuarioDTO) -> None:
        self.notificacoes_usuario_dto = notificacoes_usuario_dto

    def consultar_notificacoes(self, id_usuario:str) -> list[NotificacaoUsuario] | str:
        notificacoes = self.notificacoes_usuario_dto.consultar_notificacoes(id_usuario)
        if notificacoes is None:
            return "Notificações não disponíveis"
        return notificacoes
    
    def consultar_notificacoes_usuario(self, id_usuario:str) -> list[NotificacaoUsuario] | str:
        notificacoes = self.notificacoes_usuario_dto.consultar_notificacoes_usuario(id_usuario)
        if notificacoes is None:
            return "Usuário não possui notificações"
        return notificacoes
    
    def adicionar_notificacao(self, notificacao:NotificacaoUsuario, id_usuario:str, id_usuario_adm:str) -> bool | str:
        id_usuario = id_usuario.upper()
        notificacoes = self.notificacoes_usuario_dto.consultar_notificacoes_usuario(id_usuario)
        if notificacoes is not None:
            for n in notificacoes:
                if n.id == notificacao.id:
                    return "Notificação já adicionada para o usuário"

        retorno = self.notificacoes_usuario_dto.adicionar_notificacao(notificacao, id_usuario, id_usuario_adm)
        if not retorno:
            return "Erro ao adicionar notificação"
        return True
    
    def remover_notificacao(self, notificacao:NotificacaoUsuario) -> bool | str:
        retorno = self.notificacoes_usuario_dto.remover_notificacao(notificacao)
        if not retorno:
            return "Erro ao remover notificação"
        return True
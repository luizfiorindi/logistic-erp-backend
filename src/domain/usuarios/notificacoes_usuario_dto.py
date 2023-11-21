from abc import ABC, abstractmethod

from src.domain.usuarios.notificacao_usuario import NotificacaoUsuario


class NotificacoesUsuarioDTO(ABC):
    @abstractmethod
    def consultar_notificacoes(self, id_usuario:str) -> list[NotificacaoUsuario] | None:...

    @abstractmethod
    def consultar_notificacoes_usuario(self, id_usuario:str) -> list[NotificacaoUsuario] | None:...

    @abstractmethod
    def adicionar_notificacao(self, notificacao:NotificacaoUsuario, id_usuario:str, id_usuario_adm:str) -> bool:...

    @abstractmethod
    def remover_notificacao(self, notificacao:NotificacaoUsuario) -> bool:...
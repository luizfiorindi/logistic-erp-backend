from abc import ABC, abstractmethod


class AuthDTO(ABC):
    @abstractmethod
    def valida_login(self, id_usuario: str, senha: str) -> dict: ...

    @abstractmethod
    def altera_senha(self, id_usuario: str, senha_atual: str, senha_nova: str) -> bool | str: ...

    @abstractmethod
    def get_usuario_acessos(self, id_usuario: str) -> dict | None: ...

    @abstractmethod
    def gera_token_recupera_senha(self, id_usuario: str, ip: str) -> None | str: ...

    @abstractmethod
    def valida_token_senha(self, id_usuario: str, token: str) -> bool: ...

    @abstractmethod
    def altera_senha_token(self, id_usuario: str, nova_senha: str) -> bool | str: ...

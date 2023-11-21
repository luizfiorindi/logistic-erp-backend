from src.domain.auth.auth_controller import AuthController


class NotificacoesUsuarioAPIAcessos:
    def __init__(self, auth_controller:AuthController) -> None:
        self.__auth_controller = auth_controller

    def default(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        menu_ti = usuario_acessos.get("cMENU_TI_PA")
        ti = usuario_acessos.get("cTI_PA")
        if not menu_ti == "1" and not ti == "1":
            return False
        return True
    
    def consultar(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        menu_ti = usuario_acessos.get("cMENU_TI_PA")
        if not menu_ti == "1":
            return False
        return True
    
    def consultar_usuario(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        menu_ti = usuario_acessos.get("cMENU_TI_PA")
        if not menu_ti == "1":
            return False
        return True
    
    def adicionar(self, id_usuario:str) -> bool:
        return self.default(id_usuario)
    
    def remover(self, id_usuario:str) -> bool:
        return self.default(id_usuario)
from src.domain.auth.auth_controller import AuthController


class BancoAPIAcessos:
    def __init__(self, auth_controller: AuthController) -> None:
        self.__auth_controller = auth_controller

    def default(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        menu_financeiro = usuario_acessos.get("cMENU_FINANCEIRO_PA")
        financeiro = usuario_acessos.get("cFINANCEIRO_PA")
        if not menu_financeiro == "1" and not financeiro == "1":
            return False
        return True
    
    def salvar(self, id_usuario:str) -> bool:
        return self.default(id_usuario)
    
    def alterar(self, id_usuario:str) -> bool:
        return self.default(id_usuario)
    
    def consultar(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        menu_financeiro = usuario_acessos.get("cMENU_FINANCEIRO_PA")
        menu_gente_gestao = usuario_acessos.get("cMENU_RH_PA")
        if not menu_financeiro == "1" and not menu_gente_gestao == "1":
            return False
        return True
    
    def consultar_varios(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        menu_financeiro = usuario_acessos.get("cMENU_FINANCEIRO_PA")
        menu_gente_gestao = usuario_acessos.get("cMENU_RH_PA")
        if not menu_financeiro == "1" and not menu_gente_gestao == "1":
            return False
        return True
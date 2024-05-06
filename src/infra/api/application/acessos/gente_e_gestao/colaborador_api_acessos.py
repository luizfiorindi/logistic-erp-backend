from src.domain.auth.auth_controller import AuthController


class ColaboradorAPIAcessos:
    def __init__(self, auth_controller:AuthController) -> None:
        self.__auth_controller = auth_controller

    def default(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        gente_e_gestao = usuario_acessos.get("cRH_PA")
        menu_gente_e_gestao = usuario_acessos.get("cMENU_RH_PA")
        if not gente_e_gestao == "1" and not menu_gente_e_gestao == "1":
            return False
        return True
    
    def salvar(self, id_usuario:str) -> bool:
        return self.default(id_usuario)

    def consultar_varios(self, id_usuario:str):
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        menu_gente_e_gestao = usuario_acessos.get("cMENU_RH_PA")
        menu_financeiro = usuario_acessos.get("cMENU_FINANCEIRO_PA")
        if not menu_gente_e_gestao == "1" and not menu_financeiro == "1":
            return False
        return True 
    
    def alterar(self, id_usuario:str) -> bool:
        return self.default(id_usuario)

    def consultar(self, id_usuario:str):
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        menu_gente_e_gestao = usuario_acessos.get("cMENU_RH_PA")
        menu_financeiro = usuario_acessos.get("cMENU_FINANCEIRO_PA")
        if not menu_gente_e_gestao == "1" and not menu_financeiro == "1":
            return False
        return True
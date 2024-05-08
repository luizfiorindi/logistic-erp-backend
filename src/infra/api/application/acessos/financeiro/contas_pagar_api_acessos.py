from src.domain.auth.auth_controller import AuthController


class ContasPagarAPIAcessos:
    def __init__(self, auth_controller:AuthController) -> None:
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

    def lancar(self, id_usuario:str) -> bool:
        return self.default(id_usuario)

    def consultar_varios(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        menu_financeiro = usuario_acessos.get("cMENU_FINANCEIRO_PA")
        if not menu_financeiro == "1":
            return False
        return True
    
    def alterar(self, id_usuario:str) -> bool:
        return self.default(id_usuario)

    def excluir(self, id_usuario:str) -> bool:
        return self.default(id_usuario)

    def consultar(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        menu_financeiro = usuario_acessos.get("cMENU_FINANCEIRO_PA")
        if not menu_financeiro == "1":
            return False
        return True

    def alterar_status(self, id_usuario:str) -> bool:
        return self.default(id_usuario)

    def aprovar(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        diretoria = usuario_acessos.get("cDIRETORIA_PA")
        if not diretoria == "1":
            return False
        return True
    
    def baixar(self, id_usuario:str) -> bool:
        return self.default(id_usuario)

    def cancelar_baixa(self, id_usuario:str) -> bool:
        usuario_acessos = self.__auth_controller.usuario_acessos(id_usuario)
        if usuario_acessos is None:
            return False
        diretoria = usuario_acessos.get("cDIRETORIA_PA")
        ti = usuario_acessos.get("cTI_PA")
        coordenador_financeiro = usuario_acessos.get("cCOORDENADOR_FINANCEIRO_PA")
        if not diretoria == "1" and not ti == "1" and not coordenador_financeiro == "1":
            return False
        return True

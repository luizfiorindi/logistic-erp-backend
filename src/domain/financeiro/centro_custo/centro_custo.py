class CentroCusto:
    def __init__(self,
                 id:int,
                 descricao:str,
                 ativo:bool,
                 id_usuario:str,
                ) -> None:
        self.__id = int(id)
        self.__descricao = descricao
        self.__ativo = ativo
        self.__id_usuario = id_usuario

    @property
    def id(self):
        return self.__id
    
    @property
    def descricao(self):
        return self.__descricao
    
    @property
    def ativo(self):
        return self.__ativo
    
    @property
    def id_usuario(self):
        return self.__id_usuario
    
    def valida_descricao(self) -> str | None:
        if self.__descricao == "":
            return "Descrição é obrigatória"
        if len(self.__descricao) > 50:
            return "Descrição deve ter até 50 caracteres"
        return None
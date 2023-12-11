class PlanoContas:
    def __init__(self,
                 id:int,
                 id_centro_custo:int,
                 descricao:str,
                 ativo:bool,
                 id_usuario:str,
                ) -> None:
        self.__id = int(id)
        self.__id_centro_custo = int(id_centro_custo)
        self.__descricao =  descricao.upper()
        self.__ativo = ativo
        self.__id_usuario = id_usuario

    @property
    def id(self):
        return self.__id
    
    @property
    def id_centro_custo(self):
        return self.__id_centro_custo
    
    @property
    def descricao(self):
        return self.__descricao
    
    @property
    def ativo(self):
        return self.__ativo
    
    @property
    def id_usuario(self):
        return self.__id_usuario
    
    def valida_descricao(self) -> None | str:
        if self.__descricao == "":
            return "Descrição é obrigatória"
        if len(self.__descricao) > 50:
            return "Descrição só pode ter até 50 caracteres"
        return None
class StatusColaborador:
    def __init__(self,
                 id:int,
                 descricao:str,
                 ativo:bool,
                 recebe_salario:bool
                ) -> None:
        self.__id = int(id)
        self.__descricao = descricao.upper()
        self.__ativo = ativo
        self.__recebe_salario = recebe_salario
    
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
    def recebe_salario(self):
        return self.__recebe_salario
    
    def valida_descricao(self) -> None | str:
        if self.__descricao == '': 
            return 'Descrição é obrigatória'
        if len(self.__descricao) > 30:
            return 'Descrição só pode ter até 30 caracteres'
        return None
    
    def to_json(self) -> dict:
        return {
            "id": self.__id,
            "descricao": self.__descricao,
            "ativo": self.__ativo,
            "recebe_salario": self.__recebe_salario
        }
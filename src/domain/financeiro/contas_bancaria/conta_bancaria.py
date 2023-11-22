class ContaBancaria:
    def __init__(self, id:int | None, id_banco:int, descricao:str, conta:str, ativo:bool) -> None:
        self.__id = int(id) if id is not None else -1
        self.__id_banco = int(id_banco)
        self.__descricao = descricao
        self.__conta = conta
        self.__ativo = ativo

    @property
    def id(self):
        return self.__id
    
    @property
    def id_banco(self):
        return self.__id_banco
    
    @property
    def descricao(self):
        return self.__descricao
    
    @property
    def conta(self):
        return self.__conta
    
    @property
    def ativo(self):
        return self.__ativo
    
    def valida_descricao(self) -> str | None:
        if self.__descricao == "":
            return "Descrição é obrigatória"
        if len(self.__descricao) > 100:
            return "Descrição deve ter até 100 caracteres"
        return None
    
    def valida_conta(self) -> str | None:
        if self.__conta == "":
            return "Conta é obrigatória"
        if len(self.__conta) > 20:
            return "Conta deve ter até 20 carateres"
        return None
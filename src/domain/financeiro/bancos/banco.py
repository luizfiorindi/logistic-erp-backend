class Banco:
    def __init__(self, id:int, nome:str, ativo:bool) -> None:
        self.__id = int(id)
        self.__nome = nome
        self.__ativo = ativo

    def valida_nome(self) -> str | None:
        if self.__nome == "":
            return "Nome é obrigatório"
        if len(self.__nome) > 100:
            return "Nome deve ter até 100 caracteres"
        return None

    @property
    def id(self):
        return self.__id
    
    @property
    def nome(self):
        return self.__nome
    
    @property
    def ativo(self):
        return self.__ativo
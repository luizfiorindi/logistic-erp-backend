from datetime import datetime


class Caixinha:
    def __init__(self,
                 id:int,
                 descricao:str,
                 tipo:str,
                 valor:float,
                 data:datetime,
                 id_categoria:int,
                 id_usuario:str,
                 data_db:datetime | None = None,
                ) -> None:
        self.__id =  int(id)
        self.__descricao = descricao.upper()
        self.__tipo = tipo.upper()
        self.__valor = float(valor)
        self.__data = data.isoformat()
        self.__id_categoria = int(id_categoria)
        self.__id_usuario = id_usuario
        self.__data_db = data_db

    @property
    def id(self):
        return self.__id
    
    @property
    def descricao(self):
        return self.__descricao
    
    @property
    def tipo(self):
        return self.__tipo
    
    @property
    def valor(self):
        return self.__valor
    
    @property
    def data(self):
        return self.__data
    
    @property
    def id_categoria(self):
        return self.__id_categoria
    
    @property
    def id_usuario(self):
        return self.__id_usuario
    
    @property
    def data_db(self):
        return self.__data_db
    
    def validar_dados(self) -> str | None:
        if self.__descricao == "":
            return "Descrição é obrigatória"
        if len(self.__descricao) > 50:
            return "Descrição só pode ter até 50 caracteres"
        if self.__tipo == "":
            return "Tipo é obrigatório"
        if self.__tipo != "C" and self.__tipo != "D":
            return "Tipo inválido"
        if self.__valor <= 0:
            return "Valor deve ser maior que zero"
        return None
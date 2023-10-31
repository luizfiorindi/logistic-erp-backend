class NotificacaoUsuario:
    def __init__(self, 
                 id:int, 
                 nome:str, 
                 descricao:str, 
                 id_cad_email:int | None = None
                 ) -> None:
        self.__id = id
        self.__nome = nome
        self.__descricao = descricao
        self.__id_cad_email = int(id_cad_email) if id_cad_email is not None else None

    @property
    def id(self):
        return self.__id
    
    @property
    def nome(self):
        return self.__nome

    @property
    def descricao(self):
        return self.__descricao

    @property
    def id_cad_email(self):
        return self.__id_cad_email
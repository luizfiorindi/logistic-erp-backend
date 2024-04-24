class StatusContasPagar:
    def __init__(self,
                 id:int,
                 descricao:str,
                 ativo:bool
                ) -> None:
        self.__id = int(id)
        self.__descricao = descricao.upper()
        self.__ativo = ativo

    @property
    def id(self):
        return self.__id
    
    @property
    def descricao(self):
        return self.__descricao
    
    @property
    def ativo(self):
        return self.__ativo
    
    def valida_descricao(self) -> str | None:
        if self.__descricao == "":
            return "Descrição é obrigatória"
        if len(self.__descricao) > 50:
            return "Descrição só pode ter até 50 caracteres"
        return None

    @staticmethod
    def fromJson(json:dict):
        try:
            _id = -1 if json.get("id") is None else json["id"]
            _descricao = "" if json.get("descricao") is None else json["descricao"]
            _ativo = True if json.get("ativo") is None else json["ativo"]
            return StatusContasPagar(id=_id, descricao=_descricao, ativo=_ativo)
        except:
            return None
    
    def toJson(self) -> dict:
        return {
            "id": self.__id,
            "descricao": self.__descricao,
            "ativo": self.__ativo,
        }

from typing import TypedDict


TipoContratoJson = TypedDict("TipoContratoJson", {
    "id":int,
    "descricao":str,
    "ativo":bool
})

class TipoContrato:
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
        if len(self.__descricao) > 30:
            return "Descrição só pode ter até 30 caracteres"
        return None
    
    def toJson(self) -> TipoContratoJson:
        json:TipoContratoJson = {
            "id": self.__id,
            "descricao": self.__descricao,
            "ativo": self.__ativo
        }
        return json
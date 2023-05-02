class PerfilAcesso:
    def __init__(self, id: int | None, nome: str, ativo: bool, acessos: dict) -> None:
        self._id = id
        self._nome = nome
        self._ativo = ativo
        self._acessos = acessos
    
    @property
    def id(self):
        return self._id
    
    @property
    def nome(self):
        return self._nome
    
    @property
    def ativo(self):
        return self._ativo
    
    @property
    def acessos(self):
        return self._acessos
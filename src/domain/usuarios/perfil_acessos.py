class PerfilAcesso:
    def __init__(self, nome: str, acessos: dict, id: int | None = None, ativo: bool = True) -> None:
        self._id = id
        self._nome = nome.upper()
        self._ativo = ativo
        self._acessos = acessos
    
    @property
    def id(self):
        return self._id
    
    @property
    def nome(self):
        return self._nome
    
    @nome.setter
    def nome(self, valor: str):
        self._nome = valor.upper()
    
    @property
    def ativo(self):
        return self._ativo
    
    @ativo.setter
    def ativo(self, valor: bool):
        self._ativo = valor
    
    @property
    def acessos(self):
        return self._acessos
    
    @acessos.setter
    def acessos(self, indice: str, valor: str):
        self._acessos[indice] = valor
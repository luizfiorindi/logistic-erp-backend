from datetime import datetime


class Usuario:
    def __init__(self, 
                 id: str, 
                 nome: str, 
                 email: str, 
                 senha: str  = '',
                 altera_senha: bool = True,
                 ponto_padrao: int | None = None,
                 ativo: bool = True,
                 separador: bool = False,
                 conferente: bool = False,
                 data_altera_senha:datetime | None = None
                 ) -> None:
        self._id = id.upper()
        self._nome = nome
        self._email = email
        self._senha = senha
        self._altera_senha = altera_senha
        self._ponto_padrao = int(ponto_padrao) if ponto_padrao is not None else None
        self._ativo = ativo
        self._separador = separador
        self._conferente = conferente
        self._data_altera_senha = data_altera_senha.isoformat() if data_altera_senha is not None else None

    @property
    def id(self):
        return self._id
    
    @property
    def nome(self):
        return self._nome
    
    @nome.setter
    def nome(self, valor: str):
        self._nome = valor
    
    @property
    def senha(self):
        return self._senha
    
    @senha.setter
    def senha(self, valor: str):
        self._senha = valor

    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, valor: str):
        self._email = valor

    @property
    def altera_senha(self):
        return self._altera_senha
    
    @altera_senha.setter
    def altera_senha(self, valor: bool):
        self._altera_senha = valor
    
    @property
    def ponto_padrao(self):
        return self._ponto_padrao
    
    @ponto_padrao.setter
    def ponto_padrao(self, valor: int):
        self._ponto_padrao = int(valor) if valor is not None else None
    
    @property
    def ativo(self):
        return self._ativo
    
    @ativo.setter
    def ativo(self, valor: bool):
        self._ativo = valor
    
    @property
    def separador(self):
        return self._separador
    
    @separador.setter
    def separador(self, valor: bool):
        self._separador = valor

    @property
    def conferente(self):
        return self._conferente
    
    @conferente.setter
    def conferente(self, valor: bool):
        self._conferente = valor

    @property
    def data_altera_senha(self):
        return self._data_altera_senha
    
    @data_altera_senha.setter
    def data_altera_senha(self, valor: datetime):
        self._data_altera_senha = valor.isoformat() if valor is not None else None
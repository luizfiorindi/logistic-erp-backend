from datetime import datetime


class Cep:
    def __init__(self,
                 id: int | None,
                 municipio: str,
                 tipo: str | None,
                 nome: str | None,
                 complemento: str | None,
                 bairro: str | None,
                 abrev_bairro: str | None,
                 uf: str,
                 cep: str,
                 usuario_cadastro: str,
                 data_atualizacao: datetime
                 ) -> None:

        self._id = id
        self._municipio = municipio
        self._tipo = tipo
        self._nome = nome
        self._complemento = complemento
        self._bairro = bairro
        self._abrev_bairro = abrev_bairro
        self._uf = uf
        self._cep = cep
        self._usuario_cadastro = usuario_cadastro
        self._data_atualizacao = data_atualizacao

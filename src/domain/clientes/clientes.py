from datetime import datetime
from src.domain.value_objects.cnpj import Cnpj
from src.domain.value_objects.cpf import Cpf


class Cliente:
    def __init__(self,
                 id: int | None,
                 tipo_pessoa: str,
                 cpf: Cpf,
                 cnpj: Cnpj,
                 data_nascimento: datetime | None,
                 ie: str,
                 cep: str,
                 codigo_externo: str | None,
                 medico: bool,
                 crm: int,
                 uf_crm: str,
                 nome_razao_social: str,
                 sigla: str,
                 nome_fantasia: str,
                 clientes_relacionados: str,
                 endereco: str,
                 numero: str,
                 complemento: str,
                 bairro: str,
                 cidade: str,
                 uf: str,
                 cod_ibge: float,
                 telefone: str,
                 celular: str,
                 email: str,
                 informacao_entrega: str,
                 obs_material_promocional_nfe: bool,
                 emite_nfe: bool,
                 ativo: bool = True
                 ) -> None:

        self._id = id
        self._tipo_pessoa = tipo_pessoa
        self._cpf = cpf
        self._cnpj = cnpj
        self._data_nascimento = data_nascimento
        self._ie = ie
        self._cep = cep
        self._codigo_externo = codigo_externo
        self._medico = medico
        self._crm = crm
        self._uf_crm = uf_crm
        self._nome_razao_social = nome_razao_social
        self._sigla = sigla
        self._nome_fantasia = nome_fantasia
        self._clientes_relacionados = clientes_relacionados
        self._endereco = endereco
        self._numero = numero
        self._complemento = complemento
        self._bairro = bairro
        self._cidade = cidade
        self._uf = uf
        self._cod_ibge = cod_ibge
        self._telefone = telefone
        self._celular = celular
        self._email = email
        self._informacao_entrega = informacao_entrega
        self._obs_material_promocional_nfe = obs_material_promocional_nfe
        self._emite_nfe = emite_nfe
        self._ativo = ativo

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
    def email(self):
        return self._email

    @email.setter
    def email(self, valor: str):
        self._email = valor

    @property
    def ativo(self):
        return self._ativo

    @ativo.setter
    def ativo(self, valor: bool):
        self._ativo = valor

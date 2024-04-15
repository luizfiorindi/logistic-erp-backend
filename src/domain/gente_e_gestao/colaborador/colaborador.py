from datetime import date

from src.domain.value_objects.cnpj import Cnpj
from src.domain.value_objects.cpf import Cpf


class Colaborador:
    def __init__(self,
                 id:int = -1,
                 nome:str = "",
                 cpf:str = "",
                 rg:str | None = None,
                 id_genero:int | None = None,
                 data_nascimento:date | None = None,
                 id_status:int | None = None,
                 id_departamento:int | None = None,
                 id_tipo_salario:int | None = None,
                 agencia:int | None = None,
                 digito_agencia:int | None = None,
                 conta:int | None = None,
                 digito_conta:int | None = None,
                 id_tipo_conta:int | None = None,
                 id_banco:int | None = None,
                 adiantamento:bool = False,
                 id_tipo_contrato:int | None = None,
                 conta_pj:bool = False,
                 cnpj_pj:str = "",
                 data_ini_ferias:date | None = None,
                 data_fim_ferias:date | None = None,
                 chave_pix:str | None = None
                ) -> None:
        self.__id = int(id)
        self.__nome = nome.upper()
        self.__cpf = Cpf(cpf)
        self.__rg = rg
        self.__id_genero = None if id_genero is None else int(id_genero)
        self.__data_nascimento = data_nascimento
        self.__id_status = None if id_status is None else int(id_status)
        self.__id_departamento = None if id_departamento is None else int(id_departamento)
        self.__id_tipo_salario = None if id_tipo_salario is None else int(id_tipo_salario)
        self.__agencia = None if agencia is None else int(agencia)
        self.__digito_agencia = None if digito_agencia is None else int(digito_agencia)
        self.__conta = None if conta is None else int(conta)
        self.__digito_conta = None if digito_conta is None else int(digito_conta)
        self.__id_tipo_conta = None if id_tipo_conta is None else int(id_tipo_conta)
        self.__id_banco = None if id_banco is None else int(id_banco)
        self.__adiantamento = adiantamento
        self.__id_tipo_contrato = None if id_tipo_contrato is None else int(id_tipo_contrato)
        self.__conta_pj = conta_pj
        self.__cnpj_pj = Cnpj(cnpj_pj)
        self.__data_ini_ferias = data_ini_ferias
        self.__data_fim_ferias = data_fim_ferias
        self.__chave_pix = chave_pix

    @property
    def id(self):
        return self.__id
    
    @property
    def nome(self):
        return self.__nome
    
    @property
    def cpf(self):
        value = self.__cpf.cpf.replace(".", "").replace("-", "")
        return value
    
    @property
    def rg(self):
        return self.__rg
    
    @property
    def id_genero(self):
        return self.__id_genero
    
    @property
    def data_nascimento(self):
        return self.__data_nascimento
    
    @property
    def id_status(self):
        return self.__id_status
    
    @property
    def id_departamento(self):
        return self.__id_departamento
    
    @property
    def id_tipo_salario(self):
        return self.__id_tipo_salario
    
    @property
    def agencia(self):
        return self.__agencia
    
    @property
    def digito_agencia(self):
        return self.__digito_agencia
    
    @property
    def conta(self):
        return self.__conta
    
    @property
    def digito_conta(self):
        return self.__digito_conta
    
    @property
    def id_tipo_conta(self):
        return self.__id_tipo_conta
    
    @property
    def id_banco(self):
        return self.__id_banco
    
    @property
    def adiantamento(self):
        return self.__adiantamento
    
    @property
    def id_tipo_contrato(self):
        return self.__id_tipo_contrato
    
    @property
    def conta_pj(self):
        return self.__conta_pj
    
    @property
    def cnpj_pj(self):
        value = self.__cnpj_pj.cnpj.replace(".", "").replace("/", "").replace("-", "")
        return value
    
    @property
    def data_ini_ferias(self):
        return self.__data_ini_ferias
    
    @property
    def data_fim_ferias(self):
        return self.__data_fim_ferias
    
    @property
    def chave_pix(self):
        return self.__chave_pix

    def validator(self) -> str | None:
        if self.__nome == "": 
            return "Nome é obrigatório"
        if len(self.__nome) > 100: 
            return "Nome só pode ter até 100 caracteres"
        if self.__cpf.cpf == "":
            return "CPF é obrigatório"
        if not self.__cpf.validate(): 
            return "CPF inválido"
        if self.__rg is not None and len(self.__rg) > 18:
            return "RG só pode ter até 18 caracteres"
        if self.__conta_pj is True and not self.__cnpj_pj.validate():
            return "CNPJ PJ inválido"
        if self.__chave_pix is not None and len(self.__chave_pix) > 100:
            return "Chave Pix só pode ter até 100 caracteres"
        return None

    @staticmethod
    def fromJson(json:dict):
        try:
            _id = -1 if  json.get('id') is None else json['id']
            _nome = "" if json.get('nome') is None else json['nome']
            _cpf = "" if json.get('cpf') is None else json['cpf']
            _rg = json.get("rg")
            _id_genero = json.get("id_genero")
            _data_nascimento = None if json.get("data_nascimento") is None else date.fromisoformat(json["data_nascimento"])
            _id_status = json.get("id_status")
            _id_departamento = json.get("id_departamento")
            _id_tipo_salario = json.get("id_tipo_salario")
            _agencia = json.get("agencia")
            _digito_agencia = json.get("digito_agencia")
            _conta = json.get("conta")
            _digito_conta = json.get("digito_conta")
            _id_tipo_conta = json.get("id_tipo_conta")
            _id_banco = json.get("id_banco")
            _adiantamento = False if json.get("adiantamento") is None else json["adiantamento"]
            _id_tipo_contrato = json.get("id_tipo_contrato")
            _conta_pj = False if json.get("conta_pj") is None else json["conta_pj"]
            _cnpj_pj = "" if json.get("cnpj_pj") is None else json["cnpj_pj"]
            _data_ini_ferias = None if json.get("data_ini_ferias") is None else date.fromisoformat(json["data_ini_ferias"])
            _data_fim_ferias = None if json.get("data_fim_ferias") is None else date.fromisoformat(json["data_fim_ferias"])
            _chave_pix = json.get("chave_pix")

            colaborador = Colaborador(
                            id=_id,
                            nome=_nome, 
                            cpf=_cpf,
                            rg=_rg,
                            id_genero=_id_genero,
                            data_nascimento=_data_nascimento,
                            id_status=_id_status,
                            id_departamento=_id_departamento,
                            id_tipo_salario=_id_tipo_salario,
                            agencia=_agencia,
                            digito_agencia=_digito_agencia,
                            conta=_conta,
                            digito_conta=_digito_conta,
                            id_tipo_conta=_id_tipo_conta,
                            id_banco=_id_banco,
                            adiantamento=_adiantamento,
                            id_tipo_contrato=_id_tipo_contrato,
                            conta_pj=_conta_pj,
                            cnpj_pj=_cnpj_pj,
                            data_ini_ferias=_data_ini_ferias,
                            data_fim_ferias=_data_fim_ferias,
                            chave_pix=_chave_pix,
                          )
            return colaborador
        except:
            return None

    def toJson(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "cpf": self.cpf,
            "rg": self.rg,
            "id_genero": self.id_genero,
            "data_nascimento": None if self.data_nascimento is None else self.data_nascimento.isoformat(),
            "id_status": self.id_status,
            "id_departamento": self.id_departamento,
            "id_tipo_salario": self.id_tipo_salario,
            "agencia": self.agencia,
            "digito_agencia": self.digito_agencia,
            "conta": self.conta,
            "digito_conta": self.digito_conta,
            "id_tipo_conta": self.id_tipo_conta,
            "id_banco": self.id_banco,
            "adiantamento": self.adiantamento, 
            "id_tipo_contrato": self.id_tipo_contrato,
            "conta_pj": self.conta_pj,
            "cnpj_pj": self.cnpj_pj,
            "data_ini_ferias": None if self.data_ini_ferias is None else self.data_ini_ferias.isoformat(),
            "data_fim_ferias": None if self.data_fim_ferias is None else self.data_fim_ferias.isoformat(),
            "chave_pix": self.chave_pix,
        }

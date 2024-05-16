from datetime import datetime


class ContasPagar:
    def __init__(self,
                 id:int,
                 descricao:str,
                 valor:float,
                 data_vencimento:datetime,
                 documento:str,
                 id_centro_custo:int,
                 id_plano_contas:int,
                 desc_centro_custo:str | None = None,
                 desc_plano_contas:str | None = None,
                 id_cliente:int | None = None,
                 desc_cliente:str | None = None,
                 id_colaborador:int | None = None,
                 desc_colaborador:str | None = None,
                 dados_pagamento:str | None = None,
                 obs:str | None = None,
                 id_status:int | None = None,
                 desc_status:str | None = None,
                 data_cadastro:datetime | None = None,
                 usuario_cadastro:str | None = None,
                 aprovado:bool = False,
                 data_aprovado:datetime | None = None,
                 usuario_aprovado:str | None = None,
                 data_pagamento:datetime | None = None,
                 valor_pagamento:float | None = None,
                 id_conta_bancaria:int | None = None,
                 desc_conta_bancaria:str | None = None,
                 usuario_baixa:str | None = None,
                 parcela:str | None = None,
                 descricao_parcela:str | None = None,
                 id_guia_fiscal:int | None = None,
                 id_filial:int | None = None,
                 desc_filial:str | None = None,
                 id_faturamento_coligada:int | None = None,
                ) -> None:
        
        self.__id = int(id)
        self.__descricao = descricao.upper()
        self.__valor = float(valor)
        self.__data_vencimento = data_vencimento
        self.__documento = documento.upper()
        self.__id_centro_custo = int(id_centro_custo)
        self.__desc_centro_custo = desc_centro_custo
        self.__id_plano_contas = int(id_plano_contas)
        self.__desc_plano_contas = desc_plano_contas
        self.__id_cliente = None if id_cliente is None else int(id_cliente)
        self.__desc_cliente = desc_cliente
        self.__id_colaborador = None if id_colaborador is None else int(id_colaborador)
        self.__desc_colaborador = desc_colaborador
        self.__dados_pagamento = dados_pagamento
        self.__obs = obs
        self.__id_status = None if id_status is None else int(id_status)
        self.__desc_status = desc_status
        self.__data_cadastro = data_cadastro
        self.__usuario_cadastro = usuario_cadastro
        self.__aprovado = aprovado
        self.__data_aprovado = data_aprovado
        self.__usuario_aprovado = usuario_aprovado
        self.__data_pagamento = data_pagamento
        self.__valor_pagamento = None if valor_pagamento is None else float(valor_pagamento)
        self.__id_conta_bancaria = None if id_conta_bancaria is None else int(id_conta_bancaria)
        self.__desc_conta_bancaria = desc_conta_bancaria
        self.__usuario_baixa = usuario_baixa
        self.__parcela = parcela
        self.__descricao_parcela = descricao_parcela
        self.__id_guia_fiscal = None if id_guia_fiscal is None else int(id_guia_fiscal)
        self.__id_filial = None if id_filial is None else int(id_filial)
        self.__desc_filial = desc_filial
        self.__id_faturamento_coligada = None if id_faturamento_coligada is None else int(id_faturamento_coligada)

    @property
    def id(self):
        return self.__id
    
    @property
    def descricao(self):
        return self.__descricao
    
    @property
    def valor(self):
        return self.__valor
    
    @property
    def data_vencimento(self):
        return self.__data_vencimento
    
    @property
    def documento(self):
        return self.__documento
    
    @property
    def id_centro_custo(self):
        return self.__id_centro_custo
    
    @property
    def desc_centro_custo(self):
        return self.__desc_centro_custo
    
    @property
    def id_plano_contas(self):
        return self.__id_plano_contas
    
    @property
    def desc_plano_contas(self):
        return self.__desc_plano_contas
    
    @property
    def id_cliente(self):
        return self.__id_cliente
    
    @property
    def desc_cliente(self):
        return self.__desc_cliente
    
    @property
    def id_colaborador(self):
        return self.__id_colaborador
    
    @property
    def desc_colaborador(self):
        return self.__desc_colaborador
    
    @property
    def dados_pagamento(self):
        return self.__dados_pagamento
    
    @property
    def obs(self):
        return self.__obs
    
    @property
    def id_status(self):
        return self.__id_status
    
    @property
    def desc_status(self):
        return self.__desc_status
    
    @property
    def data_cadastro(self):
        return self.__data_cadastro
    
    @property
    def usuario_cadastro(self):
        return self.__usuario_cadastro
    
    @property
    def aprovado(self):
        return self.__aprovado
    
    @property
    def data_aprovado(self):
        return self.__data_aprovado
    
    @property
    def usuario_aprovado(self):
        return self.__usuario_aprovado
    
    @property
    def data_pagamento(self):
        return self.__data_pagamento
    
    @property
    def valor_pagamento(self):
        return self.__valor_pagamento
    
    @property
    def id_conta_bancaria(self):
        return self.__id_conta_bancaria
    
    @property
    def desc_conta_bancaria(self):
        return self.__desc_conta_bancaria
    
    @property
    def usuario_baixa(self):
        return self.__usuario_baixa
    
    @property
    def parcela(self):
        return self.__parcela
    
    @property
    def descricao_parcela(self):
        return self.__descricao_parcela
    
    @property
    def id_guia_fiscal(self):
        return self.__id_guia_fiscal
    
    @property
    def id_filial(self):
        return self.__id_filial
    
    @property
    def desc_filial(self):
        return self.__desc_filial
    
    @property
    def id_faturamento_coligada(self):
        return self.__id_faturamento_coligada
    
    def validator(self) -> str | None:
        if self.__descricao == "":
            return "Descrição é obrigatória"
        if len(self.__descricao) > 50:
            return "Descrição só pode ter até 50 caracteres"
        if self.__valor <= 0:
            return "Valor deve ser maior que zero"
        if len(self.__documento) > 50:
            return "Documento só pode ter até 50 caracteres"
        if self.__dados_pagamento is not None and len(self.__dados_pagamento) > 700:
            return "Dados pagamento só pode ter até 700 caracteres"
        if self.__obs is not None and len(self.__obs) > 700:
            return "Observação só pode ter até 700 caracteres"
        if self.__parcela is not None and len(self.__parcela) > 10:
            return "Parcela só pode ter até 10 caracteres"
        if self.descricao_parcela is not None and len(self.descricao_parcela) > 30:
            return "Descrição parcela só pode ter até 30 caracteres"
        if self.__id_cliente is not None and self.__id_colaborador is not None:
            return "Somente um favorecido é permitido"
        return None
        
    def toJson(self) -> dict:
        return {
           "id": self.__id,
           "descricao": self.__descricao,
           "valor": self.__valor,
           "data_vencimento": self.__data_vencimento.isoformat(),
           "documento": self.__documento,
           "id_centro_custo": self.__id_centro_custo,
           "desc_centro_custo": self.__desc_centro_custo,
           "id_plano_contas": self.__id_plano_contas,
           "desc_plano_contas": self.__desc_plano_contas,
           "id_cliente": self.__id_cliente,
           "desc_cliente": self.__desc_cliente,
           "id_colaborador": self.__id_colaborador,
           "desc_colaborador": self.__desc_colaborador,
           "dados_pagamento": self.__dados_pagamento,
           "obs": self.__obs,
           "id_status": self.__id_status,
           "desc_status": self.__desc_status,
           "data_cadastro": None if self.__data_cadastro is None else self.__data_cadastro.isoformat(),
           "usuario_cadastro": self.__usuario_cadastro,
           "aprovado": self.__aprovado,
           "data_aprovado": None if self.__data_aprovado is None else self.data_aprovado.isoformat(),
           "usuario_aprovado": self.__usuario_aprovado,
           "data_pagamento": None if self.__data_pagamento is None else self.__data_pagamento.isoformat(),
           "valor_pagamento": self.__valor_pagamento,
           "id_conta_bancaria": self.__id_conta_bancaria,
           "desc_conta_bancaria": self.__desc_conta_bancaria,
           "usuario_baixa": self.__usuario_baixa,
           "parcela": self.__parcela,
           "descricao_parcela": self.__descricao_parcela,
           "id_guia_fiscal": self.__id_guia_fiscal,
           "id_filial": self.__id_filial,
           "desc_filial": self.__desc_filial,
           "id_faturamento_coligada": self.__id_faturamento_coligada,
        }

    @staticmethod
    def fromJson(json:dict):
        try:
            _id = -1 if json.get("id") is None else json["id"]
            _descricao = "" if json.get("descricao") is None else json["descricao"]
            _valor = 0 if json.get("valor") is None else float(json["valor"])
            _data_vencimento = datetime.fromisoformat(json["data_vencimento"])
            _documento = "" if json.get("documento") is None else json["documento"]
            _id_centro_custo = int(json["id_centro_custo"])
            _desc_centro_custo = "" if json.get("desc_centro_custo") is None else json["desc_centro_custo"]
            _id_plano_contas = int(json["id_plano_contas"])
            _desc_plano_contas = "" if json.get("desc_plano_contas") is None else json["desc_plano_contas"]
            _id_cliente = json.get("id_cliente")
            _id_colaborador = json.get("id_colaborador")
            _dados_pagamento = json.get("dados_pagamento")
            _obs = json.get("obs")
            _id_status = json.get("id_status")
            _data_cadastro = None if json.get("data_cadastro") is None else datetime.fromisoformat(json["data_cadastro"])
            _usuario_cadastro = json.get("usuario_cadastro")
            _aprovado = False if json.get("aprovado") is None else json["aprovado"]
            _data_aprovado = None if json.get("data_aprovado") is None else datetime.fromisoformat(json["data_aprovado"])
            _usuario_aprovado = json.get("usuario_aprovado")
            _data_pagamento = None if json.get("data_pagamento") is None else datetime.fromisoformat(json["data_pagamento"])
            _valor_pagamento = None if json.get("valor_pagamento") is None else float(json["valor_pagamento"])
            _id_conta_bancaria = json.get("id_conta_bancaria")
            _usuario_baixa = json.get("usuario_baixa")
            _parcela = json.get("parcela")
            _descricao_parcela = json.get("descricao_parcela")
            _id_guia_fiscal = json.get("id_guia_fiscal")
            _id_filial = json.get("id_filial")
            _id_faturamento_coligada = json.get("id_faturamento_coligada")
            return ContasPagar(
                id=_id,
                descricao=_descricao,
                valor=_valor,
                data_vencimento=_data_vencimento,
                documento=_documento,
                id_centro_custo=_id_centro_custo,
                desc_centro_custo=_desc_centro_custo,
                id_plano_contas=_id_plano_contas,
                desc_plano_contas=_desc_plano_contas,
                id_cliente=_id_cliente,
                id_colaborador=_id_colaborador,
                dados_pagamento=_dados_pagamento,
                obs=_obs,
                id_status=_id_status,
                data_cadastro=_data_cadastro,
                usuario_cadastro=_usuario_cadastro,
                aprovado=_aprovado,
                data_aprovado=_data_aprovado,
                usuario_aprovado=_usuario_aprovado,
                data_pagamento=_data_pagamento,
                valor_pagamento=_valor_pagamento,
                id_conta_bancaria=_id_conta_bancaria,
                usuario_baixa=_usuario_baixa,
                parcela=_parcela,
                descricao_parcela=_descricao_parcela,
                id_guia_fiscal=_id_guia_fiscal,
                id_filial=_id_filial,
                id_faturamento_coligada=_id_faturamento_coligada
            )
        except:
            return None

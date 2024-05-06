from datetime import datetime
from typing import TypedDict
from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository

Input = TypedDict(
    "Input", 
    {
        "id":int,
        "id_conta_bancaria":int,
        "data_pagamento":datetime,
        "valor_pago":float,
        "id_usuario":str
    }
)

class BaixarContasPagar:
    def __init__(self, repository:ContasPagarRepository) -> None:
        self.__repository = repository
    
    def execute(self, input:Input) -> bool | str:
        cons_contas_pagar = self.__repository.consultar(input["id"])
        if cons_contas_pagar is None:
            return "Conta não cadastrada"
        if cons_contas_pagar.data_pagamento is not None:
            return "Conta já foi baixada"
        if not cons_contas_pagar.aprovado:
            return "Conta não aprovada, não pode ser baixada"
        output = self.__repository.baixar(input["id"], 
                                          input["data_pagamento"], 
                                          input["id_conta_bancaria"],
                                          input["valor_pago"], 
                                          input["id_usuario"]
                                         )
        if not output:
            return "Erro ao baixar conta"
        return True
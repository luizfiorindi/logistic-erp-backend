from abc import ABC, abstractmethod
from datetime import datetime
from typing import TypedDict

from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar

FiltrosContasPagar = TypedDict(
    "FiltrosContasPagar", 
    {
        "data_ini_vencimento":datetime,
        "data_fim_vencimento":datetime,
        "documento":str,
        "centro_custo":int,
        "plano_contas":int,
        "id_cliente":int,
        "id_colaborador":int,
    }
)

class ContasPagarRepository(ABC):
    @abstractmethod
    def lancar(self, contas_pagar:ContasPagar, id_usuario:str) -> bool:...
    
    @abstractmethod
    def alterar(self, contas_pagar:ContasPagar, id_usuario:str) -> bool:...

    @abstractmethod
    def excluir(self, id:int) -> bool:...

    @abstractmethod
    def aprovar(self, id:int, aprovado:bool, id_usuario:str) -> bool:...

    @abstractmethod
    def baixar(self, id:int, data_pagamento:datetime, id_conta_bancaria:int, valor_pago:float, id_usuario:str) -> bool:...

    @abstractmethod
    def alterar_status(self, id:int, id_status:int, id_usuario:str) -> bool:...

    @abstractmethod
    def cancelar_baixa(self, id:int, id_usuario:str) -> bool:...

    @abstractmethod
    def consultar(self, id:int) -> ContasPagar | None:...

    @abstractmethod
    def consultar_varios(self, filtros:FiltrosContasPagar) -> list[ContasPagar] | None:...

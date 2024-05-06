from datetime import datetime
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository, FiltrosContasPagar


class ContasPagarRepositoryMock(ContasPagarRepository):
    def lancar(self, contas_pagar: ContasPagar, id_usuario: str) -> bool:
        return False
    
    def alterar(self, contas_pagar: ContasPagar, id_usuario: str) -> bool:
        return False
    
    def excluir(self, id: int) -> bool:
        return False
    
    def aprovar(self, id: int, aprovado: bool, id_usuario: str) -> bool:
        return False
    
    def baixar(self, id: int, data_pagamento: datetime, id_conta_bancaria: int, valor_pago:float, id_usuario: str) -> bool:
        return False
    
    def alterar_status(self, id: int, id_status: int, id_usuario: str) -> bool:
        return False
    
    def cancelar_baixa(self, id: int, id_usuario: str) -> bool:
        return False
    
    def consultar(self, id: int) -> ContasPagar | None:
        return None
    
    def consultar_varios(self, filtros: FiltrosContasPagar) -> list[ContasPagar] | None:
        return None

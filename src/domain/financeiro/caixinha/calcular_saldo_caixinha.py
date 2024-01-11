from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository


class CalcularSaldoCaixinha:
    def execute(self, caixinhas:list[Caixinha]) -> float:
        if len(caixinhas) == 0:
            return 0
        credito_total:float = 0
        debito_total:float = 0
        for caixinha in caixinhas:
            if caixinha.tipo == "C":
                credito_total += caixinha.valor
            if caixinha.tipo == "D":
                debito_total += caixinha.valor
        saldo:float = credito_total - debito_total
        return round(saldo, 2)

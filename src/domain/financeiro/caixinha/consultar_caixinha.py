from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository
from typing import TypedDict
from datetime import datetime
from src.domain.financeiro.caixinha.calcular_saldo_caixinha import CalcularSaldoCaixinha


InputConsultarCaixinha = TypedDict("InputConsultarCaixinha", 
                                   {"id_categoria":int, 
                                    "tipo":str, 
                                    "data_ini":datetime, 
                                    "data_fim":datetime, 
                                    "descricao":str
                                   }
                                  )  

OutputConsultarCaixinha = TypedDict("OutputConsultarCaixinha", 
                                    {"saldo":float, 
                                     "creditos":list[Caixinha], 
                                     "debitos":list[Caixinha]
                                    }
                                   )

class ConsultarCaixinha:
    def __init__(self, repository:CaixinhaRepository) -> None:
        self.__repository = repository
        self.__calcular_saldo = CalcularSaldoCaixinha()

    def execute(self, input:InputConsultarCaixinha) -> OutputConsultarCaixinha | str:
        caixinhas = self.__repository.consultar_varios(input["id_categoria"])
        if caixinhas is None:
            return "Nenhum lançamento encontrado"
        try:
            input["data_ini"].timestamp
            input["data_fim"].timestamp
        except:
            return "Período inválido"
        saldo = self.__calcular_saldo.execute(caixinhas)
        creditos:list[Caixinha] = []
        debitos:list[Caixinha] = []
        for caixinha in caixinhas:
            data = datetime.fromisoformat(caixinha.data)
            if caixinha.tipo == "C" and (data >= input["data_ini"] and data <= input["data_fim"]):
                creditos.append(caixinha)
            if caixinha.tipo == "D" and (data >= input["data_ini"] and data <= input["data_fim"]):
                debitos.append(caixinha)
        if input["descricao"] != "":
            new_creditos = [credito for credito in creditos if input["descricao"].upper() in credito.descricao.upper()]
            creditos.clear()
            creditos = new_creditos
            new_debitos = [debito for debito in debitos if input["descricao"].upper() in debito.descricao.upper()]
            debitos.clear()
            debitos = new_debitos
        if input["tipo"] == "C":
            debitos.clear()
        if input["tipo"] == "D":
            creditos.clear()
        output = OutputConsultarCaixinha({"saldo": saldo, "creditos":creditos, "debitos":debitos})
        return output

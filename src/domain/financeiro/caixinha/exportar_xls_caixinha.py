from typing import TypedDict
from datetime import datetime
from pathlib import Path
from src.domain.assets.assets import get_data_atual
from src.domain.assets.export_xls import export_xls


InputXLSCaixinha = TypedDict("InputXLSCaixinha", 
                             {"categoria":str, 
                              "tipo":str, 
                              "data":datetime, 
                              "descricao":str, 
                              "valor":float
                             }
                            )

OutputXLSCaixinha = TypedDict("OutputXLSCaixinha", 
                              {"link":str,
                               "name":str,
                               "error":bool, 
                               "error_msg":str
                              }
                             )

class ExportarXLSCaixinha:
    def __init__(self, caminho_xls:Path) -> None:
        self.__caminho_xls = caminho_xls

    def execute(self, input:list[InputXLSCaixinha]) -> OutputXLSCaixinha:
        if len(input) == 0:
            return OutputXLSCaixinha(
                    {"link": "", 
                     "name": "", 
                     "error": True, 
                     "error_msg": "Não possui dados para exportação"
                    }
                )
        if not self.__caminho_xls.exists():
            self.__caminho_xls.mkdir(parents=True)
        data_atual = get_data_atual()
        timestamp =  str(data_atual.timestamp()).replace(".", "")
        name = f"caixinha_{timestamp}"
        columns = ["Categoria", "Tipo", "Data", "Descrição", "Valor"]
        data = []
        for row in input:
            data.append(
                {"Categoria": row["categoria"],
                 "Tipo": row["tipo"],
                 "Data": row["data"],
                 "Descrição": row["descricao"],
                 "Valor": row["valor"]
                }
            )
        output = OutputXLSCaixinha(
            {"link": "", 
             "name": name, 
             "error": False, 
             "error_msg": ""
            }
        )
        try:
            link = export_xls(name, columns, data, self.__caminho_xls)
            output["link"] = link
        except Exception as e:
            output["error"] = True
            output["error_msg"] = repr(e)
        return output
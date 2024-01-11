from src.domain.assets.assets import get_data_atual
from src.domain.financeiro.caixinha.caixinha import Caixinha
from src.domain.financeiro.caixinha.caixinha_repository import CaixinhaRepository
from src.infra.database.database_connection import Connection


class CaixinhaRepositoryDataBase(CaixinhaRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection

    def salvar(self, caixinha: Caixinha) -> bool:
        statement = """insert into TB_CAIXINHA ( cDESC_CX
                                               , cTIPO_CX
                                               , nVALOR_CX
                                               , dDATA_CX
                                               , iCOD_CCX_CX
                                               , cCOD_US_DIG_CX
                                               )
                       values (?, ?, ?, ?, ?, ?)"""       
        params = [caixinha.descricao, 
                  caixinha.tipo, 
                  caixinha.valor, 
                  caixinha.data, 
                  caixinha.id_categoria, 
                  caixinha.id_usuario
                 ]
        output = self.__connection.execute(statement, params)
        return output                        
    
    def alterar(self, caixinha: Caixinha) -> bool:
        statement = """update TB_CAIXINHA
                          set cDESC_CX = ?
                            , cTIPO_CX = ?
                            , nVALOR_CX = ?
                            , dDATA_CX = ?
                            , dDAT_ALT_CX = ?
                            , cCOD_US_ALT_CX = ?
                        where iCODIGO_CX = ?"""
        data_atual = get_data_atual()
        params = [
            caixinha.descricao,
            caixinha.tipo,
            caixinha.valor,
            caixinha.data,
            data_atual,
            caixinha.id_usuario,
            caixinha.id
        ]
        output = self.__connection.execute(statement, params)
        return output

    def excluir(self, id: int) -> bool:
        statement = """delete 
                         from TB_CAIXINHA
                        where iCODIGO_CX = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int) -> Caixinha | None:
        statement = """select iCODIGO_CX
                            , cDESC_CX
                            , cTIPO_CX
                            , nVALOR_CX
                            , dDATA_CX
                            , iCOD_CCX_CX
                            , dDAT_DIG_CX
                            , cCOD_US_DIG_CX
                         from TB_CAIXINHA
                        where iCODIGO_CX = ?"""
        params = [id]
        row = self.__connection.query(statement, params)
        if not row:
            return None
        caixinha = Caixinha(
            row[0].iCODIGO_CX,
            row[0].cDESC_CX,
            row[0].cTIPO_CX,
            row[0].nVALOR_CX,
            row[0].dDATA_CX,
            row[0].iCOD_CCX_CX,
            row[0].cCOD_US_DIG_CX,
            row[0].dDAT_DIG_CX
        )
        return caixinha
    
    def consultar_varios(self, id_categoria: int) -> list[Caixinha] | None:
        statement = """select iCODIGO_CX
                            , cDESC_CX
                            , cTIPO_CX
                            , nVALOR_CX
                            , dDATA_CX
                            , iCOD_CCX_CX
                            , dDAT_DIG_CX
                            , cCOD_US_DIG_CX
                         from TB_CAIXINHA
                        where iCOD_CCX_CX = ?
                        order by dDATA_CX"""
        params = [id_categoria]
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        caixinhas = []
        for row in rows: # type:ignore
            caixinha = Caixinha(
                row.iCODIGO_CX,
                row.cDESC_CX,
                row.cTIPO_CX,
                row.nVALOR_CX,
                row.dDATA_CX,
                row.iCOD_CCX_CX,
                row.cCOD_US_DIG_CX,
                row.dDAT_DIG_CX
            )
            caixinhas.append(caixinha)
        return caixinhas
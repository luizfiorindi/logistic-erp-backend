from src.domain.assets.assets import get_data_atual
from src.domain.financeiro.centro_custo.centro_custo import CentroCusto
from src.domain.financeiro.centro_custo.centro_custo_repository import CentroCustoRepository
from src.infra.database.database_connection import Connection


class CentroCustoRepositoryDataBase(CentroCustoRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection

    def salvar(self, centro_custo: CentroCusto) -> bool:
        statement = """insert into tb_centro_custo ( cDESC_CC
                                             , cATIVO_CC
                                             , cCOD_US_CAD_CC
                                             )
                 values (?, ?, ?)"""
        params = [centro_custo.descricao, centro_custo.ativo, centro_custo.id_usuario]
        output = self.__connection.execute(statement, params)
        return output
    
    def alterar(self, centro_custo: CentroCusto) -> bool:
        statement = """update tb_centro_custo
                          set cDESC_CC = ?
                            , cATIVO_CC = ?
                            , dDAT_ALT_CC = ?
                            , cCOD_US_ALT_CC = ?
                        where iCODIGO_CC = ?"""
        data_alt = get_data_atual()
        params = [centro_custo.descricao, 
                  centro_custo.ativo, 
                  data_alt, 
                  centro_custo.id_usuario, 
                  centro_custo.id
                 ]
        output = self.__connection.execute(statement, params)
        return output
                        
    
    def excluir(self, centro_custo: CentroCusto) -> bool:
        statement = """delete from tb_centro_custo
                        where iCODIGO_CC = ?"""
        params = [centro_custo.id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int) -> CentroCusto | None:
        statement = """select iCODIGO_CC
                            , cDESC_CC
                            , cATIVO_CC                            
                         from tb_centro_custo
                        where iCODIGO_CC = ?"""
        params = [id]
        row = self.__connection.query(statement, params)
        if not row:
            return None
        cc_id = row[0].iCODIGO_CC
        cc_desc = row[0].cDESC_CC
        cc_ativo = True if row[0].cATIVO_CC == "1" else False
        cc = CentroCusto(cc_id, cc_desc, cc_ativo, "")
        return cc
    
    def consultar_varios(self) -> list[CentroCusto] | None:
        statement = """select iCODIGO_CC
                            , cDESC_CC
                            , cATIVO_CC                            
                         from tb_centro_custo
                        order by cDESC_CC"""
        params = [] # type: ignore
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        ccs:list[CentroCusto] = []
        for row in rows: # type: ignore
            id = row.iCODIGO_CC
            descricao = row.cDESC_CC
            ativo = True if row.cATIVO_CC == "1" else False
            cc = CentroCusto(id, descricao, ativo, "")
            ccs.append(cc)
        return ccs
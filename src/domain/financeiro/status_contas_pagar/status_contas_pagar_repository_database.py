from src.domain.assets.assets import get_data_atual
from src.domain.financeiro.status_contas_pagar.status_contas_pagar import StatusContasPagar
from src.domain.financeiro.status_contas_pagar.status_contas_pagar_repository import StatusContasPagarRepository
from src.infra.database.database_connection import Connection


class StatusContasPagarRepositoryDataBase(StatusContasPagarRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection

    def salvar(self, status_cp: StatusContasPagar, id_usuario: str) -> bool:
        statement = """insert into TB_STATUS_CONTAS_PAGAR ( cDESC_SCP
                                                          , cATIVO_SCP
                                                          , cCOD_US_DIG_SCP
                                                          )
                       values (?, ?, ?)"""
        params = [
            status_cp.descricao,
            status_cp.ativo,
            id_usuario,
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def alterar(self, status_cp: StatusContasPagar, id_usuario: str) -> bool:
        statement = """update TB_STATUS_CONTAS_PAGAR
                          set cDESC_SCP = ?
                            , cATIVO_SCP = ?
                            , dDAT_ALT_SCP = ?
                            , cCOD_US_ALT_SCP = ?
                        where iCODIGO_SCP = ?"""
        data_atual = get_data_atual()
        params = [
            status_cp.descricao,
            status_cp.ativo,
            data_atual,
            id_usuario,
            status_cp.id,
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def excluir(self, id: int) -> bool:
        statement = """delete from TB_STATUS_CONTAS_PAGAR
                        where iCODIGO_SCP = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int, descricao: str) -> StatusContasPagar | None:
        statement = """select iCODIGO_SCP
                            , cDESC_SCP
                            , cATIVO_SCP
                         from TB_STATUS_CONTAS_PAGAR"""
        params:list = []
        if id > 0:
            statement += " where iCODIGO_SCP = ?"
            params.append(id)
        else:
            statement += " where cDESC_SCP = ?"
            params.append(descricao)
        row = self.__connection.query(statement, params)
        if not row:
            return None
        _id = row[0].iCODIGO_SCP
        _descricao = row[0].cDESC_SCP
        _ativo = True if row[0].cATIVO_SCP == "1" else False
        status_cp = StatusContasPagar(_id, _descricao, _ativo)
        return status_cp
    
    def consultar_varios(self) -> list[StatusContasPagar] | None:
        statement = """select iCODIGO_SCP
                            , cDESC_SCP
                            , cATIVO_SCP
                         from TB_STATUS_CONTAS_PAGAR
                        order by cDESC_SCP"""
        params:list = []
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        status_cp_list:list[StatusContasPagar] = []
        for row in rows:
            _id = row.iCODIGO_SCP
            _descricao = row.cDESC_SCP
            _ativo = True if row.cATIVO_SCP == "1" else False
            status_cp = StatusContasPagar(_id, _descricao, _ativo)
            status_cp_list.append(status_cp)
        return status_cp_list

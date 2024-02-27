from src.domain.assets.assets import get_data_atual
from src.domain.gente_e_gestao.status_colaborador.status_colaborador import StatusColaborador
from src.domain.gente_e_gestao.status_colaborador.status_colaborador_repository import StatusColaboradorRepository
from src.infra.database.database_connection import Connection


class StatusColaboradorRepositoryDatabase(StatusColaboradorRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection

    def salvar(self, status_colaborador: StatusColaborador, id_usuario: str) -> bool:
        statement = """insert into TB_STATUS_COLABORADOR ( cDESC_SC
                                                         , cATIVO_SC
                                                         , cRECEBE_SALARIO_SC
                                                         , cCOD_US_DIG_SC)
                       values (?, ?, ?, ?)"""
        params = [
            status_colaborador.descricao,
            status_colaborador.ativo,
            status_colaborador.recebe_salario,
            id_usuario
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def alterar(self, status_colaborador: StatusColaborador, id_usuario: str) -> bool:
        statement = """update TB_STATUS_COLABORADOR
                          set cATIVO_SC = ?
                            , cRECEBE_SALARIO_SC = ?
                            , dDAT_ALT_SC = ?
                            , cCOD_US_ALT_SC = ?
                        where iCODIGO_SC = ?"""
        _data = get_data_atual()
        params = [
            status_colaborador.ativo,
            status_colaborador.recebe_salario,
            _data,
            id_usuario,
            status_colaborador.id
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def excluir(self, id: int) -> bool:
        statement = """delete from TB_STATUS_COLABORADOR
                        where iCODIGO_SC = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int, desc: str = "") -> StatusColaborador | None:
        statement = """select iCODIGO_SC
                            , cDESC_SC
                            , cATIVO_SC
                            , cRECEBE_SALARIO_SC
                         from TB_STATUS_COLABORADOR
                        where """
        params = []
        if id > 0:
            statement += "iCODIGO_SC = ?"
            params.append(id)
        else:
            statement += "cDESC_SC = ?"
            params.append(desc) # type:ignore
        row = self.__connection.query(statement, params)
        if not row:
            return None
        _id = row[0].iCODIGO_SC
        _desc = row[0].cDESC_SC
        _ativo = True if row[0].cATIVO_SC == "1" else False
        _rsalario = True if row[0].cRECEBE_SALARIO_SC == "1" else False
        status_colaborador = StatusColaborador(_id, _desc, _ativo, _rsalario)
        return status_colaborador
    
    def consultar_varios(self) -> list[StatusColaborador] | None:
        statement = """select iCODIGO_SC
                            , cDESC_SC
                            , cATIVO_SC
                            , cRECEBE_SALARIO_SC
                         from TB_STATUS_COLABORADOR
                        order by cDESC_SC"""
        rows = self.__connection.query(statement, [])
        if not rows:
            return None
        status_colaborador_list = []
        for row in rows: # type:ignore
            _id = row.iCODIGO_SC
            _desc = row.cDESC_SC
            _ativo = True if row.cATIVO_SC == "1" else False
            _rsalario = True if row.cRECEBE_SALARIO_SC == "1" else False
            status_colaborador = StatusColaborador(_id, _desc, _ativo, _rsalario)
            status_colaborador_list.append(status_colaborador)
        return status_colaborador_list

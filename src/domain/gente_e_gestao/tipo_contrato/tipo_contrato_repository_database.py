from src.domain.assets.assets import get_data_atual
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato import TipoContrato
from src.domain.gente_e_gestao.tipo_contrato.tipo_contrato_repository import TipoContratoRepository
from src.infra.database.database_connection import Connection


class TipoContratoRepositoryDataBase(TipoContratoRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection
    
    def salvar(self, tipo_contrato: TipoContrato, id_usuario: str) -> bool:
        statement = """insert into TB_TIPO_CONTRATO_COLABORADOR ( cDESC_TCC
                                                                , cATIVO_TCC
                                                                , cCOD_US_DIG_TCC
                                                                )
                       values (?, ?, ?)"""
        params = [
            tipo_contrato.descricao,
            tipo_contrato.ativo,
            id_usuario
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def alterar(self, tipo_contrato: TipoContrato, id_usuario: str) -> bool:
        statement = """update TB_TIPO_CONTRATO_COLABORADOR
                          set cATIVO_TCC = ?
                            , dDAT_ALT_TCC = ?
                            , cCOD_US_ALT_TCC = ?
                        where iCODIGO_TCC = ?"""
        _data = get_data_atual()
        params = [
            tipo_contrato.ativo,
            _data,
            id_usuario,
            tipo_contrato.id
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def excluir(self, id: int) -> bool:
        statement = """delete 
                         from TB_TIPO_CONTRATO_COLABORADOR
                        where iCODIGO_TCC = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int, desc: str = "") -> TipoContrato | None:
        statement = """select iCODIGO_TCC
                            , cDESC_TCC
                            , cATIVO_TCC
                         from TB_TIPO_CONTRATO_COLABORADOR
                        where """
        params:list = []
        if id > 0:
            statement += "iCODIGO_TCC = ?"
            params.append(id)
        else:
            statement += "cDESC_TCC = ?"
            params.append(desc)
        row = self.__connection.query(statement, params)
        if not row:
            return None
        _id = row[0].iCODIGO_TCC
        _desc = row[0].cDESC_TCC
        _ativo = True if row[0].cATIVO_TCC == "1" else False
        tipo_contrato = TipoContrato(_id, _desc, _ativo)
        return tipo_contrato
    
    def consultar_varios(self) -> list[TipoContrato] | None:
        statement = """select iCODIGO_TCC
                            , cDESC_TCC
                            , cATIVO_TCC
                         from TB_TIPO_CONTRATO_COLABORADOR
                        order by cDESC_TCC"""
        rows = self.__connection.query(statement, [])
        if not rows:
            return None
        tipo_contrato_list:list[TipoContrato] = []
        for row in rows:
            _id = row.iCODIGO_TCC
            _desc = row.cDESC_TCC
            _ativo = True if row.cATIVO_TCC == "1" else False
            tc = TipoContrato(_id, _desc, _ativo)
            tipo_contrato_list.append(tc)
        return tipo_contrato_list


    
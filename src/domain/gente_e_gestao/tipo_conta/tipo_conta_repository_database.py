from pytest import param
from src.domain.assets.assets import get_data_atual
from src.domain.gente_e_gestao.tipo_conta.tipo_conta import TipoConta
from src.domain.gente_e_gestao.tipo_conta.tipo_conta_repository import TipoContaRepository
from src.infra.database.database_connection import Connection


class TipoContaRepositoryDataBase(TipoContaRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection

    def salvar(self, tipo_conta: TipoConta, id_usuario: str) -> bool:
        statement = """insert into TB_TIPO_CONTA ( cDESC_TC
                                                 , cATIVO_TC   
                                                 ,cCOD_US_DIG_TC
                                                 )
                       values (?, ?, ?)"""
        params = [tipo_conta.descricao, tipo_conta.ativo, id_usuario]
        output = self.__connection.execute(statement, params)
        return output

    def alterar(self, tipo_conta: TipoConta, id_usuario: str) -> bool:
        statement = """update TB_TIPO_CONTA
                          set cATIVO_TC = ?
                            , dDAT_ALT_TC = ?
                            , cCOD_US_ALT_TC = ?
                        where iCODIGO_TC = ?"""
        data = get_data_atual()
        params = [
            tipo_conta.ativo, 
            data, 
            id_usuario, 
            tipo_conta.id
        ]
        output = self.__connection.execute(statement, params)
        return output

    def excluir(self, id: int) -> bool:
        statement = """delete from TB_TIPO_CONTA
                        where iCODIGO_TC = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output

    def consultar(self, id: int, desc: str = "") -> TipoConta | None:
        statement = """select iCODIGO_TC
                            , cDESC_TC
                            , cATIVO_TC
                         from TB_TIPO_CONTA
                        where """
        params = []
        if id > 0:
            statement += "iCODIGO_TC = ?"
            params.append(id)
        else:
            statement += "cDESC_TC = ?"
            params.append(desc) # type:ignore
        row = self.__connection.query(statement, params)
        if not row:
            return None
        _id = row[0].iCODIGO_TC
        _desc = row[0].cDESC_TC
        _ativo = True if row[0].cATIVO_TC == "1" else False
        tipo_conta = TipoConta(_id, _desc, _ativo)
        return tipo_conta


    def consultar_varios(self) -> list[TipoConta] | None:
        statement = """select iCODIGO_TC
                            , cDESC_TC
                            , cATIVO_TC
                         from TB_TIPO_CONTA
                        order by cDESC_TC"""
        rows = self.__connection.query(statement, [])
        if not rows:
            return None
        tipo_contas:list[TipoConta] = []
        for row in rows: # type:ignore
            _id = row.iCODIGO_TC
            _desc = row.cDESC_TC
            _ativo = True if row.cATIVO_TC == "1" else False 
            tipo_conta = TipoConta(_id, _desc, _ativo)
            tipo_contas.append(tipo_conta)
        return tipo_contas
        
    
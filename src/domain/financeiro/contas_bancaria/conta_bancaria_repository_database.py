from src.domain.financeiro.contas_bancaria.conta_bancaria import ContaBancaria
from src.domain.financeiro.contas_bancaria.conta_bancaria_repository import ContaBancariaRepository
from src.infra.database.database_connection import Connection


class ContaBancariaRepositoryDataBase(ContaBancariaRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection

    def salvar(self, conta_bancaria: ContaBancaria) -> bool:
        statement = """insert into TB_CONTA_BANCARIA ( iCOD_BC_CB
                                                     , cDESC_CB
                                                     , cCONTA_CB
                                                     , cATIVO_CB
                                                     )
                       values (?, ?, ?, ?)"""
        id_banco = conta_bancaria.id_banco
        descricao = conta_bancaria.descricao
        conta = conta_bancaria.conta
        ativo = conta_bancaria.ativo
        params = [id_banco, descricao, conta, ativo]
        output = self.__connection.execute(statement, params)
        return output
    
    def alterar(self, conta_bancaria: ContaBancaria) -> bool:
        statement = """update TB_CONTA_BANCARIA
                          set iCOD_BC_CB = ?
                            , cDESC_CB = ?
                            , cCONTA_CB = ?
                            , cATIVO_CB = ?
                        where iCODIGO_CB = ?"""
        id = conta_bancaria.id
        id_banco = conta_bancaria.id_banco
        descricao = conta_bancaria.descricao
        conta = conta_bancaria.conta
        ativo = conta_bancaria.ativo
        params = [id_banco, descricao, conta, ativo, id]
        output = self.__connection.execute(statement, params)
        return output
    
    def excluir(self, id: int) -> bool:
        statement = """delete from TB_CONTA_BANCARIA
                        where iCODIGO_CB = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int) -> ContaBancaria | None:
        statetment = """select iCODIGO_CB
                             , iCOD_BC_CB
                             , cDESC_CB
                             , cCONTA_CB
                             , cATIVO_CB
                          from TB_CONTA_BANCARIA
                         where iCODIGO_CB = ?"""
        params = [id]
        row = self.__connection.query(statetment, params)
        if not row:
            return None
        id = row[0].iCODIGO_CB
        id_banco = row[0].iCOD_BC_CB
        descricao = row[0].cDESC_CB
        conta = row[0].cCONTA_CB
        ativo = True if row[0].cATIVO_CB == "1" else False
        conta_bancaria = ContaBancaria(
            id,
            id_banco,
            descricao,
            conta,
            ativo
        )
        return conta_bancaria
    
    def consultar_varios(self) -> list[ContaBancaria] | None:
        statement = """select iCODIGO_CB
                            , iCOD_BC_CB
                            , cDESC_CB
                            , cCONTA_CB
                            , cATIVO_CB
                         from TB_CONTA_BANCARIA
                        order by cDESC_CB"""
        rows = self.__connection.query(statement, [])
        if not rows:
            return None
        contas_bancaria = []
        for row in rows: # type: ignore
            id = row.iCODIGO_CB
            desc = row.cDESC_CB
            id_banco = row.iCOD_BC_CB
            conta = row.cCONTA_CB
            ativo = True if row.cATIVO_CB == "1" else False
            contas_bancaria.append(ContaBancaria(id, id_banco, desc, conta, ativo))
        return contas_bancaria

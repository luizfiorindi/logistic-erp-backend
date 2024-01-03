
from src.domain.assets.assets import get_data_atual
from src.domain.financeiro.plano_contas.plano_contas import PlanoContas
from src.domain.financeiro.plano_contas.plano_contas_repository import PlanoContasRepository
from src.infra.database.database_connection import Connection


class PlanoContasRepositoryDataBase(PlanoContasRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection
    
    def salvar(self, planoContas: PlanoContas) -> bool:
        statement = """insert into tb_plano_contas ( iCOD_CC_PC
                                                   , cDESC_PC
                                                   , cATIVO_PC
                                                   , dDAT_CAD_PC
                                                   , cCOD_US_CAD_PC
                                                   )
                       values (?, ?, ?, ?, ?)"""
        id_cc = planoContas.id_centro_custo
        descricao = planoContas.descricao
        ativo = planoContas.ativo
        data = get_data_atual()
        id_usuario = planoContas.id_usuario
        params = [id_cc, descricao, ativo, data, id_usuario]
        output = self.__connection.execute(statement, params)
        return output
    
    def alterar(self, plano_contas: PlanoContas) -> bool:
        statement = """update tb_plano_contas
                          set cDESC_PC = ?
                            , cATIVO_PC = ?
                            , dDAT_ALT_PC = ?
                            , cCOD_US_ALT_PC = ?
                        where iCODIGO_PC = ?"""
        descricao = plano_contas.descricao
        ativo = plano_contas.ativo
        data = get_data_atual()
        id_usuario = plano_contas.id_usuario
        id = plano_contas.id
        params = [descricao, ativo, data, id_usuario, id]
        output = self.__connection.execute(statement, params)
        return output
    
    def excluir(self, id: int) -> bool:
        statement = """delete from tb_plano_contas
                        where iCODIGO_PC = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int) -> PlanoContas | None:
        statement = """select iCODIGO_PC
                            , iCOD_CC_PC
                            , cDESC_PC
                            , cATIVO_PC
                         from tb_plano_contas
                        where iCODIGO_PC = ?"""
        params = [id]
        row = self.__connection.query(statement, params)
        if not row:
            return None
        id = row[0].iCODIGO_PC
        id_centro_custo = row[0].iCOD_CC_PC
        descricao = row[0].cDESC_PC
        ativo = True if row[0].cATIVO_PC == "1" else False
        plano_contas = PlanoContas(id, id_centro_custo, descricao, ativo, "")
        return plano_contas
    
    def consultar_varios(self) -> list[PlanoContas] | None:
        statement = """select iCODIGO_PC
                            , iCOD_CC_PC
                            , cDESC_PC
                            , cATIVO_PC
                         from tb_plano_contas
                        order by cDESC_PC"""
        params = [] # type: ignore
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        planos_contas = []
        for row in rows: # type: ignore
            id = row.iCODIGO_PC
            id_centro_custo = row.iCOD_CC_PC
            descricao = row.cDESC_PC
            ativo = True if row.cATIVO_PC == "1" else False
            pc = PlanoContas(id, id_centro_custo, descricao, ativo, "")
            planos_contas.append(pc)
        return planos_contas

        
    
    
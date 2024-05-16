from datetime import datetime
from src.domain.assets.assets import get_data_atual
from src.domain.financeiro.contas_pagar.contas_pagar import ContasPagar
from src.domain.financeiro.contas_pagar.contas_pagar_repository import ContasPagarRepository, FiltrosContasPagar
from src.infra.database.database_connection import Connection


class ContasPagarRepositoryDataBase(ContasPagarRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection
    
    def lancar(self, contas_pagar: ContasPagar, id_usuario: str) -> bool:
        statement = """insert into TB_CONTAS_PAGAR ( cDESC_CP
                                                   , nCOD_CL_CP
                                                   , iCOD_CO_CP
                                                   , nVALOR_CP
                                                   , dDAT_VENCTO_CP
                                                   , cDADOS_PAGTO_CP
                                                   , cOBS_CP
                                                   , cDOCUMENTO_CP
                                                   , iCOD_CC_CP
                                                   , iCOD_PC_CP
                                                   , cPARCELA_CP
                                                   , cDESC_DOC_CP
                                                   , nCOD_FILIAL_CP
                                                   , dDAT_CADASTRO_CP
                                                   , cCOD_US_CADASTRO_CP
                                                   )
                       values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)"""
        data_cadastro = get_data_atual()
        params = [
            contas_pagar.descricao,
            contas_pagar.id_cliente,
            contas_pagar.id_colaborador,
            contas_pagar.valor,
            contas_pagar.data_vencimento,
            contas_pagar.dados_pagamento,
            contas_pagar.obs,
            contas_pagar.documento,
            contas_pagar.id_centro_custo,
            contas_pagar.id_plano_contas,
            contas_pagar.parcela,
            contas_pagar.descricao_parcela,
            contas_pagar.id_filial,
            data_cadastro,
            id_usuario
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def alterar(self, contas_pagar: ContasPagar, id_usuario: str) -> bool:
        statement = """update TB_CONTAS_PAGAR
                          set cDESC_CP = ?
                            , nCOD_CL_CP = ?
                            , iCOD_CO_CP = ?
                            , nVALOR_CP = ?
                            , dDAT_VENCTO_CP = ?
                            , cDADOS_PAGTO_CP = ?
                            , cOBS_CP = ? 
                            , cDOCUMENTO_CP = ?
                            , iCOD_CC_CP = ?
                            , iCOD_PC_CP = ?
                            , cPARCELA_CP = ?
                            , cDESC_DOC_CP = ?
                            , nCOD_FILIAL_CP = ?
                        where iCODIGO_CP = ?"""
        params = [
            contas_pagar.descricao,
            contas_pagar.id_cliente,
            contas_pagar.id_colaborador,
            contas_pagar.valor,
            contas_pagar.data_vencimento,
            contas_pagar.dados_pagamento,
            contas_pagar.obs,
            contas_pagar.documento,
            contas_pagar.id_centro_custo,
            contas_pagar.id_plano_contas,
            contas_pagar.parcela,
            contas_pagar.descricao_parcela,
            contas_pagar.id_filial,
            contas_pagar.id
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def excluir(self, id: int) -> bool:
        statement = """delete from TB_CONTAS_PAGAR
                        where iCODIGO_CP = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def aprovar(self, id: int, aprovado: bool, id_usuario: str) -> bool:
        statement = """update TB_CONTAS_PAGAR
                          set cAPROVADO_CP = ?
                            , dDAT_APROVADO_CP = ?
                            , cCOD_US_APROVADO_CP = ?
                        where iCODIGO_CP = ?"""
        data_aprovado = get_data_atual()
        params = [
            aprovado,
            data_aprovado,
            id_usuario,
            id
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def baixar(self, id: int, data_pagamento: datetime, id_conta_bancaria: int, valor_pago:float, id_usuario: str) -> bool:
        statement = """update TB_CONTAS_PAGAR
                          set dDAT_PAGTO_CP = ?
                            , nVALOR_PAGTO_CP = ?
                            , iCOD_CB_CP = ?
                            , cCOD_US_BAIXA_CP = ?
                        where iCODIGO_CP = ?"""
        params = [
            data_pagamento,
            valor_pago,
            id_conta_bancaria,
            id_usuario,
            id
        ]
        output = self.__connection.execute(statement, params)
        return output        
    
    def alterar_status(self, id: int, id_status: int, id_usuario: str) -> bool:
        statement = """update TB_CONTAS_PAGAR
                          set iCOD_SCP_CP = ?
                        where iCODIGO_CP = ?"""
        params = [
            id_status,
            id
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def cancelar_baixa(self, id: int, id_usuario: str) -> bool:
        statement = """update TB_CONTAS_PAGAR
                          set dDAT_PAGTO_CP = null
                            , nVALOR_PAGTO_CP = null
                            , iCOD_CB_CP = null
                            , cCOD_US_BAIXA_CP = null
                        where iCODIGO_CP = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int) -> ContasPagar | None:
        statement = """select iCODIGO_CP
                            , cDESC_CP
                            , nCOD_CL_CP
                            , CLIENTES.RAZ_SOC_CL as CLIENTE
                            , iCOD_CO_CP
                            , TB_COLABORADOR.cNOME_CO as COLABORADOR
                            , nVALOR_CP
                            , dDAT_VENCTO_CP
                            , cDADOS_PAGTO_CP
                            , cOBS_CP
                            , cDOCUMENTO_CP
                            , iCOD_SCP_CP
                            , TB_STATUS_CONTAS_PAGAR.cDESC_SCP as STATUS_CONTA
                            , iCOD_CC_CP
                            , TB_CENTRO_CUSTO.cDESC_CC as CENTRO_CUSTO
                            , iCOD_PC_CP
                            , TB_PLANO_CONTAS.cDESC_PC as PLANO_CONTAS
                            , dDAT_CADASTRO_CP
                            , cCOD_US_CADASTRO_CP
                            , cAPROVADO_CP
                            , dDAT_APROVADO_CP
                            , cCOD_US_APROVADO_CP
                            , dDAT_PAGTO_CP
                            , nVALOR_PAGTO_CP
                            , iCOD_CB_CP
                            , TB_CONTA_BANCARIA.cDESC_CB as CONTA_BANCARIA
                            , cCOD_US_BAIXA_CP
                            , cPARCELA_CP
                            , cDESC_DOC_CP
                            , iCOD_GN_CP
                            , nCOD_FILIAL_CP
                            , FILIAL.NOME_PONTO_CL as NOME_FILIAL
                            , nCOD_FATC_CP
                         from TB_CONTAS_PAGAR
                        inner join TB_CENTRO_CUSTO on TB_CENTRO_CUSTO.iCODIGO_CC = TB_CONTAS_PAGAR.iCOD_CC_CP
                        inner join TB_PLANO_CONTAS on TB_PLANO_CONTAS.iCODIGO_PC = TB_CONTAS_PAGAR.iCOD_PC_CP
                         left join CLIENTES on CLIENTES.CODIGO_CL = TB_CONTAS_PAGAR.nCOD_CL_CP
                         left join TB_COLABORADOR on TB_COLABORADOR.iCODIGO_CO = TB_CONTAS_PAGAR.iCOD_CO_CP
                         left join TB_STATUS_CONTAS_PAGAR on TB_STATUS_CONTAS_PAGAR.iCODIGO_SCP = TB_CONTAS_PAGAR.iCOD_SCP_CP
                         left join TB_CONTA_BANCARIA on TB_CONTA_BANCARIA.iCODIGO_CB = TB_CONTAS_PAGAR.iCOD_CB_CP
                         left join CLIENTES FILIAL on FILIAL.codigo_cl = TB_CONTAS_PAGAR.nCOD_FILIAL_CP
                        where iCODIGO_CP = ?"""
        params = [id]
        output = self.__connection.query(statement, params)
        if not output:
            return None
        row = output[0]
        contas_pagar = ContasPagar(
            id = row.iCODIGO_CP,
            descricao = row.cDESC_CP,
            id_cliente = row.nCOD_CL_CP,
            desc_cliente=row.CLIENTE,
            id_colaborador = row.iCOD_CO_CP,
            desc_colaborador=row.COLABORADOR,
            valor = row.nVALOR_CP,
            data_vencimento = row.dDAT_VENCTO_CP,
            dados_pagamento = row.cDADOS_PAGTO_CP,
            obs = row.cOBS_CP,
            documento = row.cDOCUMENTO_CP,
            id_status = row.iCOD_SCP_CP,
            desc_status=row.STATUS_CONTA,
            id_centro_custo = row.iCOD_CC_CP,
            desc_centro_custo=row.CENTRO_CUSTO,
            id_plano_contas = row.iCOD_PC_CP,
            desc_plano_contas=row.PLANO_CONTAS,
            data_cadastro = row.dDAT_CADASTRO_CP,
            usuario_cadastro = row.cCOD_US_CADASTRO_CP,
            aprovado = True if row.cAPROVADO_CP == "1" else False,
            data_aprovado = row.dDAT_APROVADO_CP,
            usuario_aprovado = row.cCOD_US_APROVADO_CP,
            data_pagamento = row.dDAT_PAGTO_CP,
            valor_pagamento = row.nVALOR_PAGTO_CP,
            id_conta_bancaria = row.iCOD_CB_CP,
            desc_conta_bancaria=row.CONTA_BANCARIA,
            usuario_baixa = row.cCOD_US_BAIXA_CP,
            parcela = row.cPARCELA_CP,
            descricao_parcela = row.cDESC_DOC_CP,
            id_guia_fiscal = row.iCOD_GN_CP,
            id_filial = row.nCOD_FILIAL_CP,
            desc_filial=row.NOME_FILIAL,
            id_faturamento_coligada = row.nCOD_FATC_CP,
        )
        return contas_pagar
    
    def consultar_varios(self, filtros: FiltrosContasPagar) -> list[ContasPagar] | None:
        statement = """select iCODIGO_CP
                            , cDESC_CP
                            , nCOD_CL_CP
                            , CLIENTES.RAZ_SOC_CL as CLIENTE
                            , iCOD_CO_CP
                            , TB_COLABORADOR.cNOME_CO as COLABORADOR
                            , nVALOR_CP
                            , dDAT_VENCTO_CP
                            , cDADOS_PAGTO_CP
                            , cOBS_CP
                            , cDOCUMENTO_CP
                            , iCOD_SCP_CP
                            , TB_STATUS_CONTAS_PAGAR.cDESC_SCP as STATUS_CONTA
                            , iCOD_CC_CP
                            , TB_CENTRO_CUSTO.cDESC_CC as CENTRO_CUSTO
                            , iCOD_PC_CP
                            , TB_PLANO_CONTAS.cDESC_PC as PLANO_CONTAS
                            , dDAT_CADASTRO_CP
                            , cCOD_US_CADASTRO_CP
                            , cAPROVADO_CP
                            , dDAT_APROVADO_CP
                            , cCOD_US_APROVADO_CP
                            , dDAT_PAGTO_CP
                            , nVALOR_PAGTO_CP
                            , iCOD_CB_CP
                            , TB_CONTA_BANCARIA.cDESC_CB as CONTA_BANCARIA
                            , cCOD_US_BAIXA_CP
                            , cPARCELA_CP
                            , cDESC_DOC_CP
                            , iCOD_GN_CP
                            , nCOD_FILIAL_CP
                            , FILIAL.NOME_PONTO_CL as NOME_FILIAL
                            , nCOD_FATC_CP
                         from TB_CONTAS_PAGAR
                        inner join TB_CENTRO_CUSTO on TB_CENTRO_CUSTO.iCODIGO_CC = TB_CONTAS_PAGAR.iCOD_CC_CP
                        inner join TB_PLANO_CONTAS on TB_PLANO_CONTAS.iCODIGO_PC = TB_CONTAS_PAGAR.iCOD_PC_CP
                         left join CLIENTES on CLIENTES.CODIGO_CL = TB_CONTAS_PAGAR.nCOD_CL_CP
                         left join TB_COLABORADOR on TB_COLABORADOR.iCODIGO_CO = TB_CONTAS_PAGAR.iCOD_CO_CP
                         left join TB_STATUS_CONTAS_PAGAR on TB_STATUS_CONTAS_PAGAR.iCODIGO_SCP = TB_CONTAS_PAGAR.iCOD_SCP_CP
                         left join TB_CONTA_BANCARIA on TB_CONTA_BANCARIA.iCODIGO_CB = TB_CONTAS_PAGAR.iCOD_CB_CP
                         left join CLIENTES FILIAL on FILIAL.codigo_cl = TB_CONTAS_PAGAR.nCOD_FILIAL_CP
                        where dDAT_VENCTO_CP >= ?
                          and dDAT_VENCTO_CP <= ?"""
        params:list = [
            filtros["data_ini_vencimento"], 
            filtros["data_fim_vencimento"]
        ]
        if filtros["documento"] != "":
            statement += " and cDOCUMENTO_CP = ?"
            params.append(filtros["documento"])
        if filtros["centro_custo"] > 0:
            statement += " and iCOD_CC_CP = ?"
            params.append(filtros["centro_custo"])
        if filtros["plano_contas"] > 0:
            statement += " and iCOD_PC_CP = ?"
            params.append(filtros["plano_contas"])
        if filtros["id_cliente"] > 0:
            statement += " and nCOD_CL_CP = ?"
            params.append(filtros["id_cliente"])
        if filtros["id_colaborador"] > 0:
            statement += " and iCOD_CO_CP = ?"
            params.append(filtros["id_colaborador"])
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        contas_pagar_list:list[ContasPagar] = []
        for row in rows:
            cp = ContasPagar(
                id = row.iCODIGO_CP,
                descricao = row.cDESC_CP,
                id_cliente = row.nCOD_CL_CP,
                desc_cliente=row.CLIENTE,
                id_colaborador = row.iCOD_CO_CP,
                desc_colaborador=row.COLABORADOR,
                valor = row.nVALOR_CP,
                data_vencimento = row.dDAT_VENCTO_CP,
                dados_pagamento = row.cDADOS_PAGTO_CP,
                obs = row.cOBS_CP,
                documento = row.cDOCUMENTO_CP,
                id_status = row.iCOD_SCP_CP,
                desc_status=row.STATUS_CONTA,
                id_centro_custo = row.iCOD_CC_CP,
                desc_centro_custo=row.CENTRO_CUSTO,
                id_plano_contas = row.iCOD_PC_CP,
                desc_plano_contas=row.PLANO_CONTAS,
                data_cadastro = row.dDAT_CADASTRO_CP,
                usuario_cadastro = row.cCOD_US_CADASTRO_CP,
                aprovado = True if row.cAPROVADO_CP == "1" else False,
                data_aprovado = row.dDAT_APROVADO_CP,
                usuario_aprovado = row.cCOD_US_APROVADO_CP,
                data_pagamento = row.dDAT_PAGTO_CP,
                valor_pagamento = row.nVALOR_PAGTO_CP,
                id_conta_bancaria = row.iCOD_CB_CP,
                desc_conta_bancaria=row.CONTA_BANCARIA,
                usuario_baixa = row.cCOD_US_BAIXA_CP,
                parcela = row.cPARCELA_CP,
                descricao_parcela = row.cDESC_DOC_CP,
                id_guia_fiscal = row.iCOD_GN_CP,
                id_filial = row.nCOD_FILIAL_CP,
                desc_filial=row.NOME_FILIAL,
                id_faturamento_coligada = row.nCOD_FATC_CP,
            )
            contas_pagar_list.append(cp)
        return contas_pagar_list
            
    
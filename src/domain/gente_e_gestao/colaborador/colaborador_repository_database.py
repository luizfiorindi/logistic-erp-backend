from src.domain.assets.assets import get_data_atual
from src.domain.gente_e_gestao.colaborador.colaborador import Colaborador
from src.domain.gente_e_gestao.colaborador.colaborador_repository import ColaboradorRepository
from src.infra.database.database_connection import Connection


class ColaboradorRepositoryDataBase(ColaboradorRepository):
    def __init__(self, connection:Connection) -> None:
        self.__connection = connection

    def salvar(self, colaborador: Colaborador, id_usuario: str) -> bool:
        statement = """insert into TB_COLABORADOR ( cNOME_CO
                                                  , cCPF_CO
                                                  , cRG_CO
                                                  , iCOD_GE_CO
                                                  , dDAT_NASC_CO
                                                  , iCOD_SC_CO
                                                  , nCOD_DP_CO
                                                  , iCOD_TS_CO
                                                  , iAGENCIA_CO
                                                  , iDIGITO_AG_CO
                                                  , iCONTA_CO
                                                  , iDIGITO_CONTA_CO
                                                  , iCOD_TC_CO
                                                  , iCOD_BC_CO
                                                  , cADIANTAMENTO_CO
                                                  , iCOD_TCC_CO
                                                  , cCONTA_PJ_CO
                                                  , cCNPJ_PJ_CO
                                                  , dDAT_INI_FERIAS_CO
                                                  , dDAT_FIM_FERIAS_CO
                                                  , cCHAVE_PIX_CO
                                                  , cCOD_US_DIG_CO
                                                  )
                       values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)"""
        params = [
            colaborador.nome,
            colaborador.cpf,
            colaborador.rg,
            colaborador.id_genero,
            colaborador.data_nascimento,
            colaborador.id_status,
            colaborador.id_departamento,
            colaborador.id_tipo_salario,
            colaborador.agencia,
            colaborador.digito_agencia,
            colaborador.conta,
            colaborador.digito_conta,
            colaborador.id_tipo_conta,
            colaborador.id_banco,
            colaborador.adiantamento,
            colaborador.id_tipo_contrato,
            colaborador.conta_pj,
            colaborador.cnpj_pj,
            colaborador.data_ini_ferias,
            colaborador.data_fim_ferias,
            colaborador.chave_pix,
            id_usuario
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def alterar(self, colaborador: Colaborador, id_usuario: str) -> bool:
        statement = """update TB_COLABORADOR
                          set cNOME_CO = ?
                            , cCPF_CO = ?
                            , cRG_CO = ?
                            , iCOD_GE_CO = ?
                            , dDAT_NASC_CO = ?
                            , iCOD_SC_CO = ?
                            , nCOD_DP_CO = ?
                            , iCOD_TS_CO = ?
                            , iAGENCIA_CO = ?
                            , iDIGITO_AG_CO = ?
                            , iCONTA_CO = ?
                            , iDIGITO_CONTA_CO = ?
                            , iCOD_TC_CO = ?
                            , iCOD_BC_CO = ?
                            , cADIANTAMENTO_CO = ?
                            , iCOD_TCC_CO = ?
                            , cCONTA_PJ_CO = ?
                            , cCNPJ_PJ_CO = ?
                            , dDAT_INI_FERIAS_CO = ?
                            , dDAT_FIM_FERIAS_CO = ?
                            , cCHAVE_PIX_CO = ?
                            , dDAT_ALT_CO = ?
                            , cCOD_US_ALT_CO = ?
                         where iCODIGO_CO = ?"""
        data_altual = get_data_atual()
        params = [
            colaborador.nome,
            colaborador.cpf,
            colaborador.rg,
            colaborador.id_genero,
            colaborador.data_nascimento,
            colaborador.id_status,
            colaborador.id_departamento,
            colaborador.id_tipo_salario,
            colaborador.agencia,
            colaborador.digito_agencia,
            colaborador.conta,
            colaborador.digito_conta,
            colaborador.id_tipo_conta,
            colaborador.id_banco,
            colaborador.adiantamento,
            colaborador.id_tipo_contrato,
            colaborador.conta_pj,
            colaborador.cnpj_pj,
            colaborador.data_ini_ferias,
            colaborador.data_fim_ferias,
            colaborador.chave_pix,
            data_altual,
            id_usuario,
            colaborador.id
        ]
        output = self.__connection.execute(statement, params)
        return output
    
    def excluir(self, id: int) -> bool:
        statement = """delete from TB_COLABORADOR
                        where iCODIGO_CO = ?"""
        params = [id]
        output = self.__connection.execute(statement, params)
        return output
    
    def consultar(self, id: int) -> Colaborador | None:
        statement = """select iCODIGO_CO
                            , cNOME_CO
                            , cCPF_CO
                            , cRG_CO
                            , iCOD_GE_CO
                            , dDAT_NASC_CO
                            , iCOD_SC_CO
                            , nCOD_DP_CO
                            , iCOD_TS_CO
                            , iAGENCIA_CO
                            , iDIGITO_AG_CO
                            , iCONTA_CO
                            , iDIGITO_CONTA_CO
                            , iCOD_TC_CO
                            , iCOD_BC_CO
                            , cADIANTAMENTO_CO
                            , iCOD_TCC_CO
                            , cCONTA_PJ_CO
                            , cCNPJ_PJ_CO
                            , dDAT_INI_FERIAS_CO
                            , dDAT_FIM_FERIAS_CO
                            , cCHAVE_PIX_CO
                         from TB_COLABORADOR
                        where iCODIGO_CO = ?"""
        params = [id]
        output = self.__connection.query(statement, params)
        if not output:
            return None
        row = output[0]
        colaborador = Colaborador(
                id=row.iCODIGO_CO,
                nome=row.cNOME_CO,
                cpf=row.cCPF_CO,
                rg=row.cRG_CO,
                id_genero=row.iCOD_GE_CO,
                data_nascimento=None if row.dDAT_NASC_CO is None else row.dDAT_NASC_CO.date(),
                id_status=row.iCOD_SC_CO,
                id_departamento=row.nCOD_DP_CO,
                id_tipo_salario=row.iCOD_TS_CO,
                agencia=row.iAGENCIA_CO,
                digito_agencia=row.iDIGITO_AG_CO,
                conta=row.iCONTA_CO,
                digito_conta=row.iDIGITO_CONTA_CO,
                id_tipo_conta=row.iCOD_TC_CO,
                id_banco=row.iCOD_BC_CO,
                adiantamento= True if row.cADIANTAMENTO_CO == "1" else False,
                id_tipo_contrato=row.iCOD_TCC_CO,
                conta_pj= True if row.cCONTA_PJ_CO == "1" else False,
                cnpj_pj=row.cCNPJ_PJ_CO,
                data_ini_ferias=None if row.dDAT_INI_FERIAS_CO is None else row.dDAT_INI_FERIAS_CO.date(),
                data_fim_ferias=None if row.dDAT_FIM_FERIAS_CO is None else row.dDAT_FIM_FERIAS_CO.date(),
                chave_pix=row.cCHAVE_PIX_CO,
        )
        return colaborador
    
    def consultar_varios(self, cpf: str | None = None, nome: str | None = None, id_status: int | None = None) -> list[Colaborador] | None:
        statement = """select iCODIGO_CO
                            , cNOME_CO
                            , cCPF_CO
                            , cRG_CO
                            , iCOD_GE_CO
                            , dDAT_NASC_CO
                            , iCOD_SC_CO
                            , nCOD_DP_CO
                            , iCOD_TS_CO
                            , iAGENCIA_CO
                            , iDIGITO_AG_CO
                            , iCONTA_CO
                            , iDIGITO_CONTA_CO
                            , iCOD_TC_CO
                            , iCOD_BC_CO
                            , cADIANTAMENTO_CO
                            , iCOD_TCC_CO
                            , cCONTA_PJ_CO
                            , cCNPJ_PJ_CO
                            , dDAT_INI_FERIAS_CO
                            , dDAT_FIM_FERIAS_CO
                            , cCHAVE_PIX_CO
                         from TB_COLABORADOR
                        where 1=1"""
        params:list = []
        if cpf is not None:
            statement += " and cCPF_CO = ?"
            params.append(cpf)
        if nome is not None:
            statement += " and cNOME_CO LIKE ?"
            params.append(f"%{nome}%")
        if id_status is not None:
            statement += " and iCOD_SC_CO = ?"
            params.append(id_status)
        statement += " order by cNOME_CO"
        rows = self.__connection.query(statement, params)
        if not rows:
            return None
        colaboradores:list[Colaborador] = []
        for row in rows:
            colaborador = Colaborador(  
                id=row.iCODIGO_CO,
                nome=row.cNOME_CO,
                cpf=row.cCPF_CO,
                rg=row.cRG_CO,
                id_genero=row.iCOD_GE_CO,
                data_nascimento= None if row.dDAT_NASC_CO is None else row.dDAT_NASC_CO.date(),
                id_status=row.iCOD_SC_CO,
                id_departamento=row.nCOD_DP_CO,
                id_tipo_salario=row.iCOD_TS_CO,
                agencia=row.iAGENCIA_CO,
                digito_agencia=row.iDIGITO_AG_CO,
                conta=row.iCONTA_CO,
                digito_conta=row.iDIGITO_CONTA_CO,
                id_tipo_conta=row.iCOD_TC_CO,
                id_banco=row.iCOD_BC_CO,
                adiantamento= True if row.cADIANTAMENTO_CO == "1" else False,
                id_tipo_contrato=row.iCOD_TCC_CO,
                conta_pj= True if row.cCONTA_PJ_CO == "1" else False,
                cnpj_pj=row.cCNPJ_PJ_CO,
                data_ini_ferias=None if row.dDAT_INI_FERIAS_CO is None else row.dDAT_INI_FERIAS_CO.date(),
                data_fim_ferias=None if row.dDAT_FIM_FERIAS_CO is None else row.dDAT_FIM_FERIAS_CO.date(),
                chave_pix=row.cCHAVE_PIX_CO,
            )
            colaboradores.append(colaborador)
        return colaboradores
        
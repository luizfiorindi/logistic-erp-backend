from src.domain.usuarios.perfil_acessos import PerfilAcesso
from src.domain.usuarios.perfil_acessos_dto import PerfilAcessoDTO
from src.infra.database.database_connection import Connection
from src.domain.usuarios.perfil_acessos import PerfilAcesso
from src.domain.usuarios.acessos import create_acessos
from src.domain.assets.assets import get_data_atual

class PerfilAcessoDTODataBase(PerfilAcessoDTO):
    def __init__(self, connection: Connection) -> None:
        self.connection = connection
        super().__init__()
    
    def get_perfil_all(self) -> list[PerfilAcesso] | None:
        rows = self.connection.query("select * from TB_PERFIL_ACESSO",[])
        lista_perfil:list[PerfilAcesso] = []
        if not rows:
            return None
        for row in rows:
            acessos = create_acessos()
            for column in row.cursor_description:
                column_name = column[0]
                if acessos.get(column_name):
                    value = row.__getattribute__(column_name)
                    acessos[column_name] = value
            ativo = True if row.cATIVO_PA == "1" else False
            perfil = PerfilAcesso(row.cNOME_PA, acessos, row.iCODIGO_PA, ativo)
            lista_perfil.append(perfil)
        return lista_perfil

    def get_perfil(self, id: int) -> PerfilAcesso | None:
        rows = self.connection.query("select * from TB_PERFIL_ACESSO where iCODIGO_PA = ?",[id])
        if not rows:
            return None
        for row in rows:
            acessos = create_acessos()
            for column in row.cursor_description:
                column_name = column[0]
                if acessos.get(column_name):
                    value = row.__getattribute__(column_name)
                    acessos[column_name] = value
            ativo = True if row.cATIVO_PA == "1" else False
            perfil = PerfilAcesso(row.cNOME_PA, acessos, row.iCODIGO_PA, ativo)    
        return perfil
    
    def set_perfil(self, perfil: PerfilAcesso, id_usuario_admin: str) -> bool | str:
        sql = "insert into TB_PERFIL_ACESSO (cNOME_PA, cATIVO_PA, cCOD_US_CAD_PA, dDAT_CAD_PA"
        values = "values (?,?,?,?"
        ativo = "1" if perfil.ativo else "0"
        data_atual = get_data_atual()
        params = [perfil.nome, ativo, id_usuario_admin, data_atual]
        for key, value in perfil.acessos.items():
            sql += ", " + key
            values += ",?"
            params.append(value)
        values += ")"
        sql += ") " + values
        retorno = self.connection.execute(sql, params)
        if not retorno:
            return "Perfil não pode ser salvo"
        return retorno
    
    def update_perfil(self, perfil: PerfilAcesso, id_usuario_admin: str) -> bool | str:
        sql = """update TB_PERFIL_ACESSO 
                    set cNOME_PA = ?
                      , cATIVO_PA = ?
                      , cCOD_US_ALT_PA = ?
                      , dDAT_ALT_PA = ?
        """
        ativo = "1" if perfil.ativo else "0"
        data_atual = get_data_atual()
        params = [
            perfil.nome,
            ativo,
            id_usuario_admin,
            data_atual,
        ]
        for key, value in perfil.acessos.items():
            sql += ", " + key + " = ?"
            params.append(value)
        sql += " where iCODIGO_PA = ?"
        params.append(perfil.id)
        retorno = self.connection.execute(sql, params)
        if not retorno:
            return "Perfil não pode ser alterado"
        return retorno

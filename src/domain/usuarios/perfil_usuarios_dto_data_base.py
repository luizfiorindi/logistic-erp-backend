from src.domain.usuarios.perfil_usuarios_dto import PerfilUsuarioDTO
from src.infra.database.database_connection import Connection


class PerfilUsuarioDTODataBase(PerfilUsuarioDTO):
    def __init__(self, connection: Connection) -> None:
        self.connection = connection
        super().__init__()
    
    def add_usuario_perfil(self, id_usuario: str, id_perfil: int) -> bool | str:
        sql = "insert into TB_PERFIL_USUARIO (cCOD_US_PU, iCOD_PA_PU) values (?, ?)"
        params = [id_usuario, id_perfil]
        retorno = self.connection.execute(sql, params)
        if not retorno:
            return "Perfil não pode ser adicionado"
        return retorno
    
    def get_usuario_perfil(self, id_usuario: str) -> list[dict] | None:
        sql = "select cCOD_US_PU, iCOD_PA_PU from TB_PERFIL_USUARIO where cCOD_US_PU = ?"
        params = [id_usuario]
        rows = self.connection.query(sql, params)
        perfil_usuario:list[dict] = []
        if not rows:
            return None
        for row in rows:
            perfil_usuario.append({
                "id_usuario": row.cCOD_US_PU,
                "id_perfil": row.iCOD_PA_PU
            })
        return perfil_usuario
        
    
    def delete_usuario_perfil(self, id_usuario: str, id_perfil: int) -> bool | str:
        sql = "delete from TB_PERFIL_USUARIO where cCOD_US_PU = ? and iCOD_PA_PU = ?"
        params = [id_usuario, id_perfil]
        retorno = self.connection.execute(sql, params)
        if not retorno:
            return "Perfil não pode ser excluído"
        return retorno
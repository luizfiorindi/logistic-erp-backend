from src.domain.clientes.cep_repository import CepRepository
from src.domain.clientes.cep import Cep
from src.infra.database.database_connection import Connection


class CepRepositoryDataBase(CepRepository):
    def __init__(self, connection: Connection) -> None:
        self.connection = connection
        super().__init__()

    def consultar_cep(self, cep: str) -> Cep | None:
        self.cep = cep
        rows = self.connection.query("SELECT * FROM LOGRADOURO WHERE CEP_LOG = ?", [cep])
        
        if not rows:
            return None

        _id = rows.CODIGO_LOG
        _municipio = rows.MUNICIPIO_LOG
        _tipo = rows.TIPO_LOG
        _nome = rows.NOME_LOG
        _complemento = rows.COMPLE_LOG
        _bairro = rows.BAIRRO_LOG
        _abrev_bairro = rows.ABREV_BAI_LOG
        _uf = rows.UF_LOG
        _cep = rows.CEP_LOG
        _usuario_cadastro = rows.COD_USU_CAD
        _data_atualizacao = rows.dATUALIZACAO_LOG

        dados_cep = Cep(_id, _municipio, _tipo, _nome, _complemento, _bairro, _abrev_bairro, _uf, _cep, _usuario_cadastro, _data_atualizacao)
        return dados_cep

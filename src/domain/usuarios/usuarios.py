class Usuario:
    def __init__(self, id: str, nome: str, email: str, senha: str) -> None:
        self._id = id
        self._nome = nome
        self._email = email
        self._senha = senha

    @property
    def get_id(self):
        return self._id

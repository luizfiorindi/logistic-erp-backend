import re

class ValidaSenha:
    @staticmethod
    def validar(senha: str) -> bool:
        reg = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[@!?$+._\-])[a-zA-Z0-9@!?$+._\-]{8,}$")
        return True if reg.match(senha) else False
        
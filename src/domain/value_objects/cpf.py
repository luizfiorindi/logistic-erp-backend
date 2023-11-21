import re


class Cpf:
    def __init__(self, cpf: str):
        self.cpf = cpf

    def validate(self) -> bool:
        self.cpf = re.sub(r"\D", "", self.cpf)
        if (len(self.cpf) == 11) is False:
            return False
        if Cpf.digitos_iguais(self):
            return False
        digito1: str = Cpf.calcula_digito(self, self.cpf[:9], 10)
        digito2: str = Cpf.calcula_digito(self, self.cpf[:9] + digito1, 11)
        return self.cpf[9:11] == digito1 + digito2

    def digitos_iguais(self) -> bool:
        posicao1 = self.cpf[:1]
        return self.cpf == posicao1*11

    def calcula_digito(self, numero_cpf: str, fator: int) -> str:
        self.numero_cpf = numero_cpf
        self.fator = fator
        total = 0
        for digito in list(self.numero_cpf):
            if self.fator > 1:
                total = total + (int(digito) * self.fator)
            self.fator = self.fator - 1
        resto = total % 11
        return "0" if (resto < 2) else str(11 - resto)

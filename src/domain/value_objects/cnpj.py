import re


class Cnpj:
    def __init__(self, cnpj: str):
        self.cnpj = cnpj

    def validate(self) -> bool:
        self.cnpj = re.sub(r"\D", "", self.cnpj)
        if (len(self.cnpj) == 14) is False:
            return False
        if Cnpj.digitos_iguais(self):
            return False
        digito1 = Cnpj.calcula_digito(self, self.cnpj[:12], 5)
        digito2 = Cnpj.calcula_digito(self, self.cnpj[:12] + digito1, 6)
        return self.cnpj[12:14] == digito1 + digito2

    def digitos_iguais(self) -> bool:
        posicao1 = self.cnpj[:1]
        return self.cnpj == posicao1*14

    def calcula_digito(self, numero_cnpj: str, fator: int) -> str:
        self.numero_cnpj = numero_cnpj
        self.fator = fator
        total = 0
        for digito in list(self.numero_cnpj):
            if self.fator > 1:
                total = total + (int(digito) * self.fator)
            self.fator = 9 if self.fator <= 2 else self.fator - 1
        resto = total % 11
        return "0" if (resto < 2) else str(11 - resto)

from datetime import datetime
from pytz import timezone  # type: ignore
from src.domain.assets.environ_variables import EnvironVariables
import rsa
import re

env_var = EnvironVariables()


def get_data_atual() -> datetime:
    fuso_horario = env_var.timezone
    data_atual = datetime.now(tz=timezone(fuso_horario))
    return data_atual


def generate_keys():
    (public_key, private_key) = rsa.newkeys(1024)
    return public_key.save_pkcs1("PEM"), private_key.save_pkcs1("PEM")


def valida_email(email: str) -> bool:
    reg = re.compile(r"([A-Za-z0-9]+[.-_])*[A-Za-z0-9]+@[A-Za-z0-9-]+(\.[A-Z|a-z]{2,})+")
    return True if reg.match(email) else False

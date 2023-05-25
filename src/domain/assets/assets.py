from datetime import datetime
from pytz import timezone # type: ignore
from dotenv import load_dotenv
import os
import rsa
import pathlib

load_dotenv()

def get_data_atual() -> datetime:
    fuso_horario = os.environ["TIMEZONE"]
    data_atual = datetime.now(tz=timezone(fuso_horario))
    return data_atual

def generate_keys():
    (public_key, private_key) = rsa.newkeys(1024)
    return public_key.save_pkcs1("PEM"), private_key.save_pkcs1("PEM")
    

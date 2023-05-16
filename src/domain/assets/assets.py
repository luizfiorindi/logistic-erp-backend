from datetime import datetime
from pytz import timezone # type: ignore
from dotenv import load_dotenv
import os

load_dotenv()

def get_data_atual() -> datetime:
    fuso_horario = os.environ["TIMEZONE"]
    data_atual = datetime.now(tz=timezone(fuso_horario))
    return data_atual

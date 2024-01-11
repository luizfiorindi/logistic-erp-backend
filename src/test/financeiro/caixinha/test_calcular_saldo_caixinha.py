from src.domain.financeiro.caixinha.caixinha import Caixinha
from datetime import datetime
from src.domain.financeiro.caixinha.calcular_saldo_caixinha import CalcularSaldoCaixinha
    

def test_deve_calcular_o_saldo_do_caixinha_com_5_lançamentos():
    calcular_saldo = CalcularSaldoCaixinha()
    caixinhas = [
        Caixinha(1, "teste 1", "c", 25.50, datetime(2024, 1, 5), 1, "sistema", datetime(2024, 1, 5)),
        Caixinha(2, "teste 2", "c", 30.50, datetime(2024, 1, 3), 1, "sistema", datetime(2024, 1, 3)),
        Caixinha(3, "teste 3", "D", 45.00, datetime(2024, 1, 4), 1, "sistema", datetime(2024, 1, 4)),
        Caixinha(4, "teste 4", "c", 72.25, datetime(2024, 1, 2), 1, "sistema", datetime(2024, 1, 2)),
        Caixinha(3, "teste 3", "D", 10.00, datetime(2024, 1, 4), 1, "sistema", datetime(2024, 1, 4)),
    ]
    saldo = calcular_saldo.execute(caixinhas)
    assert saldo == 73.25

def test_nao_deve_calcular_o_saldo_do_caixinha_sem_lançamentos():
    calcular_saldo = CalcularSaldoCaixinha()
    caixinhas = []
    saldo = calcular_saldo.execute(caixinhas)
    assert saldo == 0

def test_deve_calcular_o_saldo_do_caixinha_com_um_lancamento():
    calcular_saldo =CalcularSaldoCaixinha()
    caixinhas = [
        Caixinha(1, "teste 1", "c", 25.50, datetime(2024, 1, 5), 1, "sistema", datetime(2024, 1, 5)),
    ]
    saldo = calcular_saldo.execute(caixinhas)
    assert saldo == 25.50
from src.infra.api.modules.core_module import CoreModule
from src.infra.api.modules.financeiro.banco_module import BancoModule
from src.infra.api.modules.financeiro.centro_custo_module import CentroCustoModule
from src.infra.api.modules.financeiro.conta_bancaria_module import ContaBancariaModule


class FinanceiroModule:
    def __init__(self, core_module: CoreModule) -> None:
        BancoModule(core_module)
        ContaBancariaModule(core_module)
        CentroCustoModule(core_module)

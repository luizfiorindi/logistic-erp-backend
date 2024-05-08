from src.infra.api.modules.core_module import CoreModule
from src.infra.api.modules.financeiro.banco_module import BancoModule
from src.infra.api.modules.financeiro.caixinha_module import CaixinhaModule
from src.infra.api.modules.financeiro.categoria_caixinha_module import CategoriaCaixinhaModule
from src.infra.api.modules.financeiro.centro_custo_module import CentroCustoModule
from src.infra.api.modules.financeiro.conta_bancaria_module import ContaBancariaModule
from src.infra.api.modules.financeiro.contas_pagar_module import ContasPagarModule
from src.infra.api.modules.financeiro.plano_contas_module import PlanoContasModule
from src.infra.api.modules.financeiro.status_contas_pagar_module import StatusContasPagarModule


class FinanceiroModule:
    def __init__(self, core_module: CoreModule) -> None:
        BancoModule(core_module)
        ContaBancariaModule(core_module)
        CentroCustoModule(core_module)
        PlanoContasModule(core_module)
        CategoriaCaixinhaModule(core_module)
        CaixinhaModule(core_module)
        StatusContasPagarModule(core_module)
        ContasPagarModule(core_module)


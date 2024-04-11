from src.infra.api.modules.core_module import CoreModule
from src.infra.api.modules.gente_e_gestao.colaborador_module import ColaboradorModule
from src.infra.api.modules.gente_e_gestao.genero_module import GeneroModule
from src.infra.api.modules.gente_e_gestao.status_colaborador_module import StatusColaboradorModule
from src.infra.api.modules.gente_e_gestao.tipo_conta_module import TipoContaModule
from src.infra.api.modules.gente_e_gestao.tipo_contrato_module import TipoContratoModule
from src.infra.api.modules.gente_e_gestao.tipo_salario_module import TipoSalarioModule


class GenteEGestaoModule:
    def __init__(self, core_module:CoreModule) -> None:
        GeneroModule(core_module)
        TipoContaModule(core_module)
        StatusColaboradorModule(core_module)
        TipoSalarioModule(core_module)
        TipoContratoModule(core_module)
        ColaboradorModule(core_module)


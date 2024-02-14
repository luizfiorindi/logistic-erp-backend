from src.infra.api.modules.core_module import CoreModule
from src.infra.api.modules.gente_e_gestao.genero_module import GeneroModule


class GenteEGestaoModule:
    def __init__(self, core_module:CoreModule) -> None:
        GeneroModule(core_module)
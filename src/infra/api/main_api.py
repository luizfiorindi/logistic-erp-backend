from src.domain.assets.environ_variables import EnvironVariables
from src.domain.assets.log_config import LOGConfig
from src.infra.api.modules.assets_module import AssetsModule
from src.infra.api.modules.auth_module import AuthModule
from src.infra.api.modules.core_module import CoreModule
from src.infra.api.modules.financeiro_module import FinanceiroModule
from src.infra.api.modules.gente_e_gestao_module import GenteEGestaoModule
from src.infra.api.modules.usuarios_module import UsuariosModule


# environment
env_var = EnvironVariables()
if env_var.environment == "production":
    LOGConfig().set_log(env_var.base_path_log + "logs.log")

# modules
core_module = CoreModule(env_var)
AuthModule(core_module)
UsuariosModule(core_module)
FinanceiroModule(core_module)
GenteEGestaoModule(core_module)
AssetsModule(core_module)


if __name__ == "__main__":
    httpserver = core_module.get_httpserver
    httpserver.run()

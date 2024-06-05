class CepModule:
    def __init__(self, core_module: CoreModule) -> None:
        self.__connection = core_module.get_connection
        self.__httpserver = core_module.get_httpserver
        self.__auth_middleware = core_module.get_auth_middleware
        self.__auth_controller = core_module.get_auth_controller
        self.__cep_repository = CepRepositoryDataBase(self.__connection)
        self.__salvar_cep = SalvarCep(self.__cep_repository)
        self.__alterar_cep = AlterarCep(self.__cep_repository)
        self.__consultar_cep = ConsultarCep(self.__cep_repository)
        self.__cep_api_controller = CepApiController(self.__auth_controller, 
                                                    self.__salvar_cep, 
                                                    self.__alterar_cep, 
                                                    self.__consultar_cep
                                                    )
        self.__set_routes()

    def __set_routes(self):
        RoutesCepAPIController(self.__httpserver, self.__auth_middleware, self.__cep_api_controller)
        
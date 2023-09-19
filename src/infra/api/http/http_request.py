class HttpRequest:
    def __init__(self, req) -> None:
        self.__data = req.get_json()
        self.__authorization = req.authorization
        self.__ip = req.remote_addr

    @property
    def data(self):
        return self.__data
    
    @property
    def authorization(self):
        return self.__authorization
    
    @property
    def ip(self):
        return self.__ip
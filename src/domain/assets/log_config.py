import logging

class LOGConfig:
    def __init__(self, file_name: str) -> None:
        self.set_log(file_name)

    def set_log(self, file_name: str):
        logging.basicConfig(
            filename=file_name,
            level=logging.DEBUG,
            format="%(asctime)s %(levelname)s %(name)s %(threadName)s : %(message)s"
        )
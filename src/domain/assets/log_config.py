import logging


class LOGConfig:

    @staticmethod
    def set_log(file_name: str):
        logging.basicConfig(
            filename=file_name,
            level=logging.DEBUG,
            encoding="utf-8",
            format="%(asctime)s %(levelname)s %(name)s %(threadName)s : %(message)s"
        )

    @staticmethod
    def get_log(name: str):
        return logging.getLogger(name)

import logging
import datetime
class ETFLogger:
    def getLogger():
        logger=logging.getLogger(__name__)
        logger.propagate=False
        def logfile_name():
            return str(datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")) + ".log"
        stream_handler = logging.StreamHandler()
        file_handler=logging.FileHandler(logfile_name())
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        stream_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)
        file_handler.setLevel(logging.ERROR)
        logger.addHandler(stream_handler)
        logger.addHandler(file_handler)
        return logger
    def __init__(self):
        self.logger = self.getLogger()

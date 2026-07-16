import logging
import datetime
import argparse
#creating a logger class to log messages to both console and file
class ETFLogger:

    #defining the constructor to initialize the logger, the name defaults to whatever module will call the logger
    def __init__(self, name=__name__):
        self.logger = logging.getLogger(name)
    
    #defining the getlogger function
    def getlogger(self,name):
        
        #added a parser logic to enable debug mode. example: python src/getEtfList.py --debug
        
        parser=argparse.ArgumentParser(description='ETF Logger')
        parser.add_argument('--debug', action='store_true', help='Enable debug mode')
        args=parser.parse_args()

        if args.debug:
            logging_level=logging.DEBUG
        else:
            logging_level=logging.INFO
        
        #defining the logger now
        logger=logging.getLogger(name)
        
        #checking if the logger has handlers already to avoid duplicate logs
        if not logger.hasHandlers():
            logger.setLevel(logging_level)

            #setting the log name string using current date time
            log_name=f"logs/{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"

            formatter=logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            
            #setting up the stream handler to log to console and file handler to log to a file
            stream_handler=logging.StreamHandler()
            stream_handler.setLevel(logging_level)
            stream_handler.setFormatter(formatter)

            #setting up the file handler to log to a file with WARNING level and above
            file_handler=logging.FileHandler(log_name,delay=True)
            file_handler.setLevel(logging.WARNING)
            file_handler.setFormatter(formatter)
            
            logger.addHandler(stream_handler)
            logger.addHandler(file_handler)

        return logger

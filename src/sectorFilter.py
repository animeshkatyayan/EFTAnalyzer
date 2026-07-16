#this class is supposed to import getetflist and filter out tickers for a particular sector
from getEtfList import EtfList
import yfinance as yf

class SectorFilter:
    def __init__(self, sector):
        self.sector=sector
        self.sector_wise_tickers= self.get_sector_wise_ticker_list()
    
    def get_sector_wise_ticker_list(self):
        filtered_list=[]
        etl=EtfList('US', 'NASDAQ' , 'technology')
        for ticker in etl.tickers:
            info_dict= yf.Ticker(ticker).info
            print(info_dict['category'])
        return filtered_list
from yfinance import ETFQuery
class EtfList:
    def __init__(self, region, index, sector):
        self.region = region
        self.index = index
        self.sector = sector
        self.etf_list= ETFQuery(region=self.region, index=self.index, sector=self.sector).get_etfs()
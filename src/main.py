from sectorFilter import SectorFilter
import yfinance as yf
my_tickers= SectorFilter("Technology")
print(len(my_tickers))

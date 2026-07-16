from yfinance import ETFQuery
import yfinance as yf
from ETFLogger import ETFLogger

el = ETFLogger().getlogger(__name__)

#class to hold the ticker object with some other data
class EtfList:

    def __init__(self, region, index, sector):
        self.region = region
        self.index = index
        self.sector = sector
        self.tickers = self.populate_etf_list()
#main logic for querying and populating the ETF list

    def populate_etf_list(self):
        query = ETFQuery('is-in', ['exchange', 'NMS', 'NGM', 'NCM'])
        all_ticker=[]
        offset = 0
        batch_size = 250  # 250 is the maximum allowed by Yahoo per request
        
        el.info("Fetching tickers...")
        while True:
            try:
                
                #running the screening. it will fetch 250 results of page {offset} at a time
                screen_result = yf.screen(query, size=batch_size, offset=offset)
                quotes = screen_result.get('quotes', [])
                
                #once the quotes are not being returned, we have reached the end of the list and can break out of the loop
                if not quotes:
                    break
                
                page_tickers = [q['symbol'] for q in quotes if 'symbol' in q]
                el.info(f"Fetched rows {offset} to {offset + len(page_tickers)}...")
                
                #fetching all ticker pages and adding them to the all_ticker list
                all_ticker.extend(page_tickers)
                offset += batch_size
            except Exception as e:
                el.error(f"An error occurred: {e}")
                break
        if (len(all_ticker)>0):
            el.info(f"Success! Total tickers pulled: {len(all_ticker)}")
        else:
            el.warning(f"Failed to pull tickers, there is some problem!!!")
        return all_ticker
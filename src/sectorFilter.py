#this class is supposed to import getetflist and filter out tickers for a particular sector
from getEtfList import EtfList
import yfinance as yf
from ETFLogger import ETFLogger
import concurrent.futures
import time
import random
import numpy as np
import pandas as pd
#importing the logger to log the errors and info messages
el=ETFLogger().getlogger(__name__)

class SectorFilter:
    def __init__(self, sector):
        self.sector=sector

        #adding the sector wise tickers to the class variable to be accessed later
        self.sector_wise_tickers= self.get_sector_wise_ticker_list()
    
    def get_sector_wise_ticker_list(self):
        filtered_list = []
        etl = EtfList('US', 'NASDAQ', 'Equity Energy')
        tickers = etl.populate_etf_list()
        
        el.info(f"Starting safe sequential fetch for {len(tickers)} tickers...")
        
        for index, ticker in enumerate(tickers):
            try:
                # 1. Fetch the stock info
                info_dict = yf.Ticker(ticker).info
                
                # Using .get() prevents KeyError crashes if the key is missing!
                if info_dict.get('category') == self.sector:
                    time.sleep(random.uniform(0.2, 0.5))
                    risk_metrics=self.get_risk_metrics(asset_ticker=ticker)
                    new_row={
                        "Ticker": ticker,
                        "NAV": info_dict.get('navPrice', None),
                        "Name": info_dict.get('longName', None),
                        "PE_Ratio": info_dict.get('trailingPE', None),
                        "volume": info_dict.get('volume', None),
                        "Total_Assets": info_dict.get('totalAssets', None),
                        "bid": info_dict.get('bid', None),
                        "Ask": info_dict.get('ask', None),
                        "Spread": float(info_dict.get('ask', 0)) - float(info_dict.get('bid', 0)),
                        "52 weeks low": info_dict.get('fiftyTwoWeekLow', None),
                        "52 weeks high": info_dict.get('fiftyTwoWeekHigh', None),
                        "Trailing Dividend Yield": info_dict.get('trailingAnnualDividendYield', None),
                        "Year to date return": info_dict.get('ytdReturn', None),
                        "3 year average return": info_dict.get('threeYearAverageReturn', None),
                        "5 year average return": info_dict.get('fiveYearAverageReturn', None),
                        "Trailing 3 month return": info_dict.get('trailingThreeMonthNavReturns', None),
                        "Expense Ratio": info_dict.get('netExpenseRatio', None),
                        "PB Ratio": info_dict.get('priceToBook', None),
                        "Dividend yield": info_dict.get('dividendYield', None),
                        "Sharpe Ratio": risk_metrics["Sharpe"],
                        "Alpha": risk_metrics["Alpha"],
                        "Beta": risk_metrics["Beta"],
                        "Sortino Ratio": risk_metrics["Sortino"]

                    }
                    filtered_list.append(new_row)
                
                # 2. THE JITTER: Pause randomly between 0.5 and 1.5 seconds.
                # This is the secret to not getting blocked.
                time.sleep(random.uniform(0.2, 0.5))
                
                # Log progress every 50 tickers so you know it's working
                if index % 50 == 0 and index > 0:
                    el.info(f"Progress: Processed {index}/{len(tickers)} tickers...")
                    
            except Exception as e:
                # 3. THE EMERGENCY BRAKE: 
                # If Yahoo catches on and rate-limits us, STOP immediately.
                if "Too Many Requests" in str(e) or "Rate limited" in str(e):
                    el.critical(f"Rate limit hit at ticker {ticker}! Stopping script to protect IP.")
                    break 
                    
                el.error(f"Error fetching info for ticker {ticker}: {e}")
                
        return pd.DataFrame(filtered_list)

    def get_risk_metrics(self,asset_ticker, benchmark_ticker="^VIX", rf_rate=0.04):
        # 1. Download data
        el.debug(f"Fetching data for {asset_ticker} and benchmark {benchmark_ticker}...")
        df = yf.download([asset_ticker, benchmark_ticker], period="1y", progress=False)
        
        # Safely extract Close prices (handles yfinance MultiIndex headers)
        if 'Close' in df:
            prices = df['Close']
        else:
            prices = df
            
        # Calculate daily returns and drop missing dates
        returns = prices.pct_change().dropna()
        
        # -------------------------------------------------------------------
        # GUARDRAIL: Check if we have at least 2 overlapping data points
        # -------------------------------------------------------------------
        if returns.empty or len(returns) < 2 or asset_ticker not in returns or benchmark_ticker not in returns:
            print(f"Warning: Insufficient overlapping data for {asset_ticker} and {benchmark_ticker}.")
            return {
                "Asset": asset_ticker,
                "Benchmark": benchmark_ticker,
                "Sharpe": None,
                "Sortino": None,
                "Beta": None,
                "Alpha": None
            }

        asset = returns[asset_ticker]
        benchmark = returns[benchmark_ticker]
        
        # 2. Risk Calculations (safe to run now)
        sharpe = (asset.mean() * 252 - rf_rate) / (asset.std() * np.sqrt(252))
        
        downside_std = asset[asset < 0].std() * np.sqrt(252)
        sortino = (asset.mean() * 252 - rf_rate) / downside_std if downside_std > 0 else None
        
        # Covariance & Beta calculation
        cov = np.cov(asset, benchmark)[0, 1]
        benchmark_var = np.var(benchmark)
        
        beta = cov / benchmark_var if benchmark_var > 0 else None
        
        if beta is not None:
            expected_return = rf_rate + beta * (benchmark.mean() * 252 - rf_rate)
            actual_return = asset.mean() * 252
            alpha = actual_return - expected_return
        else:
            alpha = None

        return {
            "Asset": asset_ticker,
            "Benchmark": benchmark_ticker,
            "Sharpe": round(float(sharpe), 2) if sharpe is not None else None,
            "Sortino": round(float(sortino), 2) if sortino is not None else None,
            "Beta": round(float(beta), 2) if beta is not None else None,
            "Alpha": round(float(alpha), 4) if alpha is not None else None
        }
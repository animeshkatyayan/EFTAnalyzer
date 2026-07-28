
import pandas as pd
import DataAnalyzer as da
from getEtfList import EtfList
from sectorFilter import SectorFilter
# #df=pd.read_csv('data/sector_wise_tickers.csv')
# num_rows=df.shape[0]
# num_columns=df.shape[1]
def get_top7_stocks():
        removed_low_volume_etf= da.remove_rows_for_value_in_range(df,column_name="volume",min_value=0, max_value=10000)
        sorted_for_ytd_returns=da.sort_data(removed_low_volume_etf,sort_by="Year to date return", ascending=False)
        removed_low_annual_returns=da.remove_rows_from_end(sorted_for_ytd_returns,num_rows=5)
        sorted_for_3yrs_returns=da.sort_data(removed_low_annual_returns,sort_by="3 year average return", ascending=False)
        removed_low_3yrs_returns=da.remove_rows_from_end(sorted_for_3yrs_returns,num_rows=5)
        sorted_for_5yrs_returns=da.sort_data(removed_low_3yrs_returns,sort_by="5 year average return", ascending=False)
        removed_low_5yrs_returns=da.remove_rows_from_end(sorted_for_5yrs_returns,num_rows=5)
        sorted_for_sharpe_ratio=da.sort_data(removed_low_5yrs_returns,sort_by="Sharpe Ratio", ascending=False)
        removed_low_Sharpe_ratio=da.remove_rows_from_end(sorted_for_sharpe_ratio, num_rows=5)
        sorted_for_alpha=da.sort_data(removed_low_Sharpe_ratio,sort_by="Alpha",ascending=False)
        removed_low_alpha=da.remove_rows_from_end(sorted_for_alpha, num_rows=5)
        sorted_for_pe_ratio=da.sort_data(removed_low_alpha,sort_by="PE_Ratio",ascending=True)
        removed_high_pe_ratio=da.remove_rows_from_end(sorted_for_pe_ratio, num_rows=6)

        removed_high_pe_ratio.to_csv("data/final_Selections.csv")
sf=SectorFilter('Equity Energy')
df= sf.get_sector_wise_ticker_list()
df.to_csv(r'data\energy_etfs.csv')
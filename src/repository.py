# get engine from config and make DataFrame by request to DataBase 

import pandas as pd
from config import engine
from sqlalchemy import text

def load_prices(ticker, date_from, date_to, engine):
     sql_query = text(
              """SELECT ticker, trade_date, close_price, volume
                FROM price_log 
                WHERE ticker = :ticker 
                    AND trade_date BETWEEN :from AND :to
                ORDER BY trade_date;"""
     )
     
     prices_df = (
               pd.read_sql_query(sql_query, 
               engine.connect(), 
               params={"ticker": ticker,
                   "from": pd.to_datetime(date_from),
                   "to": pd.to_datetime(date_to)},
               parse_dates={"trade_date": {"format": "%y/%m/%d"}})
     )

     return prices_df


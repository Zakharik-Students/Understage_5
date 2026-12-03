import pandas as pd
from repository import load_prices

def add_daily_change(ticker, date_from, date_to):

    price_df = load_prices(ticker, date_from, date_to)
    price_df["price_diff"] = price_df["close_price"].diff()

    return price_df


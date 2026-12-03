import argparse
from transform import add_daily_change

def main(argv=None):
    parser = argparse.ArgumentParser(prog="src")

    parser.add_argument("ticker")
    parser.add_argument("date_from")
    parser.add_argument("date_to")
    
    
    args = parser.parse_args(argv)

    df = add_daily_change(args.ticker, args.date_from, args.date_to)
    print(df)

    return 0


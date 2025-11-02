from pprint import pprint

import yfinance as yf


def main():
    # start_date = "01-01-2020"
    # end_date = "01-01-2025"

    futures_ticker = yf.Ticker("ES=F")  # ticker for futures
    response = futures_ticker.history(period="12")  # for a year the period argument in the function could hold a value of 1y

    pprint(response)


if __name__ == "__main__":
    main()

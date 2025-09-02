import yfinance as yf
import pandas as pd

def get_data(ticker: str, period: str = "1y") -> pd.DataFrame:
    """
    Fetches historical stock data from Yahoo Finance.

    Args:
        ticker (str): The stock symbol to fetch data for.
        period (str, optional): The period to fetch data for. Defaults to "1y".
                               Valid periods are "1d", "5d", "1mo", "3mo", "6mo", "1y", "2y", "5y", "10y", "ytd", "max".

    Returns:
        pd.DataFrame: A pandas DataFrame with the historical data.
    """
    stock = yf.Ticker(ticker)
    data = stock.history(period=period)
    return data

if __name__ == '__main__':
    # Example usage:
    ticker = "AAPL"
    data = get_data(ticker)
    print(f"Successfully fetched data for {ticker}. Shape: {data.shape}")
    print(data.head())

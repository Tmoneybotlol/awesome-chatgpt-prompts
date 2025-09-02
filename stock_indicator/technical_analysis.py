import pandas as pd

def calculate_sma(data: pd.DataFrame, window: int) -> pd.Series:
    """
    Calculates the Simple Moving Average (SMA).

    Args:
        data (pd.DataFrame): The input data. Must contain a "Close" column.
        window (int): The moving average window.

    Returns:
        pd.Series: A pandas Series with the SMA values.
    """
    return data["Close"].rolling(window=window).mean()

def calculate_rsi(data: pd.DataFrame, window: int = 14) -> pd.Series:
    """
    Calculates the Relative Strength Index (RSI).

    Args:
        data (pd.DataFrame): The input data. Must contain a "Close" column.
        window (int, optional): The RSI window. Defaults to 14.

    Returns:
        pd.Series: A pandas Series with the RSI values.
    """
    delta = data["Close"].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

def calculate_macd(data: pd.DataFrame, fast_period: int = 12, slow_period: int = 26, signal_period: int = 9) -> tuple[pd.Series, pd.Series, pd.Series]:
    """
    Calculates the Moving Average Convergence Divergence (MACD).

    Args:
        data (pd.DataFrame): The input data. Must contain a "Close" column.
        fast_period (int, optional): The fast EMA period. Defaults to 12.
        slow_period (int, optional): The slow EMA period. Defaults to 26.
        signal_period (int, optional): The signal line EMA period. Defaults to 9.

    Returns:
        tuple[pd.Series, pd.Series, pd.Series]: A tuple containing the MACD line, the signal line, and the histogram.
    """
    fast_ema = data["Close"].ewm(span=fast_period, adjust=False).mean()
    slow_ema = data["Close"].ewm(span=slow_period, adjust=False).mean()
    macd_line = fast_ema - slow_ema
    signal_line = macd_line.ewm(span=signal_period, adjust=False).mean()
    histogram = macd_line - signal_line
    return macd_line, signal_line, histogram

if __name__ == '__main__':
    # Example usage:
    # Create a dummy dataframe for testing
    data = pd.DataFrame({
        "Close": [10, 12, 15, 11, 13, 16, 18, 20, 19, 22, 25, 23, 21, 24, 27, 30, 28, 26, 29, 32]
    })

    # Calculate SMA
    sma_10 = calculate_sma(data, 10)
    print("SMA (10):")
    print(sma_10)

    # Calculate RSI
    rsi_14 = calculate_rsi(data)
    print("\nRSI (14):")
    print(rsi_14)

    # Calculate MACD
    macd_line, signal_line, histogram = calculate_macd(data)
    print("\nMACD:")
    print("MACD Line:", macd_line)
    print("Signal Line:", signal_line)
    print("Histogram:", histogram)

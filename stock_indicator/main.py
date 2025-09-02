import argparse
from data_fetcher import get_data
from technical_analysis import calculate_sma, calculate_rsi, calculate_macd

def main():
    """
    The main function of the stock indicator application.
    """
    parser = argparse.ArgumentParser(description="A simple stock indicator based on technical analysis.")
    parser.add_argument("ticker", type=str, help="The stock symbol to analyze (e.g., 'AAPL').")
    parser.add_argument("--period", type=str, default="1y", help="The period to fetch data for (e.g., '1y').")
    args = parser.parse_args()

    # Fetch data
    data = get_data(args.ticker, args.period)

    if data.empty:
        print(f"Could not fetch data for {args.ticker}. Please check the ticker symbol.")
        return

    # Calculate indicators
    data["sma_50"] = calculate_sma(data, 50)
    data["sma_200"] = calculate_sma(data, 200)
    data["rsi"] = calculate_rsi(data)
    data["macd_line"], data["signal_line"], _ = calculate_macd(data)

    # Get the latest values
    latest_data = data.iloc[-1]

    # Generate signals
    sma_signal = "BUY" if latest_data["sma_50"] > latest_data["sma_200"] else "SELL"
    rsi_signal = "BUY" if latest_data["rsi"] < 30 else ("SELL" if latest_data["rsi"] > 70 else "HOLD")
    macd_signal = "BUY" if latest_data["macd_line"] > latest_data["signal_line"] else "SELL"

    # Combine signals
    signals = [sma_signal, rsi_signal, macd_signal]
    buy_count = signals.count("BUY")
    sell_count = signals.count("SELL")

    if buy_count >= 2:
        final_signal = "BUY"
        reason = "Multiple indicators are bullish."
    elif sell_count >= 2:
        final_signal = "SELL"
        reason = "Multiple indicators are bearish."
    else:
        final_signal = "HOLD"
        reason = "The signals are mixed or unclear."

    # Print the result
    print(f"Stock: {args.ticker}")
    print(f"Period: {args.period}")
    print("-" * 20)
    print(f"SMA Signal: {sma_signal}")
    print(f"RSI Signal: {rsi_signal}")
    print(f"MACD Signal: {macd_signal}")
    print("-" * 20)
    print(f"Final Signal: {final_signal}")
    print(f"Reason: {reason}")

if __name__ == "__main__":
    main()

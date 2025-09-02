# Stock Indicator

A simple command-line tool to provide a buy, sell, or hold signal for a given stock or cryptocurrency based on technical analysis.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/f/awesome-chatgpt-prompts.git
    ```
2.  Navigate to the `stock_indicator` directory:
    ```bash
    cd awesome-chatgpt-prompts/stock_indicator
    ```
3.  Install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the stock indicator, use the following command:

```bash
python3 main.py <ticker> [--period <period>]
```

### Arguments

*   `ticker`: The stock symbol to analyze (e.g., "AAPL").
*   `--period`: The period to fetch data for (e.g., "1y"). Valid periods are "1d", "5d", "1mo", "3mo", "6mo", "1y", "2y", "5y", "10y", "ytd", "max". Defaults to "1y".

### Examples

```bash
python3 main.py AAPL
```

```bash
python3 main.py GOOG --period 2y
```

```bash
python3 main.py BTC-USD --period 6mo
```

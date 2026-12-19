# MACD Indicator Analysis

Python implementation and numerical analysis of the Moving Average Convergence Divergence (MACD) indicator on historical SPDR S&P 500 ETF (SPY) closing prices. The study compares crossover signals and a simplified trading simulation with a buy-and-hold baseline.

Developed as a university Numerical Methods coursework project in 2025.

## Features

- Exponential moving averages (EMA) calculated manually using the recursive smoothing formula.
- MACD and signal lines calculated with the standard 12, 26 and 9-period settings.
- Detection and visualization of bullish and bearish crossovers.
- Analysis of selected historical crossover examples.
- Historical account-value simulation and buy-and-hold comparison.

## Installation

The project was verified with Python 3.13.2. From the repository directory, create a virtual environment and install the dependencies.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

On macOS or Linux, use `.venv/bin/python` in the following commands.

## Run the analysis

```powershell
.\.venv\Scripts\python.exe src/main.py
```

The program reads [data/data.csv](data/data.csv), prints the results and saves seven charts in the generated `results/` directory, including the price series, MACD, detailed crossover examples and simulated account value.

## Numerical method

For a period length of N, the EMA is initialized with the first observed price. Subsequent values are calculated using the recursive formula

```text
alpha = 2 / (N + 1)
EMA[t] = alpha * price[t] + (1 - alpha) * EMA[t - 1]
MACD[t] = EMA12[t] - EMA26[t]
Signal[t] = EMA9(MACD)[t]
```

An upward crossover of the MACD line through the signal line generates a buy signal, while a downward crossover generates a sell signal.

## Dataset and experiment

The coursework uses 1,263 daily SPY prices from January 2, 2020 through December 31, 2024. The bundled CSV includes the original date, closing price, OHLC, volume and percentage-change columns. The implementation uses the date and closing price. The upstream data provider is unspecified in the original report.

The simulation starts with 1,000 whole ETF units, excludes the first 26 observations from trading signals and uses the available cash to buy whole units on a buy signal. Sell signals liquidate the holdings. The model uses observed closing prices and omits transaction costs, taxes and dividends.

![MACD indicator and crossover signals](docs/MACD.png)

## Historical results

| Metric | Value |
| --- | ---: |
| Initial account value | $324,870.00 |
| MACD simulation final value | $496,219.31 |
| Buy-and-hold final value | $586,080.00 |
| Profitable transactions | 28 |
| Losing transactions | 24 |

For this historical sample, the crossover simulation reached approximately 52.7% growth in account value, while buy-and-hold reached approximately 80.4%. The result illustrates MACD's delayed response to price changes in the studied period.

![Simulated account value](docs/wallet_history.png)

[Full coursework report (PDF, Polish)](docs/report.pdf) · [LaTeX source](docs/report.tex)

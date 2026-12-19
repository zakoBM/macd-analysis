from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"

def load_data():
    data = pd.read_csv(ROOT / 'data' / 'data.csv')
    dates = data.iloc[:, 0]
    dates = pd.to_datetime(dates, format="%m/%d/%Y")
    values = data.iloc[:, 1]
    return dates, values

def plot_instrument_values(dates, values):
    plt.figure(figsize=(20, 10))
    plt.plot(dates, values, linestyle='-')
    plt.xlabel('Date')
    plt.ylabel('Value')
    plt.title('ETF SPDR S&P 500 value')
    plt.grid()
    plt.savefig(RESULTS / "index_values.png")
    plt.close()

def calculate_EMA(values, periods):
    ema_values = []
    alpha = 2/(periods+1)
    ema_values.append(values[0])
    for i in range(1, len(values)):
        ema_values.append(alpha * values[i] + (1 - alpha) * ema_values[i - 1])
    return ema_values

def calculate_MACD(values):
    ema_12 = calculate_EMA(values, 12)
    ema_26 = calculate_EMA(values, 26)
    macd = []
    for i in range(0, len(ema_12)):
        macd.append(ema_12[i] - ema_26[i])
    signal = calculate_EMA(macd, 9)
    return macd, signal

def calculate_intersections(dates, macd, signal):
    intersections_buy = []
    intersections_sell = []
    sell_buy_pints = []
    sell_buy_pints.append("wait")
    above = 0
    if macd[0] > signal[0]:
        above = 1
    if macd[0] < signal[0]:
        above = 0

    for i in range(1, len(macd)):
        if macd[i] > signal[i] and above == 0:
            above = 1
            intersections_buy.append((dates[i], macd[i]))
            sell_buy_pints.append("buy")
        elif macd[i] < signal[i] and above == 1:
            above = 0
            intersections_sell.append((dates[i], macd[i]))
            sell_buy_pints.append("sell")
        else:
            sell_buy_pints.append("wait")
    return intersections_buy, intersections_sell, sell_buy_pints

def plot_MACD(dates, macd, signal, intersections_buy, intersections_sell):
    plt.figure(figsize=(20, 10))
    plt.plot(dates, macd, label='MACD Line', color='blue')
    plt.plot(dates, signal, label='Signal Line', color='red')
    x, y = zip(*intersections_sell)
    plt.scatter(x, y, label="Sell Signal", color="red", marker="v", s=60, edgecolors='black', linewidths=0.5, zorder=5)
    x, y = zip(*intersections_buy)
    plt.scatter(x, y, label="Buy Signal", color="green", marker="^", s=60, edgecolors='black', linewidths=0.5, zorder=5)
    plt.legend()
    plt.title('MACD Indicator for ETF SPDR S&P 500')
    plt.xlabel('Date')
    plt.ylabel('Value')
    plt.grid()
    plt.savefig(RESULTS / "MACD.png")
    plt.close()

def plot_MACD_fragment1(dates, values, macd, signal, intersections_buy, intersections_sell):
    index_buy = dates[dates == pd.to_datetime('2023-05-18')].index[0]
    print(f"Buy value: {values[index_buy]}")
    index_sell = dates[dates == pd.to_datetime('2023-07-27')].index[0]
    print(f"Sell value: {values[index_sell]}")


    plt.figure(figsize=(20, 10))
    plt.plot(dates, macd, label='MACD Line', color='blue')
    plt.plot(dates, signal, label='Signal Line', color='red')
    x, y = zip(*intersections_sell)
    plt.scatter(x, y, label="Sell Signal", color="red", marker="v", s=60, edgecolors='black', linewidths=0.5, zorder=5)
    plt.scatter(pd.to_datetime('2023-07-27'), macd[index_sell], color='red', s=80, label=f'Sell Point', edgecolors='black', linewidths=0.5, zorder=5)
    x, y = zip(*intersections_buy)
    plt.scatter(x, y, label="Buy Signal", color="green", marker="^", s=60, edgecolors='black', linewidths=0.5, zorder=5)
    plt.scatter(pd.to_datetime('2023-05-18'), macd[index_buy], color='green', s=80, label=f'Buy Point', edgecolors='black', linewidths=0.5, zorder=5)
    plt.xlim(pd.to_datetime('2023-05-15'), pd.to_datetime('2023-08-01'))
    plt.ylim(0, 10)
    plt.legend()
    plt.title('MACD Indicator for ETF SPDR S&P 500')
    plt.xlabel('Date')
    plt.ylabel('Value')
    plt.grid()
    plt.savefig(RESULTS / "MACD_fragment1.png")
    plt.close()

    plt.figure(figsize=(20, 10))
    plt.plot(dates, values, linestyle='-')
    plt.scatter(pd.to_datetime('2023-07-27'), values[index_sell], color='red', s=80, label=f'Sell Point', edgecolors='black', linewidths=0.5, zorder=5)
    plt.scatter(pd.to_datetime('2023-05-18'), values[index_buy], color='green', s=80, label=f'Buy Point', edgecolors='black', linewidths=0.5, zorder=5)
    plt.xlim(pd.to_datetime('2023-05-15'), pd.to_datetime('2023-08-01'))
    plt.ylim(350, 500)
    plt.legend()
    plt.xlabel('Date')
    plt.ylabel('Value')
    plt.title('ETF SPDR S&P 500 value')
    plt.grid()
    plt.savefig(RESULTS / "index_values_fragment1.png")
    plt.close()

def plot_MACD_fragment2(dates, values, macd, signal, intersections_buy, intersections_sell):
    index_buy1 = dates[dates == pd.to_datetime('2021-03-29')].index[0]
    print(f"Buy value: {values[index_buy1]}")
    index_sell1 = dates[dates == pd.to_datetime('2021-04-23')].index[0]
    print(f"Sell value: {values[index_sell1]}")

    index_buy2 = dates[dates == pd.to_datetime('2021-05-27')].index[0]
    print(f"Buy value: {values[index_buy2]}")
    index_sell2 = dates[dates == pd.to_datetime('2021-06-17')].index[0]
    print(f"Sell value: {values[index_sell2]}")

    plt.figure(figsize=(20, 10))
    plt.plot(dates, macd, label='MACD Line', color='blue')
    plt.plot(dates, signal, label='Signal Line', color='red')
    x, y = zip(*intersections_sell)
    plt.scatter(x, y, label="Sell Signal", color="red", marker="v", s=60, edgecolors='black', linewidths=0.5, zorder=5)
    plt.scatter(pd.to_datetime('2021-04-23'), macd[index_sell1], color='red', s=80, label=f'Sell Point', edgecolors='black', linewidths=0.5, zorder=5)
    plt.scatter(pd.to_datetime('2021-06-17'), macd[index_sell2], color='red', s=80, edgecolors='black', linewidths=0.5, zorder=5)
    x, y = zip(*intersections_buy)
    plt.scatter(x, y, label="Buy Signal", color="green", marker="^", s=60, edgecolors='black', linewidths=0.5, zorder=5)
    plt.scatter(pd.to_datetime('2021-03-29'), macd[index_buy1], color='green', s=80, label=f'Buy Point', edgecolors='black', linewidths=0.5, zorder=5)
    plt.scatter(pd.to_datetime('2021-05-27'), macd[index_buy2], color='green', s=80, edgecolors='black', linewidths=0.5, zorder=5)
    plt.xlim(pd.to_datetime('2021-03-15'), pd.to_datetime('2021-06-20'))
    plt.ylim(0, 10)
    plt.legend()
    plt.title('MACD Indicator for ETF SPDR S&P 500')
    plt.xlabel('Date')
    plt.ylabel('Value')
    plt.grid()
    plt.savefig(RESULTS / "MACD_fragment2.png")
    plt.close()

    plt.figure(figsize=(20, 10))
    plt.plot(dates, values, linestyle='-')
    plt.scatter(pd.to_datetime('2021-04-23'), values[index_sell1], color='red', s=80, label=f'Sell Point', edgecolors='black', linewidths=0.5, zorder=5)
    plt.scatter(pd.to_datetime('2021-03-29'), values[index_buy1], color='green', s=80, label=f'Buy Point', edgecolors='black', linewidths=0.5, zorder=5)
    plt.scatter(pd.to_datetime('2021-06-17'), values[index_sell2], color='red', s=80, edgecolors='black', linewidths=0.5, zorder=5)
    plt.scatter(pd.to_datetime('2021-05-27'), values[index_buy2], color='green', s=80, edgecolors='black', linewidths=0.5, zorder=5)
    plt.xlim(pd.to_datetime('2021-03-15'), pd.to_datetime('2021-06-20'))
    plt.ylim(350, 500)
    plt.legend()
    plt.xlabel('Date')
    plt.ylabel('Value')
    plt.title('ETF SPDR S&P 500 value')
    plt.grid()
    plt.savefig(RESULTS / "index_values_fragment2.png")
    plt.close()

def investment_simulation(STARTING_VOLUME, values, sell_buy_points):
    capital = 0
    volume = STARTING_VOLUME
    wallet_history = []
    transaction_succes = 0
    transaction_faliure = 0
    buy_transaction_value = volume * values[0]
    print(f"Starting account value: {buy_transaction_value}")

    for i in range(0, 26):
        wallet_history.append(capital + volume * values[i])

    for i in range(26,len(values)):
        if sell_buy_points[i] == "buy":
            volume = capital // values[i]
            capital = capital - volume * values[i]
            buy_transaction_value = capital + volume * values[i]
        elif sell_buy_points[i] == "sell":
            capital = capital + volume * values[i]
            volume = 0
            if buy_transaction_value < capital:
                transaction_succes = transaction_succes + 1
            else:
                transaction_faliure = transaction_faliure + 1
            buy_transaction_value = 0

        wallet_history.append(capital + volume * values[i])

    print(f"Profitable transactions: {transaction_succes}")
    print(f"Losing transactions: {transaction_faliure}")
    print(f"MACD final account value: {capital + volume * values[len(values) -1]}")
    return wallet_history

def plot_wallet_history(dates, wallet_history):
    plt.figure(figsize=(20, 10))
    plt.plot(dates, wallet_history, label='Wallet', color='blue')
    plt.title('Account value')
    plt.xlabel('Date')
    plt.ylabel('Value')
    plt.grid()
    plt.savefig(RESULTS / "wallet_history.png")
    plt.close()

def main():
    RESULTS.mkdir(exist_ok=True)
    STARTING_VOLUME = 1000

    dates, values = load_data()

    plot_instrument_values(dates, values)

    macd, signal = calculate_MACD(values)

    intersections_buy, intersections_sell, sell_buy_points = calculate_intersections(dates, macd, signal)
    plot_MACD(dates, macd, signal, intersections_buy, intersections_sell)
    plot_MACD_fragment1(dates, values, macd, signal, intersections_buy, intersections_sell)
    plot_MACD_fragment2(dates, values, macd, signal, intersections_buy, intersections_sell)

    hold_forget = STARTING_VOLUME * values[len(values) - 1]
    print(f"Buy-and-hold final account value: {hold_forget}")

    wallet_history = investment_simulation(STARTING_VOLUME, values, sell_buy_points)
    plot_wallet_history(dates, wallet_history)


if __name__ == "__main__":
    main()

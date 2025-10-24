import matplotlib.pyplot as plt

def plot_price_trend_signals(prices, trend, trades_df, title='Price & Trend'):
    plt.figure(figsize=(12,5))
    plt.plot(prices.index, prices.values, label='price')
    plt.plot(trend.index, trend.values, label='fourier_trend')
    if not trades_df.empty:
        for _, row in trades_df.iterrows():
            plt.scatter(row['entry_date'], row['entry_price'], marker='^' if row['side']=='long' else 'v')
            if 'exit_date' in row and row['exit_date'] is not None:
                plt.scatter(row['exit_date'], row['exit_price'], marker='s')
    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.show()

def plot_spectrum(freqs, power, title='FFT Spectrum'):
    plt.figure(figsize=(10,4))
    N = len(power)*2
    plt.plot(freqs[:max(1, N//2)], power[:max(1, N//2)])
    plt.title(title)
    plt.xlabel('Frequency (cycles per sample)')
    plt.ylabel('Power')
    plt.show()

def plot_equity_curve(equity_df, title='Equity Curve'):
    if equity_df.empty:
        return
    plt.figure(figsize=(12,4))
    plt.plot(equity_df.index, equity_df['equity'].values)
    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Equity')
    plt.show()

def plot_local_period(local_period, title='Local Dominant Period'):
    if local_period is None or local_period.empty:
        return
    plt.figure(figsize=(12,3))
    plt.plot(local_period.index, local_period.values)
    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Estimated Period (samples)')
    plt.show()

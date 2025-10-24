from data.synthetic_data import generate_synthetic_prices
from core.fourier_tools import fourier_smooth, detect_dominant_cycles, sliding_fft_dominant_period
from core.backtest_engine import simple_backtest
from utils.plotting import plot_price_trend_signals, plot_spectrum, plot_equity_curve, plot_local_period
from utils.io_utils import save_trades_and_summary

def run_synthetic(args):
    print('Running synthetic demo...')
    prices = generate_synthetic_prices(N=args.N, seed=args.seed)
    trend = fourier_smooth(prices, keep_ratio=args.keep_ratio)
    cycles, freqs, power = detect_dominant_cycles(prices, top_k=5)
    local_period = sliding_fft_dominant_period(prices, window=args.stft_window, step=args.stft_step)
    # ATR proxy
    returns = prices.pct_change().abs()
    atr = returns.rolling(args.atr_period).mean() * prices
    equity_df, trades_df, summary = simple_backtest(prices, trend, atr, keep_risk=args.risk_per_trade)
    print('Synthetic summary: ', summary)
    if not trades_df.empty:
        print(trades_df.head(10).to_string(index=False))
    plot_price_trend_signals(prices, trend, trades_df, title='Synthetic Price & Trend')
    plot_spectrum(freqs, power, title='Synthetic FFT Spectrum')
    plot_equity_curve(equity_df, title='Synthetic Equity Curve')
    plot_local_period(local_period, title='Synthetic Local Period')
    save_trades_and_summary(trades_df, summary, prefix='synthetic')

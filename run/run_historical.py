from data.historical_data import fetch_prices_yfinance
from core.fourier_tools import fourier_smooth, detect_dominant_cycles, sliding_fft_dominant_period
from core.indicators import compute_atr_from_ohlc
from core.backtest_engine import simple_backtest
from utils.plotting import plot_price_trend_signals, plot_spectrum, plot_equity_curve, plot_local_period
from utils.io_utils import save_trades_and_summary

def run_historical(args):
    print(f'Running historical backtest for {args.symbol}...')
    df = fetch_prices_yfinance(args.symbol, start=args.start, end=args.end)
    prices = df['Close']
    trend = fourier_smooth(prices, keep_ratio=args.keep_ratio)
    cycles, freqs, power = detect_dominant_cycles(prices, top_k=8)
    local_period = sliding_fft_dominant_period(prices, window=args.stft_window, step=args.stft_step)
    atr = compute_atr_from_ohlc(df, period=args.atr_period)
    equity_df, trades_df, summary = simple_backtest(prices, trend, atr, keep_risk=args.risk_per_trade)
    print('Historical summary: ', summary)
    if not trades_df.empty:
        print(trades_df.head(10).to_string(index=False))
    plot_price_trend_signals(prices, trend, trades_df, title=f'{args.symbol} Price & Trend')
    plot_spectrum(freqs, power, title=f'{args.symbol} FFT Spectrum')
    plot_equity_curve(equity_df, title=f'{args.symbol} Equity Curve')
    plot_local_period(local_period, title=f'{args.symbol} Local Period')
    save_trades_and_summary(trades_df, summary, prefix=f'historical_{args.symbol}')

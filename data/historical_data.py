try:
    import yfinance as yf
except Exception:
    yf = None

def fetch_prices_yfinance(symbol, start=None, end=None, period='5y', interval='1d'):
    if yf is None:
        raise RuntimeError('yfinance not installed. pip install yfinance')
    if start is not None and end is not None:
        df = yf.download(symbol, start=start, end=end, interval=interval, progress=False)
    else:
        df = yf.download(symbol, period=period, interval=interval, progress=False)
    if df.empty:
        raise RuntimeError(f'No data returned for {symbol}')
    df = df.dropna()
    df.columns = [c.title() for c in df.columns]
    return df

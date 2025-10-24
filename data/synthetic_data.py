import numpy as np
import pandas as pd

def generate_synthetic_prices(N=2000, seed=42):
    np.random.seed(seed)
    dt = 1/252
    dates = pd.date_range(end=pd.Timestamp.today(), periods=N, freq='B')
    mu = 0.08
    sigma = 0.25
    S0 = 100
    brownian = np.cumsum((mu - 0.5*sigma**2)*dt + sigma*np.sqrt(dt)*np.random.randn(N))
    gbm = S0 * np.exp(brownian)
    t = np.arange(N)
    cycle1 = 2.5 * np.sin(2 * np.pi * t / 60)
    cycle2 = 1.2 * np.sin(2 * np.pi * t / 200)
    jumps = np.zeros(N)
    for i in range(50, N, 400):
        jumps[i:i+3] += np.random.choice([5, -5]) * np.exp(-np.arange(3)/2)
    prices = gbm + cycle1 + cycle2 + jumps + 0.8 * np.random.randn(N)
    return pd.Series(prices, index=dates, name='Close')

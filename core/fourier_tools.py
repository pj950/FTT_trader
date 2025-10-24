import numpy as np
from scipy.fftpack import fft, ifft, fftfreq
from scipy.signal import find_peaks
import pandas as pd

def fourier_smooth(series, keep_ratio=0.05):
    x = series.values
    N = len(x)
    X = fft(x)
    cutoff = max(1, int(N * keep_ratio))
    Xf = np.zeros_like(X)
    Xf[:cutoff] = X[:cutoff]
    Xf[-cutoff:] = X[-cutoff:]
    smooth = np.real(ifft(Xf))
    return pd.Series(smooth, index=series.index)

def detect_dominant_cycles(series, top_k=3):
    x = series.values - np.mean(series.values)
    N = len(x)
    X = fft(x)
    freqs = fftfreq(N, d=1)[:N//2]
    power = (np.abs(X[:N//2])**2)
    height = np.mean(power) * 1.5
    peaks, _ = find_peaks(power, height=height)
    peak_info = sorted([(freqs[p], power[p]) for p in peaks], key=lambda z: -z[1])
    cycles = []
    for f, pwr in peak_info[:top_k]:
        if f == 0:
            continue
        period = 1.0 / abs(f)
        cycles.append((period, pwr))
    return cycles, freqs, power

def sliding_fft_dominant_period(series, window=256, step=8):
    vals = series.values
    N = len(vals)
    times = []
    periods = []
    if window >= N:
        return pd.Series([], dtype=float)
    for start in range(0, N-window+1, step):
        seg = vals[start:start+window]
        seg = seg - np.mean(seg)
        X = np.abs(fft(seg)[:window//2])
        freqs = fftfreq(window, d=1)[:window//2]
        if len(X) < 2:
            period = float('nan')
        else:
            peak_idx = np.argmax(X[1:]) + 1
            peak_freq = freqs[peak_idx]
            period = float('nan') if peak_freq == 0 else 1.0 / abs(peak_freq)
        times.append(series.index[start + window//2])
        periods.append(period)
    return pd.Series(periods, index=times)

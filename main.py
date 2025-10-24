import argparse
from run.run_synthetic import run_synthetic
from run.run_historical import run_historical

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='FTT_trader main')
    parser.add_argument('--mode', choices=['synthetic','historical','both'], default='synthetic')
    parser.add_argument('--symbol', default='AAPL')
    parser.add_argument('--start', default='2018-01-01')
    parser.add_argument('--end', default=None)
    parser.add_argument('--keep_ratio', type=float, default=0.03)
    parser.add_argument('--stft_window', type=int, default=256)
    parser.add_argument('--stft_step', type=int, default=8)
    parser.add_argument('--atr_period', type=int, default=14)
    parser.add_argument('--risk_per_trade', type=float, default=0.01)
    parser.add_argument('--N', type=int, default=2000)
    parser.add_argument('--seed', type=int, default=42)
    args = parser.parse_args()

    if args.mode == 'synthetic':
        run_synthetic(args)
    elif args.mode == 'historical':
        run_historical(args)
    else:
        run_synthetic(args)
        run_historical(args)

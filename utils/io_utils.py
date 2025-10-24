import os
import pandas as pd

OUTPUT_DIR = 'ftt_outputs'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def save_trades_and_summary(trades_df, summary, prefix='run'):
    trades_path = os.path.join(OUTPUT_DIR, f'{prefix}_trades.csv')
    summary_path = os.path.join(OUTPUT_DIR, f'{prefix}_summary.csv')
    if not trades_df.empty:
        trades_df.to_csv(trades_path, index=False)
    pd.DataFrame([summary]).to_csv(summary_path, index=False)
    print(f'Saved outputs to {OUTPUT_DIR} as {prefix}_trades.csv and {prefix}_summary.csv')

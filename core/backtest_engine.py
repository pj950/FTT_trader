import math
import pandas as pd

def simple_backtest(close_series, trend, atr_series, keep_risk=0.01):
    prices = close_series
    momentum = prices - trend.shift(3)
    atr = atr_series.fillna(method='bfill').replace(0, 1e-8)

    initial_equity = 100000.0
    equity = initial_equity
    position = 0
    entry_price = 0.0
    shares = 0
    trade_log = []
    equity_curve = []

    for i in range(5, len(prices)):
        date = prices.index[i]
        price = prices.iloc[i]
        tr = atr.iloc[i]
        mom = momentum.iloc[i]
        tr_prev = trend.iloc[i-1]
        tr_curr = trend.iloc[i]
        price_prev = prices.iloc[i-1]
        cross_up = (price_prev <= tr_prev) and (price > tr_curr)
        cross_down = (price_prev >= tr_prev) and (price < tr_curr)

        if position == 0:
            if cross_up and mom > 0:
                stop = price - 3*tr
                if stop <= 0:
                    stop = price*0.98
                risk_amount = equity * keep_risk
                per_share_risk = price - stop
                if per_share_risk <= 0:
                    per_share_risk = price * 0.01
                shares = math.floor(risk_amount / per_share_risk)
                if shares > 0:
                    position = 1
                    entry_price = price
                    stop_loss = stop
                    take_profit = price + 6*tr
                    trade_log.append({'entry_date': date, 'side':'long', 'entry_price':price, 'shares':shares, 'stop_loss':stop_loss, 'take_profit':take_profit})
        else:
            if position == 1:
                if price <= stop_loss or price >= take_profit or (cross_down and mom < 0):
                    pnl = (price - entry_price) * shares
                    equity += pnl
                    trade_log[-1].update({'exit_date': date, 'exit_price': price, 'pnl': pnl, 'exit_reason': 'tp/sl/opposite'})
                    position = 0
                    shares = 0
            elif position == -1:
                if price >= stop_loss or price <= take_profit or (cross_up and mom > 0):
                    pnl = (entry_price - price) * shares
                    equity += pnl
                    trade_log[-1].update({'exit_date': date, 'exit_price': price, 'pnl': pnl, 'exit_reason': 'tp/sl/opposite'})
                    position = 0
                    shares = 0

        equity_curve.append({'date': date, 'equity': equity, 'position': position, 'price': price})

    equity_df = pd.DataFrame(equity_curve).set_index('date')
    trades_df = pd.DataFrame(trade_log)

    total_trades = len(trades_df)
    win_trades = trades_df[trades_df['pnl'] > 0].shape[0] if total_trades>0 else 0
    loss_trades = trades_df[trades_df['pnl'] <= 0].shape[0] if total_trades>0 else 0
    net_profit = equity - initial_equity
    win_rate = win_trades / total_trades if total_trades>0 else float('nan')
    avg_win = trades_df[trades_df['pnl'] > 0]['pnl'].mean() if win_trades>0 else float('nan')
    avg_loss = trades_df[trades_df['pnl'] <= 0]['pnl'].mean() if loss_trades>0 else float('nan')

    summary = {
        'initial_equity': initial_equity,
        'final_equity': float(equity),
        'net_profit': float(net_profit),
        'total_trades': int(total_trades),
        'win_trades': int(win_trades),
        'loss_trades': int(loss_trades),
        'win_rate': float(win_rate) if not pd.isna(win_rate) else None,
        'avg_win': float(avg_win) if not (avg_win is None or pd.isna(avg_win)) else None,
        'avg_loss': float(avg_loss) if not (avg_loss is None or pd.isna(avg_loss)) else None,
    }

    return equity_df, trades_df, summary

import pandas as pd
import json
import os
from engine.regimes.logic import detect_regime
from engine.strategies.trend_following import trendfollowing
from engine.strategies.mean_reversion import MeanReversion
from engine.strategies.volatility_breakout import VolatilityBreakout
from engine.strategies.range_play import RangePlay

def run_backtest():
    
    with open('configs/engine.json', 'r') as f:
        config = json.load(f)

    
    print("ડેટા લોડ થઈ રહ્યો છે...")
    df = pd.read_csv(config['data_file'], index_col=0)
    
    
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    
    df.index = pd.to_datetime(df.index, errors='coerce')
    
    for col in ['Open', 'High', 'Low', 'Close']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    df = df.dropna()
    print(f"ડેટા તૈયાર છે. કુલ દિવસો: {len(df)}")

    
    strategies = {
        "STRAT_1": trendfollowing(config['strategies']['trend_following']),
        "STRAT_2": MeanReversion(config['strategies']['mean_reversion']),
        "STRAT_3": VolatilityBreakout(config['strategies']['volatility_breakout']),
        "STRAT_4": RangePlay(config['strategies']['range_play'])
    }

    trades = []
    current_position = 0 

    
    for i in range(50, len(df) - 1):
        hist_df = df.iloc[:i+1].copy()
        regime = detect_regime(hist_df, config['regime_classifier'])
        
        
        strat_map = {"TRENDING": "STRAT_1", "LOW_VOL": "STRAT_2", "VOLATILE": "STRAT_3", "RANGING": "STRAT_4"}
        strat_id = strat_map.get(regime, "STRAT_4")
        
        
        processed_df = strategies[strat_id].generate_signals(hist_df)
        
        if 'signal' not in processed_df.columns:
            continue
            
        signal = processed_df['signal'].iloc[-1]
        next_day = df.iloc[i+1]

        
        if signal == 1 and current_position == 0:
            trades.append({
                'entry_dt': df.index[i+1],
                'entry_price': float(next_day['Open']),
                'side': 'BUY',
                'regime': regime,
                'strategy': strat_id
            })
            current_position = 1
        elif signal == -1 and current_position == 1:
            trades[-1].update({
                'exit_dt': df.index[i+1],
                'exit_price': float(next_day['Open']),
                'pnl': float(next_day['Open']) - trades[-1]['entry_price']
            })
            current_position = 0

    
    if trades:
        output_path = 'outputs/orders.xlsx'
        os.makedirs('outputs', exist_ok=True)
        pd.DataFrame(trades).to_excel(output_path, index=False)
        print(f"file is success: {output_path}")
    else:
        print("Trade not found.")

if __name__ == "__main__":
    run_backtest()
import pandas as pd
from strategy_base import StrategyBase

class RangePlay(StrategyBase):
    def generate_signals(self, df: pd.DataFrame):
        params = self.config['params']
        lookback = params['lookback']
        
        df['range_low'] = df['Low'].rolling(window=lookback).min()
        df['range_high'] = df['High'].rolling(window=lookback).max()
        
        df['signal'] = 0
        
        df.loc[df['Close'] <= df['range_low'], 'signal'] = 1
        
        df.loc[df['Close'] >= df['range_high'], 'signal'] = -1
        return df
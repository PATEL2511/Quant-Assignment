import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from strategy_base import StrategyBase



import pandas as pd
import pandas_ta as ta
from strategy_base import StrategyBase

class VolatilityBreakout(StrategyBase):
    def generate_signals(self, df: pd.DataFrame):
        params = self.config['params']
        df['atr'] = ta.atr(df['High'], df['Low'], df['Close'], length=params['atr_window'])

        df['signal'] = 0
        if len(df) > 1:
            breakout_level = df['High'].shift(1) + (df['atr'].shift(1) * params['multiplier'])
            df.loc[df['Close'] > breakout_level, 'signal'] = 1
        return df
        
        

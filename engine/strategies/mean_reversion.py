import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from strategy_base import StrategyBase


import pandas as pd
from strategy_base import StrategyBase
import pandas_ta as ta

class MeanReversion(StrategyBase):
    def generate_signals(self, df: pd.DataFrame):
        params = self.config['params']

        df['rsi'] = ta.rsi(df['Close'], length = params['rsi_window'])

        df['signal'] = 0

        df.loc[df['rsi'] < params['rsi_buy'],'signal'] =  1     
        df.loc[df['rsi'] > params['rsi_sell'],'signal'] = -1
        return df
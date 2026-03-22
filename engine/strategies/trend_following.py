import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))





import pandas as pd
from strategy_base import StrategyBase

 
class trendfollowing(StrategyBase):
    def generate_signals(self,df:pd.DataFrame):
        params = self.config['params']
        df['fast_ma'] = df['Close'].rolling(window=params['fast_ma']).mean()
        df['slow_ma'] = df['Close'].rolling(window=params['slow_ma']).mean()
    
   
        df['signal'] = 0
        df.loc[df['fast_ma'] > df['slow_ma'], 'signal'] = 1  
        df.loc[df['fast_ma'] < df['slow_ma'], 'signal'] = -1 
    
        return df
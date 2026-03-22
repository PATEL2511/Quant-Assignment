import pandas as pd
import pandas_ta as ta

def detect_regime(df, config):
    
    df['atr'] = ta.atr(df['High'], df['Low'], df['Close'], length=config['atr_window'])
    
    
    df['ma'] = df['Close'].rolling(window=config['trend_ma']).mean()
    
    current_close = df['Close'].iloc[-1]
    current_ma = df['ma'].iloc[-1]
    current_atr = df['atr'].iloc[-1]
    
    if current_close > current_ma:
        return "TRENDING"
    elif current_atr > df['atr'].rolling(window=20).mean().iloc[-1]:
        return "VOLATILE"
    elif current_atr < df['atr'].rolling(window=20).mean().iloc[-1] * 0.8:
        return "LOW_VOL"
    else:
        return "RANGING"
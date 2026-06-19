import numpy as np
import pandas as pd

def williams_r(df: pd.DataFrame, period: int) -> pd.Series:
    high=df.high.rolling(period).max(); low=df.low.rolling(period).min()
    return -100*(high-df.close)/(high-low).replace(0,np.nan)

def dmi_adx(df: pd.DataFrame, period: int, smoothing: int):
    up=df.high.diff(); down=-df.low.diff()
    plus=pd.Series(np.where((up>down)&(up>0),up,0.),index=df.index)
    minus=pd.Series(np.where((down>up)&(down>0),down,0.),index=df.index)
    tr=pd.concat([df.high-df.low,(df.high-df.close.shift()).abs(),(df.low-df.close.shift()).abs()],axis=1).max(axis=1)
    atr=tr.ewm(alpha=1/period,adjust=False).mean()
    pdi=100*plus.ewm(alpha=1/period,adjust=False).mean()/atr
    mdi=100*minus.ewm(alpha=1/period,adjust=False).mean()/atr
    dx=100*(pdi-mdi).abs()/(pdi+mdi).replace(0,np.nan)
    return pdi,mdi,dx.ewm(alpha=1/smoothing,adjust=False).mean()


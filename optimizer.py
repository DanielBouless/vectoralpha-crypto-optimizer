from itertools import product
import numpy as np
import pandas as pd
from backtester import backtest
from strategy import signals

def score_metrics(m, min_trades=8):
    pf=min(m["profit_factor"],3)/3*35; draw=max(0,1-abs(m["max_drawdown"])/40)*25
    win=min(m["win_rate"],75)/75*15; consistency=max(0,min(1,(m["sharpe"]+1)/3))*15
    activity=min(1,m["trades"]/max(min_trades,1))*10
    return round(pf+draw+win+consistency+activity,2)

def optimize(df, cfg, mode="long_short", quick=True):
    wr=cfg.williams_periods; dmi=cfg.dmi_periods; sm=cfg.adx_smoothing; th=cfg.adx_thresholds
    if quick: wr=wr[::2]; dmi=dmi[::2]; sm=sm[::2]
    rows=[]
    for w,d,s,a in product(wr,dmi,sm,th):
        m=backtest(df,signals(df,w,d,s,a,mode),cfg); m["score"]=score_metrics(m,cfg.min_trades)
        rows.append({"wr":w,"dmi":d,"smooth":s,"adx":a,**{k:v for k,v in m.items() if k not in {"equity","trade_returns"}}})
    return pd.DataFrame(rows).sort_values("score",ascending=False).reset_index(drop=True)


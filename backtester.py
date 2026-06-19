import numpy as np
import pandas as pd

def backtest(df, sig, config):
    position=0; entry=peak=0.; trades=[]; equity=[config.initial_capital]; dates=[df.index[0]]
    for i in range(1,len(df)):
        price=float(df.close.iloc[i]); s=int(sig.signal.iloc[i-1]); ret=0.
        if position:
            raw=(price/entry-1)*position; peak=max(peak,raw)
            risk=(config.stop_loss and raw<=-config.stop_loss) or (config.take_profit and raw>=config.take_profit) or (config.trailing_stop and peak-raw>=config.trailing_stop)
            if s==-position or risk:
                ret=raw-2*config.fee_rate; trades.append(ret); position=0
        if position==0 and s and (config.max_trades is None or len(trades)<config.max_trades): position=s; entry=price; peak=0.
        step=(df.close.iloc[i]/df.close.iloc[i-1]-1)*position*config.position_size
        equity.append(equity[-1]*(1+step)); dates.append(df.index[i])
    eq=pd.Series(equity,index=dates); returns=eq.pct_change().dropna(); t=np.array(trades)
    dd=(eq/eq.cummax()-1).min()*100; wins=t[t>0]; losses=t[t<0]
    pf=float(wins.sum()/abs(losses.sum())) if len(losses) else (5.0 if len(wins) else 0.)
    return {"total_return":(eq.iloc[-1]/eq.iloc[0]-1)*100,"win_rate":float((t>0).mean()*100) if len(t) else 0.,"profit_factor":min(pf,9.99),"max_drawdown":dd,"sharpe":float(np.sqrt(365)*returns.mean()/returns.std()) if returns.std() else 0.,"trades":len(t),"avg_trade":float(t.mean()*100) if len(t) else 0.,"equity":eq,"trade_returns":t}


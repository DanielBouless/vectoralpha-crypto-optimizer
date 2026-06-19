import pandas as pd
from indicators import williams_r, dmi_adx

def signals(df, wr_period, dmi_period, smoothing, threshold, mode="long_short"):
    wr=williams_r(df,wr_period); pdi,mdi,adx=dmi_adx(df,dmi_period,smoothing)
    bull=(wr.shift(1)<-80)&(wr>=-80)&(pdi>mdi)&(adx>=threshold)
    bear=(wr.shift(1)>-20)&(wr<=-20)&(mdi>pdi)&(adx>=threshold)
    sig=pd.Series(0,index=df.index,dtype=int)
    if mode!="short_only": sig[bull]=1
    if mode!="long_only": sig[bear]=-1
    return pd.DataFrame({"williams_r":wr,"plus_di":pdi,"minus_di":mdi,"adx":adx,"signal":sig})


"""Pluggable OHLCV sources. Public endpoints require no API keys."""
from abc import ABC, abstractmethod
from datetime import datetime, timezone
import hashlib
import numpy as np
import pandas as pd
import requests
from config import TIMEFRAME_SECONDS

class DataSource(ABC):
    @abstractmethod
    def fetch(self, pair: str, timeframe: str, limit: int = 600) -> pd.DataFrame: ...

def _frame(rows) -> pd.DataFrame:
    df = pd.DataFrame(rows, columns=["timestamp","open","high","low","close","volume"])
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="s", utc=True)
    for c in ["open","high","low","close","volume"]: df[c] = pd.to_numeric(df[c])
    return df.sort_values("timestamp").set_index("timestamp")

class DemoSource(DataSource):
    def fetch(self, pair, timeframe, limit=600):
        seed = int(hashlib.sha256(f"{pair}{timeframe}".encode()).hexdigest()[:8], 16)
        rng = np.random.default_rng(seed); n = limit; base = 100 + seed % 400
        cycle = np.sin(np.arange(n)/24) * .004
        rets = rng.normal(.00035, .012, n) + cycle
        close = base * np.exp(np.cumsum(rets)); op = np.r_[close[0], close[:-1]]
        spread = rng.uniform(.002,.018,n); high=np.maximum(op,close)*(1+spread); low=np.minimum(op,close)*(1-spread)
        ts = pd.date_range(end=datetime.now(timezone.utc), periods=n, freq=f"{TIMEFRAME_SECONDS[timeframe]}s")
        return pd.DataFrame({"open":op,"high":high,"low":low,"close":close,"volume":rng.lognormal(9,1,n)},index=ts)

class CoinbaseSource(DataSource):
    def fetch(self, pair, timeframe, limit=300):
        product = pair.replace("/", "-"); granularity=TIMEFRAME_SECONDS[timeframe]
        if granularity not in {60,300,900,3600,21600,86400}: raise ValueError("Coinbase supports 15m, 1h, and 1d in this app")
        url=f"https://api.exchange.coinbase.com/products/{product}/candles"
        r=requests.get(url,params={"granularity":granularity},headers={"User-Agent":"VectorAlpha/1.0"},timeout=20); r.raise_for_status()
        return _frame([[x[0],x[3],x[2],x[1],x[4],x[5]] for x in r.json()[:limit]])

class BinanceSource(DataSource):
    intervals={"15m":"15m","30m":"30m","1h":"1h","4h":"4h","1d":"1d"}
    def fetch(self,pair,timeframe,limit=600):
        symbol=pair.replace("/USD","USDT").replace("/","")
        r=requests.get("https://api.binance.com/api/v3/klines",params={"symbol":symbol,"interval":self.intervals[timeframe],"limit":min(limit,1000)},timeout=20);r.raise_for_status()
        return _frame([[x[0]/1000,x[1],x[2],x[3],x[4],x[5]] for x in r.json()])

def get_source(name: str) -> DataSource:
    return {"demo":DemoSource,"coinbase":CoinbaseSource,"binance":BinanceSource}.get(name.lower(),DemoSource)()


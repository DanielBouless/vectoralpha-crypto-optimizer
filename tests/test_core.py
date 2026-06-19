from config import OptimizerConfig
from data_fetcher import DemoSource
from indicators import williams_r,dmi_adx
from optimizer import optimize

def test_indicators_and_optimizer():
    df=DemoSource().fetch("BTC/USD","1h",180);assert williams_r(df,14).notna().sum()>100
    p,m,a=dmi_adx(df,14,14);assert len(p)==len(m)==len(a)==len(df)
    cfg=OptimizerConfig(williams_periods=[10,14],dmi_periods=[10],adx_smoothing=[10],adx_thresholds=[20])
    out=optimize(df,cfg,quick=False);assert len(out)==2 and out.score.between(0,100).all()

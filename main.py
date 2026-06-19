"""VectorAlpha API and CLI. Run: python main.py --cli OR uvicorn main:app --reload"""
import argparse
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from config import OptimizerConfig, DEFAULT_PAIRS
from data_fetcher import get_source
from optimizer import optimize

app=FastAPI(title="VectorAlpha Crypto Optimizer",version="1.0")
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173"],allow_methods=["*"],allow_headers=["*"])

class Request(BaseModel):
    pairs:list[str]=Field(default_factory=lambda:DEFAULT_PAIRS.copy());timeframes:list[str]=["1h"];source:str="demo";mode:str="long_short";quick:bool=True

@app.get("/api/health")
def health(): return {"status":"ready"}

@app.post("/api/optimize")
def run(req:Request):
    cfg=OptimizerConfig(); results=[]; source=get_source(req.source)
    for pair in req.pairs:
        for tf in req.timeframes:
            df=source.fetch(pair,tf); best=optimize(df,cfg,req.mode,req.quick).iloc[0]
            results.append({"pair":pair,"tf":tf,"wr":int(best.wr),"dmi":int(best.dmi),"smooth":int(best.smooth),"adx":int(best.adx),"ret":round(float(best.total_return),2),"win":round(float(best.win_rate),1),"pf":round(float(best.profit_factor),2),"dd":round(float(best.max_drawdown),1),"trades":int(best.trades),"score":round(float(best.score),1)})
    return {"results":results,"source":req.source,"mode":req.mode}

def cli():
    r=run(Request());Path("outputs").mkdir(exist_ok=True);import pandas as pd
    pd.DataFrame(r["results"]).to_csv("outputs/best_settings.csv",index=False);print(pd.DataFrame(r["results"]).to_string(index=False));print("\nSaved outputs/best_settings.csv")

if __name__=="__main__": cli()


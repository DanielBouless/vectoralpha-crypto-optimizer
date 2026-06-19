import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def equity_curve(equity, path="equity_curve.png"):
    fig,ax=plt.subplots(figsize=(11,4)); ax.plot(equity.index,equity.values,color="#3478f6");ax.set_title("Strategy equity curve");ax.grid(alpha=.2);fig.tight_layout();fig.savefig(path,dpi=160);plt.close(fig)

def signal_chart(df, sig, path="signals.png"):
    fig,ax=plt.subplots(figsize=(11,5));ax.plot(df.index,df.close,color="#75809a")
    ax.scatter(df.index[sig.signal==1],df.close[sig.signal==1],marker="^",color="#24b47e");ax.scatter(df.index[sig.signal==-1],df.close[sig.signal==-1],marker="v",color="#e45764");fig.tight_layout();fig.savefig(path,dpi=160);plt.close(fig)

def heatmap(results,path="heatmap.png"):
    p=results.pivot_table(index="dmi",columns="wr",values="score",aggfunc="max");fig,ax=plt.subplots();im=ax.imshow(p,aspect="auto",cmap="Blues");ax.set_xlabel("Williams %R period");ax.set_ylabel("DMI period");fig.colorbar(im);fig.tight_layout();fig.savefig(path,dpi=160);plt.close(fig)


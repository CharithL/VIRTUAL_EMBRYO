"""Derived charts only, after locked evaluation."""
import csv
import json
import sys
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from forecast import MODELS,hours

palette = ["#777C84","#1761A0","#D05230"]
mpl.rcParams.update({"font.family":"DejaVu Sans","axes.spines.right":False,
                      "axes.spines.top":False,"axes.edgecolor":"#CACFD4","font.size":9})


def main(folder, target):
    early = {r["id"]:r["values"] for r in json.loads((folder/"early.json").read_text())["rows"]}
    with (target/"observations.csv").open() as f:
        records = list(csv.DictReader(f))
    for kind,metric in [("daily","length"),("fast","tips"),("daily","tips")]:
        rows = {}
        for r in records:
            if r["kind"]==kind and r["metric"]==metric:
                rows.setdefault(r["id"],[]).append(r)
        if not rows:
            continue
        nr = (len(rows)+4)//5
        fig,axs = plt.subplots(nr,5,figsize=(15,nr*2.1+1.6),squeeze=False)
        fig.subplots_adjust(top=1-1.22/(nr*2.1+1.6),bottom=.52/(nr*2.1+1.6),
                            left=.055,right=.98,wspace=.49,hspace=.83)
        title = ("Daily axon length (µm)" if metric=="length" else
                 ("Daily terminal counts" if kind=="daily" else "Fast series terminal counts"))
        fig.text(.05,.975,title+"   /   Xenopus RGC arbors",fontsize=17,weight="bold",va="top")
        fig.text(.05,1-.56/(nr*2.1+1.6),
                 "Hours from first image. Shading marks the forecast period. Vertical scale varies by arbor.")
        for ax in axs.flat:
            ax.axis("off")
        for ax,(key,obs) in zip(axs.flat,rows.items()):
            ax.axis("on")
            a,b = hours(kind)
            y = [v[metric] for v in early[key]]
            ax.axvspan(a[-1],b[-1],color="#F2F5F8")
            ax.plot(a+b,y+[float(t["observed"]) for t in obs],"-o",color="#102532",
                    lw=1.85,ms=3.4,label="Observed")
            for m,c in zip(MODELS,palette):
                ax.plot([a[-1]]+b,[y[-1]]+[float(t[m]) for t in obs],
                        "--o",color=c,lw=1.35,ms=3,label={"M0":"Hold last","M1":"Line","M2":"Slowing"}[m])
            ax.set_title(key+"   "+obs[0]["group"],loc="left",fontsize=10)
            ax.set_xticks(a+b if kind=="daily" else [0,1,2,3,4])
            ax.grid(axis="y",alpha=.2)
            ax.tick_params(labelsize=8)
        fig.legend(*axs[0,0].get_legend_handles_labels(),loc="upper left",ncol=4,frameon=False,
                   bbox_to_anchor=(.045,1-.65/(nr*2.1+1.6)))
        fig.savefig(target/(kind+"_"+metric+".png"),dpi=135)
        plt.close(fig)


if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))

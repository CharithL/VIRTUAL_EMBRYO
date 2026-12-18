"""Optional summary figure for the report. Run after diagnostics.py with Matplotlib 3.8+."""
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np

ROOT = Path(__file__).resolve().parent / 'results'
ink, teal, ochre, gray, line = '#132f43','#007a73','#bc5a26','#475d6c','#d9e5e6'
def read(name):
    with (ROOT/name).open() as f:
        return list(csv.DictReader(f))

def main():
    rows=read('radii.csv')
    pairs=read('pairs.csv')
    diagnostic=json.loads((ROOT/'diagnostics.json').read_text())
    plt.rcParams.update({'font.size':10,'text.color':ink, 'axes.labelcolor':gray,
                         'xtick.color':gray,'ytick.color':gray, 'font.family':'DejaVu Sans'})
    fig,axes=plt.subplots(1,3,figsize=(13.8,5.15),facecolor='white')
    fig.subplots_adjust(left=.064,right=.978,bottom=.265,top=.685,wspace=.345)
    fig.text(.033,.917,'CHARITH    /    VIRTUAL BRAIN ORGANOID     +     12 PAIRED SIMULATIONS',color=teal,weight='bold',size=10)
    fig.text(.033,.827,'Growth, wiring and electrical activity',weight='bold',size=21)
    titles=['A   Radius (µm)','B   Connections that differ','C   Spike count variability']
    for a,t in zip(axes,titles):
        a.set_title(t,loc='left',fontsize=12,pad=13,weight='bold')
        a.spines[['top','left','right']].set_visible(False)
        a.spines['bottom'].set_color(line)
        a.tick_params(length=0,pad=6)
        a.grid(axis='y',color=line,lw=.7)
        a.set_axisbelow(True)
    a,b,c=axes
    test=[r for r in rows if r['split']=='test']
    x=[int(r['day']) for r in test]
    a.plot(x,[float(r['observed_um']) for r in test],color=ink,marker='o',ms=5,lw=2,label='Observed')
    a.plot(x,[float(r['simulated_um']) for r in test],color=teal,marker='o',ms=4,lw=2,label='Model')
    a.plot(x,diagnostic['linear_radius']['predictions_um'],color=ochre,ls='--',lw=1.9,label='Linear*')
    a.set(ylim=(950,1470),yticks=[1000,1100,1200,1300,1400],xticks=[28,31,35,38,42],xlabel='Held-out culture day')
    days=[28,42,84]
    for m,color,label,offset in [('shifted',teal,'vs shifted timing',-.13),('geometry',ochre,'vs distance',.13)]:
        vals=np.array([[float(r['jaccard_distance']) for r in pairs if r['control']==m and int(r['day'])==d] for d in days])
        pos=np.arange(3)+offset
        y=np.median(vals,axis=1)
        b.errorbar(pos,y,yerr=[y-vals.min(1),vals.max(1)-y],color=color,marker='o',ms=6,
                   capsize=4,lw=1.7,ls='none',label=label)
    b.set(xlim=(-.46,2.46),xticks=range(3),xticklabels=days,ylim=(-.024,.45),
          yticks=np.arange(5)/10,xlabel='Culture day')
    b.yaxis.set_major_formatter(PercentFormatter(1,0))
    qs=diagnostic['per_quadrant']
    for key,color,label,offset in [('recorded_median',ink,'Recorded',-.16),('median',teal,'Count-matched model*',.16)]:
        c.bar(np.arange(4)+offset,[q['population_cv'][key] for q in qs.values()],.30,color=color,label=label)
    c.set(xticks=range(4),xticklabels=list(qs),ylim=(0,1.85),yticks=np.arange(4)*.5,
          xlabel='Recording quadrant')
    for ax in axes:
        ax.legend(loc='upper center',bbox_to_anchor=(.5,-.245),ncol=len(ax.get_legend_handles_labels()[0]),
                  fontsize=9,frameon=False,handlelength=1.5,handletextpad=.5,columnspacing=1.3)
    fig.text(.033,.039,'* Exploratory analysis.   B shows median and range of directed-edge Jaccard distances.   C shows the coefficient of variation in 50 ms bins.',size=9.3,color=gray)
    fig.savefig(ROOT/'comparison.png',dpi=130)
    plt.close(fig)

if __name__=='__main__':
    main()

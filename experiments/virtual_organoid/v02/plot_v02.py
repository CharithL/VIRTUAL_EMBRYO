"""Optional report figures. Requires Matplotlib 3.8 or later."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

OUT=Path(__file__).resolve().parent/'results'
ink,teal,orange,muted,light,blue='#193447','#007c72','#bc5028','#506477','#dce7ec','#366aa1'
plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':muted,
                     'xtick.color':muted,'ytick.color':muted,'font.family':'DejaVu Sans'})

def read(name):
    with (OUT/name).open() as stream:
        return list(csv.DictReader(stream))

def design(title,sub,n):
    fig,axes=plt.subplots(1,n,figsize=(13.2,5.1),facecolor='white')
    fig.subplots_adjust(left=.064,right=.975,bottom=.25,top=.68,wspace=.36)
    fig.text(.037,.915,'CHARITH    /    VIRTUAL BRAIN ORGANOID     •     0.2',fontsize=10,weight='bold',color=teal)
    fig.text(.037,.818,title,fontsize=20,weight='bold')
    for ax,t in zip(axes,sub):
        ax.set_title(t,loc='left',fontsize=12,weight='bold',pad=12)
        ax.spines[['top','right','left']].set_visible(False)
        ax.spines['bottom'].set_color(light)
        ax.grid(axis='y',color=light)
        ax.tick_params(length=0,pad=6)
        ax.set_axisbelow(True)
    return fig,axes

def predictions():
    scores=read('four_future_mae.csv')
    extra=read('control_errors.csv')[0]
    fig,(a,b)=design('How far can early size measurements predict growth?',
            ['A   Error by forecast day (µm)','B   Mean error across four dates (µm)'],2)
    a.set_position([.07,.25,.34,.43])
    b.set_position([.61,.25,.34,.43])
    for k,name,color in [('linear','Local line',muted),('forest','Forest',blue),('boost','Boosting',teal)]:
        a.plot([19,22,25,30],[float(r[k]) for r in scores[:4]],lw=2.4,marker='o',
               label=name,color=color)
    a.set(ylim=(0,320),xticks=[19,22,25,30],xlabel='Culture day')
    a.legend(loc='upper left',frameon=False,fontsize=9)
    labs=['Median change*','Gradient boosting','Random forest','Line from day 12*','Age median*','Local line','Last size']
    values=[float(extra.get(k) or scores[-1][k]) for k in (
        'median_growth','boost','forest','post_embedding_line','median_age','linear','constant')]
    b.barh(range(7),values,color=[orange,teal,blue]+['#9bafb9']*4,height=.65)
    b.grid(False)
    b.set(yticks=range(7),yticklabels=labs,xlim=(0,245),xticks=[])
    b.invert_yaxis()
    b.spines['bottom'].set_visible(False)
    for j,x in enumerate(values):
        b.text(x+4,j,f'{x:.1f}',va='center',color=ink,weight='bold')
    fig.text(.037,.086,'64 organoids · 4 held-out clone groups · Six observations through day 16 · Lower mean absolute radius error is better.',color=muted)
    fig.text(.037,.038,'* Added after the first analysis. Median change adds typical growth in other clones to each organoid’s day-16 size.',color=muted)
    fig.savefig(OUT/'forecast.png',dpi=130)
    plt.close(fig)

def development():
    records=read('development.csv')
    fig,axes=design('Anatomy and activity through day 105',
         ['A   Tissue radius (µm)','B   Directed contacts','C   Spikes per second per unit'],3)
    for ax in axes:
        ax.axvspan(42,105,color='#e8f3f3',alpha=.66)
        ax.axvline(42,color='#889ba7',lw=1,ls=':')
        ax.set(xlabel='Culture day',xlim=(0,105),xticks=[0,21,42,63,84,105])
        ax.yaxis.set_major_formatter(StrMethodFormatter('{x:,.1f}' if ax==axes[2] else '{x:,.0f}'))
    for m,color,ls,label in [('joint',teal,'-','Continued growth'),('frozen',orange,'--','Tissue fixed after day 42')]:
        group=[r for r in records if r['mode']==m]
        for ax,key in zip(axes,['radius_um','contacts','proxy_hz']):
            x=np.arange(106)
            v=np.array([float(r[key]) for r in group]).reshape(12,106)
            start=0 if key!='proxy_hz' else 14
            if key=='proxy_hz':
                v=np.stack([np.mean(v[:,max(14,i-6):i+1],axis=1) if i>=14 else np.zeros(12) for i in x],axis=1)
            lo,med,hi=np.percentile(v,[25,50,75],axis=0)
            ax.fill_between(x[start:],lo[start:],hi[start:],color=color,alpha=.13,lw=0)
            ax.plot(x[start:],med[start:],color=color,ls=ls,lw=2.1,label=label)
    for ax in axes:
        ax.set_ylim(bottom=0)
    axes[0].scatter([50,100],[1317.5,1415],marker='D',s=39,c=ink,label='Dorsal study',zorder=4)
    handles,labels=axes[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc='lower center',bbox_to_anchor=(.5,.062),ncol=3,frameon=False)
    fig.text(.037,.032,'Median and middle 50% of 12 simulations. Panel C averages up to seven daily one-second samples per run. The diamonds represent a different cohort.',color=muted,fontsize=9)
    fig.savefig(OUT/'development.png',dpi=130)
    plt.close(fig)

if __name__=='__main__':
    predictions()
    development()

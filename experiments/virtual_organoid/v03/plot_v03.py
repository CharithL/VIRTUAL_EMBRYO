"""Optional summary figure. Requires matplotlib>=3.8."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

root=Path(__file__).resolve().parent/'results'
s=json.loads((root/'summary.json').read_text())
e=json.loads((root/'exploratory.json').read_text())
ink,teal,orange,blue,muted,rule='#17334a','#00796f','#b65322','#456786','#51677a','#dde6eb'
plt.rcParams.update({'font.size':10,'text.color':ink,'xtick.color':muted,'ytick.color':muted,
                     'font.family':'DejaVu Sans','axes.titlecolor':ink})
fig=plt.figure(figsize=(12,7.9),facecolor='#ffffff')
fig.text(.043,.941,'CHARITH     /     VIRTUAL BRAIN ORGANOID     •     0.3',fontsize=10,color=teal,weight='bold')
fig.text(.043,.879,'When did extra measurements improve prediction?',fontsize=19,weight='bold')
fig.text(.043,.833,'Each panel uses a different dataset. Lower values indicate smaller errors in panels A–C.',color=muted)

def panel(left,top,title,desc,labels,vals,colors,digits=1):
    fig.text(left,top,title,weight='bold',fontsize=12)
    fig.text(left,top-.032,desc,fontsize=9,color=muted)
    ax=fig.add_axes([left,top-.295,.415,.235])
    peak=max(vals)
    for j,(k,v,c) in enumerate(zip(labels,vals,colors)):
        ax.text(-.035*peak,j,k,ha='right',va='center',fontsize=9.7)
        ax.barh(j,v,.57,color=c)
        ax.text(v+.025*peak,j,f'{v:.{digits}f}',va='center',fontsize=9.6,weight='bold')
    ax.set(xlim=(-.83*peak,1.27*peak),ylim=(len(labels)-.5,-.5))
    ax.axis('off')

m=s['stage_mae']
panel(.043,.76,'A    Electrical development','Mean absolute error in spikes/s across three ages',
      ['Log age','Age + updated RNA','Age + earlier RNA*','Age + area + RNA','Add cell adjustment'],
      [m['log_age'],m['gene'],e['gene_mae']['earlier_gene'],m['combined'],m['cell_scenario']],
      [blue,teal,orange,ink,muted])
m=s['radius_mae']['known']
panel(.542,.76,'B    Growth in known cell lines','Mean absolute radius error in µm across 64 organoids',
      ['Shared growth','Early radii','Line median growth','Early radii + line'],
      [m[k] for k in ['shared','radii','line_median','radii_line']],[muted,blue,ink,teal])
m=s['calcium']['mae']
panel(.043,.407,'C    One-second calcium prediction','Mean absolute error in percentage points of baseline fluorescence',
      ['Last second','Own history','Add population','Add nearby regions'],
      [m[k] for k in ('persist','own','population','spatial')],[muted,teal,blue,ink],3)
m=s['activity']['windows']
panel(.542,.407,'D    Typical electrical activity','Median events/s across 10-second windows. Compare with recorded data.',
      ['Recorded','Independent draws','50 ms model','One-second model*'],
      [m[k]['events_s'] for k in ('recorded','independent','markov')]+[e['slow_windows']['events_s']],
      [ink,muted,blue,teal],2)
fig.text(.043,.063,'* Exploratory check. Earlier RNA was available at the prior electrical recording. Updated RNA includes a day-150 measurement.',color=muted,fontsize=9)
fig.text(.043,.032,'Panel A uses approximate study averages from different samples. Panel D uses one connected preparation and empirical simulations.',color=muted,fontsize=9)
fig.savefig(root/'comparison.png',dpi=130)
